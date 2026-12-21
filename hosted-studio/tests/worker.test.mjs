import {test} from 'node:test';
import assert from 'node:assert/strict';
import worker, {handle} from '../src/worker.mjs';
const origin = 'https://example.test';
const make = (path, key, body, extra={}) => new Request(`https://bridge.test${path}`, {method:'POST',headers:{origin,'content-type':'application/json','x-provider-key':key,...extra},body:JSON.stringify(body)});
test('forwards a request-scoped key and never returns it', async () => {
  const result = await handle(make('/api/run','synthetic-key',{provider:'openai',model:'m',instructions:'i',task:'t'}), {allowedOrigin:origin,fetchImpl:async(url, options) => {
    assert.equal(url,'https://api.openai.com/v1/chat/completions'); assert.equal(options.headers.Authorization,'Bearer synthetic-key');
    return {ok:true,json:async()=>({choices:[{message:{content:'answer'}}]})};
  }});
  assert.equal(result.status,200); assert.equal(result.headers.get('cache-control'),'no-store');
  const body = await result.text(); assert.ok(!body.includes('synthetic-key')); assert.equal(JSON.parse(body).output,'answer');
});
test('concurrent callers keep their provider keys and outputs separate', async () => {
  const seen = new Map();
  const fetchImpl = async (_url, options) => {
    const payload = JSON.parse(options.body), task = payload.messages[1].content;
    const expected = task.includes('first') ? 'first' : 'second';
    seen.set(expected, options.headers.Authorization);
    return {ok:true,json:async()=>({choices:[{message:{content:`answer-${expected}`}}]})};
  };
  const [a,b] = await Promise.all(['first','second'].map(key => handle(make('/api/run',key,{provider:'openai',model:'m',instructions:'i',task:key}), {allowedOrigin:origin,fetchImpl})));
  assert.equal(seen.get('first'),'Bearer first'); assert.equal(seen.get('second'),'Bearer second');
  assert.equal((await a.json()).output,'answer-[redacted]'); assert.equal((await b.json()).output,'answer-[redacted]');
});
test('rejects untrusted origins and unknown fields without a provider call', async () => {
  let calls=0; const options={allowedOrigin:origin,fetchImpl:async()=>{calls++;}};
  assert.equal((await handle(make('/api/models','key',{provider:'openai'},{origin:'https://attacker.test'}),options)).status,403);
  assert.equal((await handle(make('/api/models','key',{provider:'openai',url:'https://attacker.test'}),options)).status,400);
  assert.equal((await handle(make('/api/models','key',{provider:'__proto__'}),options)).status,502);
  assert.equal(calls,0);
});
test('rejects oversized bodies and redacts upstream failures', async () => {
  const large = await handle(make('/api/run','key',{provider:'openai',task:'x'.repeat(100_001)}), {allowedOrigin:origin});
  assert.equal(large.status,400);
  const response = await handle(make('/api/models','secret-test',{provider:'openai'}), {allowedOrigin:origin,fetchImpl:async()=>{throw Error('secret-test');}});
  assert.equal(response.status,502); assert.ok(!(await response.text()).includes('secret-test'));
});

test('deployment entry point fails closed without rate limiting', async () => {
  const req=make('/api/models','key',{provider:'openai'});
  assert.equal((await worker.fetch(req,{ALLOWED_ORIGIN:origin})).status,503);
});
test('rejects non-TLS and rate-limit failures', async () => {
  const insecure=new Request('http://bridge.test/api/models',{method:'POST',headers:{origin,'content-type':'application/json','x-provider-key':'key'},body:'{"provider":"openai"}'});
  assert.equal((await handle(insecure,{allowedOrigin:origin})).status,403);
  const limited=make('/api/models','key',{provider:'openai'},{'cf-connecting-ip':'192.0.2.1'});
  const result=await worker.fetch(limited,{ALLOWED_ORIGIN:origin,RATE_LIMITER:{limit:async()=>({success:false})}});
  assert.equal(result.status,429); assert.equal(result.headers.get('access-control-allow-origin'),origin);
});
