import {providerAdapter} from './providers.mjs';

const MAX_BODY = 100_000;
const PATHS = new Set(['/api/models', '/api/run']);

async function readJson(request) {
  if (request.headers.get('content-type')?.split(';',1)[0].trim().toLowerCase() !== 'application/json') throw new Error('Invalid request');
  const declared = request.headers.get('content-length');
  if (declared && (!/^\d+$/.test(declared) || Number(declared) > MAX_BODY)) throw new Error('Invalid request');
  if (!request.body) throw new Error('Invalid request');
  const reader = request.body.getReader(), chunks = [];
  let length = 0;
  try {
    while (true) {
      const {done, value} = await reader.read();
      if (done) break;
      length += value.byteLength;
      if (length > MAX_BODY) { await reader.cancel(); throw new Error('Invalid request'); }
      chunks.push(value);
    }
  } finally { reader.releaseLock(); }
  const bytes = new Uint8Array(length); let offset = 0;
  for (const chunk of chunks) { bytes.set(chunk, offset); offset += chunk.byteLength; }
  const parsed = JSON.parse(new TextDecoder('utf-8', {fatal:true}).decode(bytes));
  if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) throw new Error('Invalid request');
  return parsed;
}

/** Explicit dependency injection is for tests, never supplied by the browser. */
export async function handle(request, {allowedOrigin, fetchImpl = fetch} = {}) {
  const origin = request.headers.get('origin');
  const headers = {'Content-Type':'application/json; charset=utf-8', 'Cache-Control':'no-store', 'X-Content-Type-Options':'nosniff', 'Vary':'Origin'};
  const response = (status, value) => new Response(JSON.stringify(value), {status, headers});
  // Origin is a browser boundary, not identity or authorization.
  if (new URL(request.url).protocol !== 'https:' || !allowedOrigin || !/^https:\/\/[a-z0-9.-]+(?::\d+)?$/.test(allowedOrigin) || origin !== allowedOrigin) return response(403, {error:'Origin rejected.'});
  headers['Access-Control-Allow-Origin'] = allowedOrigin;
  const path = new URL(request.url).pathname;
  if (!PATHS.has(path)) return response(404, {error:'Not found.'});
  if (request.method === 'OPTIONS') return new Response(null, {status:204, headers:{...headers, 'Access-Control-Allow-Methods':'POST, OPTIONS', 'Access-Control-Allow-Headers':'Content-Type, X-Provider-Key', 'Access-Control-Max-Age':'600'}});
  if (request.method !== 'POST') return response(405, {error:'Method not allowed.'});
  const key = request.headers.get('x-provider-key');
  if (!key || key.length > 4096 || /[\r\n]/.test(key)) return response(400, {error:'Provider key required.'});
  let data;
  try { data = await readJson(request); } catch { return response(400, {error:'Invalid request.'}); }
  const allowedFields = path === '/api/models' ? ['provider','region'] : ['provider','region','model','instructions','task','prior'];
  if (Object.keys(data).some(key => !allowedFields.includes(key))) return response(400, {error:'Invalid request.'});
  try {
    const limitedFetch = (url, options) => fetchImpl(url, {...options, signal: AbortSignal.timeout(60_000)});
    const adapter = providerAdapter(data.provider, key, limitedFetch, {region:data.region});
    if (path === '/api/models') {
      const result = await adapter.listModels();
      result.models = result.models.filter(model => !model.includes(key));
      return response(200, result);
    }
    const result = await adapter.execute({model:data.model,instructions:data.instructions,task:data.task,prior:data.prior});
    return response(200, {output:result.replaceAll(key, '[redacted]')});
  } catch {
    // Do not reflect credentials, prompts, responses, or upstream errors.
    return response(502, {error:'Provider request failed. Check provider, model, credentials and access.'});
  }
}

export default {async fetch(request, env) {
  // A public anonymous bridge must fail closed until an operator configures abuse controls.
  const headers = {'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','Vary':'Origin'};
  if (request.headers.get('origin') === env.ALLOWED_ORIGIN && /^https:\/\/[a-z0-9.-]+(?::\d+)?$/.test(env.ALLOWED_ORIGIN || '')) headers['Access-Control-Allow-Origin'] = env.ALLOWED_ORIGIN;
  const reject = (status, error) => new Response(JSON.stringify({error}), {status, headers});
  if (!env.RATE_LIMITER || !request.headers.get('cf-connecting-ip')) return reject(503, 'Service unavailable.');
  try {
    const result = await env.RATE_LIMITER.limit({key:request.headers.get('cf-connecting-ip')});
    if (!result.success) return reject(429, 'Rate limited. Try again later.');
  } catch { return reject(503, 'Service unavailable.'); }
  return handle(request, {allowedOrigin:env.ALLOWED_ORIGIN});
}};
