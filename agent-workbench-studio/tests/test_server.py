import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import threading
import tempfile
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

    def post(self, payload, path="/run", **overrides):
        headers = {'Origin': self.base, 'X-Session': studio.TOKEN, 'Content-Type': 'application/json'}
        headers.update(overrides)
        return self.request(path, json.dumps(payload).encode(), **headers)

    def test_session_host_origin_and_headers(self):
        code, headers, page = self.request('/?session=' + studio.TOKEN)
        self.assertEqual(code, 200)
        self.assertIn(b'Workflow editor', page)
        self.assertEqual(self.request('/app.js?v=loopback-1')[0], 200)
        self.assertEqual(headers['Cache-Control'], 'no-store')
        self.assertIn("frame-ancestors 'none'", headers['Content-Security-Policy'])
        self.assertEqual(self.request('/?session=wrong')[0], 404)
        self.assertEqual(self.request('/?session=' + studio.TOKEN, Host='evil.example')[0], 403)
        data = {'model': 'test', 'role': 'test', 'task': 'test'}
        self.assertEqual(self.post(data, Origin='http://evil.example')[0], 403)
        self.assertEqual(self.post(data, **{'X-Session': 'wrong'})[0], 403)
        self.assertEqual(self.post(data, Host='evil.example')[0], 403)

    def test_hosted_origin_is_exact_and_still_requires_session(self):
        headers = {'Origin': studio.HOSTED_ORIGIN, 'Access-Control-Request-Method': 'POST', 'Access-Control-Request-Headers': 'content-type,x-session'}
        request = Request(self.base + '/session', headers=headers, method='OPTIONS')
        with urlopen(request) as response:
            self.assertEqual(response.status, 204)
            self.assertEqual(response.headers['Access-Control-Allow-Origin'], studio.HOSTED_ORIGIN)
        code, headers, _ = self.post({}, path='/session', Origin=studio.HOSTED_ORIGIN, **{'X-Session': 'wrong'})
        self.assertEqual(code, 403); self.assertEqual(headers['Access-Control-Allow-Origin'], studio.HOSTED_ORIGIN)
        self.assertEqual(self.post({}, path='/session', Origin=studio.HOSTED_ORIGIN)[0], 200)
        self.assertEqual(self.post({}, path='/session', Origin='https://evil.example')[0], 403)

    def test_invalid_input_and_missing_key_never_call_provider(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(studio.urllib.request, 'urlopen') as provider:
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': 't'})[0], 503)
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': ''})[0], 400)
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': 'x' * 30001})[0], 400)
            self.assertEqual(self.post([])[0], 400)
            provider.assert_not_called()

    def test_workspace_persistence_validation_and_session(self):
        workspace = {'version': 1, 'org': 'Demo', 'model': 'm', 'task': 't', 'items': [{'name': 'Planner', 'instructions': 'Plan', 'skills': 'Review'}]}
        with tempfile.TemporaryDirectory() as root, patch.object(studio, 'WORKSPACE_DIR', Path(root) / 'studio'):
            self.assertEqual(self.post(workspace, path='/workspace/save', **{'X-Session': 'bad'})[0], 403)
            self.assertEqual(self.post(workspace, path='/workspace/save')[0], 200)
            saved_path = Path(root) / 'studio' / 'workspace.json'
            if os.name == 'posix':
                self.assertEqual(saved_path.stat().st_mode & 0o777, 0o600)
                self.assertEqual(saved_path.parent.stat().st_mode & 0o777, 0o700)
            self.assertEqual(json.loads(self.post({}, path='/workspace/load')[2])['workspace'], workspace)
            self.assertEqual(self.post({**workspace, 'api_key': 'must not persist'}, path='/workspace/save')[0], 400)
            self.assertEqual(json.loads(saved_path.read_text()), workspace)
            second = studio.ThreadingHTTPServer(('127.0.0.1', 0), studio.Handler)
            second_thread = threading.Thread(target=second.serve_forever, daemon=True); second_thread.start()
            try:
                old_base = self.base
                self.base = f'http://127.0.0.1:{second.server_port}'
                self.assertEqual(json.loads(self.post({}, path='/workspace/load')[2])['workspace'], workspace)
            finally:
                self.base = old_base; second.shutdown(); second.server_close(); second_thread.join()
            self.assertEqual(self.post({}, path='/workspace/clear')[0], 200)
            self.assertFalse(saved_path.exists())
            self.assertEqual(self.post({}, path='/workspace/load')[0], 404)

    def test_transient_credential_connection_and_disconnect(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(studio, 'SESSION_KEY', None):
            self.assertEqual(self.post({'key': 'synthetic-key'}, path='/credential/connect', **{'X-Session': 'bad'})[0], 403)
            self.assertEqual(self.post({'key': 'bad\nkey'}, path='/credential/connect')[0], 400)
            code, _, body = self.post({'key': 'synthetic-key'}, path='/credential/connect')
            self.assertEqual(code, 200); self.assertNotIn(b'synthetic-key', body)
            def fake_provider(request, timeout):
                self.assertEqual(request.get_header('Authorization'), 'Bearer synthetic-key')
                return io.BytesIO(b'{"choices":[{"message":{"content":"ok"}}]}')
            with patch.object(studio.urllib.request, 'urlopen', side_effect=fake_provider):
                self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': 't'})[0], 200)
            code, _, body = self.post({}, path='/credential/disconnect')
            self.assertEqual(code, 200); self.assertNotIn(b'synthetic-key', body)
            self.assertEqual(self.post({'model': 'm', 'role': 'r', 'task': 't'})[0], 503)

    def test_bedrock_discovery_and_converse_are_delegated_to_aws_sdk(self):
        calls = []
        class Client:
            def list_foundation_models(self, **kwargs):
                calls.append(('list', kwargs)); return {'modelSummaries': [{'modelId':'test-model'}]}
            def converse(self, **kwargs):
                calls.append(('converse', kwargs)); return {'output': {'message': {'content': [{'text':'Mock Bedrock result'}]}}}
        def client(service, region):
            self.assertIn(service, ('bedrock', 'bedrock-runtime')); self.assertEqual(region, 'us-east-1'); return Client()
        with patch.object(studio, 'bedrock_client', side_effect=client):
            code, _, body = self.post({'provider':'bedrock', 'region':'us-east-1'}, path='/models')
            self.assertEqual(code, 200); self.assertEqual(json.loads(body)['models'], ['test-model'])
            code, _, body = self.post({'provider':'bedrock', 'region':'us-east-1', 'model':'test-model', 'role':'r', 'task':'t'})
            self.assertEqual(code, 200); self.assertEqual(json.loads(body)['output'], 'Mock Bedrock result')
        self.assertEqual(calls[1][1]['modelId'], 'test-model')
        self.assertEqual(self.post({'provider':'bedrock', 'region':'http://bad'}, path='/models')[0], 502)

    def test_anthropic_model_discovery_and_message_with_synthetic_key(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(studio, 'ANTHROPIC_SESSION_KEY', None):
            self.assertEqual(self.post({'provider': 'anthropic', 'key': 'synthetic-anthropic'}, path='/credential/connect')[0], 200)
            def fake_provider(request, timeout):
                self.assertEqual(request.get_header('X-api-key'), 'synthetic-anthropic')
                self.assertEqual(request.get_header('Anthropic-version'), '2023-06-01')
                if '/models?' in request.full_url:
                    return io.BytesIO(b'{"data":[{"id":"claude-test"}],"has_more":true}')
                self.assertEqual(request.full_url, 'https://api.anthropic.com/v1/messages')
                self.assertEqual(json.loads(request.data)['model'], 'claude-test')
                return io.BytesIO(b'{"content":[{"type":"text","text":"Synthetic answer"}]}')
            with patch.object(studio.urllib.request, 'urlopen', side_effect=fake_provider):
                code, _, body = self.post({'provider': 'anthropic'}, path='/models')
                self.assertEqual(code, 200); self.assertEqual(json.loads(body), {'models': ['claude-test'], 'partial': True})
                code, _, body = self.post({'provider': 'anthropic', 'model': 'claude-test', 'role': 'r', 'task': 't'})
                self.assertEqual(code, 200); self.assertEqual(json.loads(body)['output'], 'Synthetic answer')
            self.assertEqual(self.post({'provider': 'anthropic'}, path='/credential/disconnect')[0], 200)
            self.assertEqual(self.post({'provider': 'anthropic'}, path='/models')[0], 503)

    def test_workspace_v3_connections_and_unknown_fields(self):
        workspace = {'version': 3, 'org': 'Team', 'provider': 'anthropic', 'model': 'small', 'complex_model': 'large', 'learning': 'Be clear', 'task': 't', 'items': [{'id': 'a', 'name': 'A', 'instructions': 'i', 'skills': 's', 'depends': []}, {'id': 'b', 'name': 'B', 'instructions': 'i', 'skills': 's', 'depends': ['a']}]}
        with tempfile.TemporaryDirectory() as root, patch.object(studio, 'WORKSPACE_DIR', Path(root) / 'studio'):
            self.assertEqual(self.post(workspace, path='/workspace/save')[0], 200)
            self.assertEqual(json.loads(self.post({}, path='/workspace/load')[2])['workspace'], workspace)
            workspace['items'][1]['depends'] = ['missing']
            self.assertEqual(self.post(workspace, path='/workspace/save')[0], 400)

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
