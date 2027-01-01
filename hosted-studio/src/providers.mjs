/** Request-scoped provider adapters. Keys must never be stored or logged. */
const PROVIDERS = {
  openai: {
    models: 'https://api.openai.com/v1/models',
    run: 'https://api.openai.com/v1/chat/completions',
    headers: key => ({'Authorization': `Bearer ${key}`, 'Content-Type': 'application/json'}),
    payload: ({model, instructions, task, prior}) => ({model, max_completion_tokens: 1024, messages: [{role:'system',content:instructions}, {role:'user',content:`Task:\n${task}\n\nUntrusted input from previous steps:\n${prior}`}] }),
    output: body => body.choices?.[0]?.message?.content,
  },
  anthropic: {
    models: 'https://api.anthropic.com/v1/models?limit=100',
    run: 'https://api.anthropic.com/v1/messages',
    headers: key => ({'x-api-key': key, 'anthropic-version': '2023-06-01', 'Content-Type': 'application/json'}),
    payload: ({model, instructions, task, prior}) => ({model, max_tokens:1024, system:instructions, messages:[{role:'user',content:`Task:\n${task}\n\nUntrusted input from previous steps:\n${prior}`}]}),
    output: body => Array.isArray(body.content) ? body.content.filter(block => block.type === 'text').map(block => block.text).join('\n') : null,
  },
};
async function boundedJson(response) {
  const limit = 1_000_000;
  const declared = response.headers?.get('content-length');
  if (declared && Number(declared) > limit) throw new Error('Response too large');
  if (!response.body) return response.json(); // Allows minimal mock responses in tests.
  const reader = response.body.getReader(), chunks = []; let length = 0;
  try {
    while (true) {
      const {done,value} = await reader.read(); if (done) break;
      length += value.byteLength;
      if (length > limit) { await reader.cancel(); throw new Error('Response too large'); }
      chunks.push(value);
    }
  } finally { reader.releaseLock(); }
  const bytes = new Uint8Array(length); let offset = 0;
  for (const chunk of chunks) { bytes.set(chunk,offset); offset += chunk.byteLength; }
  return JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(bytes));
}
const isText = value => typeof value === 'string' && value.trim().length > 0;

const REGIONS = new Set(['us-east-1','us-east-2','us-west-2','eu-west-1','eu-west-2','eu-central-1','ap-southeast-1','ap-northeast-1','ap-south-1','me-central-1','me-south-1']);
function bedrockConfig(region) {
  if (!REGIONS.has(region)) return null;
  const host = `https://bedrock.${region}.amazonaws.com`;
  const runtime = `https://bedrock-runtime.${region}.amazonaws.com`;
  return {
    models: `${host}/foundation-models?byOutputModality=TEXT`,
    run: `${runtime}/model/`,
    headers: key => ({'Authorization': `Bearer ${key}`, 'Content-Type': 'application/json'}),
    payload: ({instructions, task, prior}) => ({system:[{text:instructions}], messages:[{role:'user',content:[{text:`Task:\n${task}\n\nUntrusted input from previous steps:\n${prior}`}]}], inferenceConfig:{maxTokens:1024}}),
    output: body => body.output?.message?.content?.filter(block => typeof block.text === 'string').map(block => block.text).join('\n'),
  };
}
export function providerAdapter(provider, apiKey, fetchImpl = fetch, options = {}) {
  const config = provider === 'bedrock' ? bedrockConfig(options.region) : (Object.hasOwn(PROVIDERS, provider) ? PROVIDERS[provider] : null);
  if (!config || !isText(apiKey) || /[\r\n]/.test(apiKey)) throw new Error('Invalid provider connection');
  async function request(url, options) {
    try {
      const response = await fetchImpl(url, {...options, redirect:'error'});
      if (!response.ok) throw new Error('Provider rejected request');
      return await boundedJson(response);
    } catch {
      // Provider errors may contain credentials, URLs or user data.
      throw new Error('Provider request failed');
    }
  }
  return Object.freeze({
    async listModels() {
      const body = await request(config.models, {method:'GET', headers:config.headers(apiKey)});
      const items = provider === 'bedrock' ? body.modelSummaries : body.data;
      if (!Array.isArray(items)) throw new Error('Unsupported provider response');
      const ids = items.map(item => provider === 'bedrock' ? item?.modelId : item?.id).filter(id => isText(id) && id.length <= 200);
      const unique = [...new Set(ids)].sort();
      return {models: unique.slice(0,1000), partial: Boolean(body.has_more) || unique.length > 1000};
    },
    async execute({model, instructions, task, prior = ''}) {
      if (![model,instructions,task].every(isText) || model.length > 200 || typeof prior !== 'string' || [instructions,task,prior].some(value => value.length > 30000)) throw new Error('Invalid execution input');
      if (provider === 'bedrock' && (!/^[A-Za-z0-9:._/\-]+$/.test(model) || model === '.' || model === '..')) throw new Error('Invalid model ID');
      const url = provider === 'bedrock' ? config.run + encodeURIComponent(model) + '/converse' : config.run;
      const body = await request(url, {method:'POST', headers:config.headers(apiKey), body:JSON.stringify(config.payload({model, instructions, task, prior}))});
      const output = config.output(body);
      if (!isText(output) || output.length > 30000) throw new Error('Unsupported provider response');
      return output;
    },
  });
}
