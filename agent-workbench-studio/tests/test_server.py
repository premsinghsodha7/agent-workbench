import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import threading
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

spec = importlib.util.spec_from_file_location('workbench_server', Path(__file__).resolve().parents[1] / 'server.py')
studio = importlib.util.module_from_spec(spec)
spec.loader.exec_module(studio)


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = studio.ThreadingHTTPServer(('127.0.0.1', 0), studio.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()

    def request(self, path, data=None, **headers):
        req = Request(self.base + path, data=data, headers=headers)
        try:
            with urlopen(req) as response:
                return response.status, response.headers, response.read()
        except HTTPError as error:
            with contextlib.closing(error):
                return error.code, error.headers, error.read()

    def post(self, payload, **overrides):
        headers = {'Origin': self.base, 'X-Session': studio.TOKEN, 'Content-Type': 'application/json'}
        headers.update(overrides)
        return self.request('/run', json.dumps(payload).encode(), **headers)

    def test_session_host_origin_and_headers(self):
        code, headers, page = self.request('/?session=' + studio.TOKEN)
        self.assertEqual(code, 200)
        self.assertIn(b'Workflow editor', page)
        self.assertEqual(headers['Cache-Control'], 'no-store')
        self.assertIn("frame-ancestors 'none'", headers['Content-Security-Policy'])
        self.assertEqual(self.request('/?session=wrong')[0], 404)
        self.assertEqual(self.request('/?session=' + studio.TOKEN, Host='evil.example')[0], 403)
        data = {'model': 'test', 'role': 'test', 'task': 'test'}
        self.assertEqual(self.post(data, Origin='http://evil.example')[0], 403)
        self.assertEqual(self.post(data, **{'X-Session': 'wrong'})[0], 403)
        self.assertEqual(self.post(data, Host='evil.example')[0], 403)

    def test_invalid_input_and_missing_key_never_call_provider(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(studio.urllib.request, 'urlopen') as provider:
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': 't'})[0], 503)
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': ''})[0], 400)
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': 'x' * 30001})[0], 400)
            self.assertEqual(self.post([])[0], 400)
            provider.assert_not_called()

    def test_provider_key_only_in_authorization_and_never_in_response(self):
        key = 'test-private-key'
        class FakeResponse(io.BytesIO):
            pass
        def fake_provider(request, timeout):
            self.assertEqual(request.full_url, 'https://api.openai.com/v1/chat/completions')
            self.assertEqual(request.get_header('Authorization'), 'Bearer ' + key)
            self.assertNotIn(key.encode(), request.data)
            payload = json.loads(request.data)
            self.assertIn('previous text', payload['messages'][1]['content'])
            return FakeResponse(b'{"choices":[{"message":{"content":"result"}}]}')
        with patch.dict(os.environ, {'OPENAI_API_KEY': key}), patch.object(studio.urllib.request, 'urlopen', side_effect=fake_provider):
            code, _, body = self.post({'model': 'm', 'role': 'r', 'task': 't', 'prior': 'previous text'})
        self.assertEqual(code, 200); self.assertEqual(json.loads(body), {'output': 'result'}); self.assertNotIn(key.encode(), body)

    def test_provider_errors_are_redacted(self):
        with patch.dict(os.environ, {'OPENAI_API_KEY': 'test-private-key'}), patch.object(studio.urllib.request, 'urlopen', side_effect=URLError('secret provider response')):
            code, _, body = self.post({'model': 'm', 'role': 'r', 'task': 't'})
        self.assertEqual(code, 502)
        self.assertNotIn(b'secret', body); self.assertNotIn(b'test-private-key', body)

if __name__ == '__main__': unittest.main()
