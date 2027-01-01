import {test} from 'node:test';
import assert from 'node:assert/strict';
import {providerAdapter} from '../src/providers.mjs';
function mock(response, inspect) {
  return async (url, options) => { inspect(url, options); return {ok:true,json:async()=>response}; };
}
test('OpenAI model discovery uses the key only in the authorization header', async () => {
  const adapter = providerAdapter('openai','test-key',mock({data:[{id:'model-b'},{id:'model-a'}]},(url, opts) => {
    assert.equal(url,'https://api.openai.com/v1/models'); assert.equal(opts.headers.Authorization,'Bearer test-key'); assert.equal(opts.redirect,'error'); assert.equal(opts.body,undefined);
  }));
  assert.deepEqual(await adapter.listModels(), {models:['model-a','model-b'],partial:false});
});
test('Anthropic execution carries the chosen model and returns text', async () => {
  const adapter = providerAdapter('anthropic','test-key',mock({content:[{type:'text',text:'answer'}]}, (url,opts) => {
    assert.equal(url,'https://api.anthropic.com/v1/messages'); assert.equal(opts.redirect,'error'); assert.equal(opts.headers['x-api-key'],'test-key'); assert.equal(JSON.parse(opts.body).model,'model-a'); assert.ok(!opts.body.includes('test-key'));
  }));
  assert.equal(await adapter.execute({model:'model-a',instructions:'i',task:'t',prior:'p'}),'answer');
});
test('provider errors are generic and never expose response or credentials', async () => {
  const adapter = providerAdapter('openai','secret-test',async()=>{throw new Error('secret-test provider response');});
  await assert.rejects(adapter.listModels(), error => error.message === 'Provider request failed');
});
test('unsupported providers and malformed outputs fail closed', async () => {
  assert.throws(()=>providerAdapter('unapproved','key'), /Invalid/);
  assert.throws(()=>providerAdapter('__proto__','key'), /Invalid/);
  const adapter = providerAdapter('openai','key',mock({choices:[]},()=>{}));
  await assert.rejects(adapter.execute({model:'m',instructions:'i',task:'t'}), /Unsupported/);
});

test('Bedrock uses a fixed regional host and scoped bearer key', async () => {
  const urls = [];
  const adapter = providerAdapter('bedrock', 'test-key', async (url, options) => {
    urls.push(url); assert.equal(options.headers.Authorization, 'Bearer test-key');
    return {ok:true, json:async()=> urls.length === 1 ? {modelSummaries:[{modelId:'model.test'}]} : {output:{message:{content:[{text:'answer'}]}}}};
  }, {region:'us-east-1'});
  assert.deepEqual((await adapter.listModels()).models,['model.test']);
  assert.equal(await adapter.execute({model:'model.test',instructions:'i',task:'t'}),'answer');
  assert.equal(urls[1], 'https://bedrock-runtime.us-east-1.amazonaws.com/model/model.test/converse');
  assert.throws(()=>providerAdapter('bedrock','key',fetch,{region:'attacker.test'}),/Invalid/);
});

test('oversized provider responses fail without returning upstream content', async () => {
  const adapter = providerAdapter('openai','secret-test',async()=>new Response('x'.repeat(1_000_001),{status:200}));
  await assert.rejects(adapter.listModels(), error => error.message === 'Provider request failed');
});
