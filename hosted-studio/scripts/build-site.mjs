/** Build a static site into a new or empty directory. No secrets belong in its config. */
import {mkdir, readdir, readFile, writeFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {dirname, resolve} from 'node:path';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
export async function buildSite({bridgeOrigin, output}) {
  let url;
  try { url = new URL(bridgeOrigin); } catch { throw Error('A valid HTTPS bridge origin is required.'); }
  if (url.protocol !== 'https:' || url.origin !== bridgeOrigin || url.username || url.password || url.pathname !== '/' || url.search || url.hash || !/^[a-z0-9.-]+$/.test(url.hostname)) throw Error('A valid HTTPS bridge origin is required.');
  if (typeof output !== 'string' || !output) throw Error('An output directory is required.');
  await mkdir(output,{recursive:true});
  if ((await readdir(output)).length) throw Error('Output directory must be empty.');
  await mkdir(resolve(output,'src'));
  const html = (await readFile(resolve(root,'web/index.html'),'utf8')).replace("connect-src 'self';", `connect-src 'self' ${url.origin};`);
  await writeFile(resolve(output,'index.html'), html);
  await writeFile(resolve(output,'config.mjs'), `// Public bridge origin; never put credentials here.\nexport const bridgeUrl = ${JSON.stringify(url.origin)};\n`);
  for (const name of ['app.mjs','style.css']) await writeFile(resolve(output,name),await readFile(resolve(root,'web',name)));
  for (const name of ['workflows.mjs','routing.mjs']) await writeFile(resolve(output,'src',name),await readFile(resolve(root,'src',name)));
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [bridgeOrigin, output] = process.argv.slice(2);
  buildSite({bridgeOrigin,output}).catch(error=>{process.stderr.write(error.message+'\n');process.exitCode=1;});
}
