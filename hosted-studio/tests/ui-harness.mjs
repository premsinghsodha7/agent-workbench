// Synthetic, loopback-only UI test harness. Never deploy or use real keys here.
import http from 'node:http';
import {readFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {dirname, resolve} from 'node:path';
import {handle} from '../src/worker.mjs';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const files = new Map([
  ['/web/', ['web/index.html','text/html']], ['/web/style.css',['web/style.css','text/css']],
  ['/web/app.mjs',['web/app.mjs','text/javascript']], ['/web/src/workflows.mjs',['src/workflows.mjs','text/javascript']],
  ['/web/src/routing.mjs',['src/routing.mjs','text/javascript']],
]);
const fakeFetch = async (url, options) => {
  if (options.headers.Authorization === 'Bearer test-slow') await new Promise(resolve => setTimeout(resolve, 1500));
  let body;
  if (url.includes('/models') || url.includes('/foundation-models')) body = url.includes('bedrock.') ? {modelSummaries:[{modelId:'synthetic-bedrock'}]} : {data:[{id:url.includes('anthropic')?'synthetic-claude':'synthetic-openai'}]};
  else if (url.includes('anthropic.com')) body={content:[{type:'text',text:'Synthetic Anthropic output'}]};
  else if (url.includes('amazonaws.com')) body={output:{message:{content:[{text:'Synthetic Bedrock output'}]}}};
  else body={choices:[{message:{content:'Synthetic OpenAI output'}}]};
  return new Response(JSON.stringify(body),{status:200,headers:{'Content-Type':'application/json'}});
};
const server=http.createServer(async (req,res)=>{
  const path=new URL(req.url,'http://127.0.0.1').pathname;
  if(path==='/web/config.mjs'){res.writeHead(200,{'Content-Type':'text/javascript','Cache-Control':'no-store'});res.end('export const bridgeUrl = location.origin;');return;}
  if(files.has(path)){const [file,type]=files.get(path);res.writeHead(200,{'Content-Type':type,'Cache-Control':'no-store'});res.end(await readFile(resolve(root,file)));return;}
  if(path==='/api/models'||path==='/api/run'){
    const key=req.headers['x-provider-key']; if(typeof key!=='string'||!key.startsWith('test-')){res.writeHead(400);res.end();return;}
    const chunks=[];let size=0;for await(const chunk of req){size+=chunk.length;if(size>100000){res.writeHead(413);res.end();return;}chunks.push(chunk);}
    const testReq=new Request(`https://bridge.test${path}`,{method:'POST',headers:{origin:'https://example.test','content-type':'application/json','x-provider-key':key},body:Buffer.concat(chunks)});
    const result=await handle(testReq,{allowedOrigin:'https://example.test',fetchImpl:fakeFetch});
    res.writeHead(result.status,{'Content-Type':'application/json','Cache-Control':'no-store'});res.end(await result.text());return;
  }
  res.writeHead(404);res.end();
});
server.listen(0,'127.0.0.1',()=>process.stdout.write(`http://127.0.0.1:${server.address().port}/web/\n`));
