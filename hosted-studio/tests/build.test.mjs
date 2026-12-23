import {test} from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,readFile,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {buildSite} from '../scripts/build-site.mjs';

test('build uses one exact HTTPS origin and includes shared modules', async () => {
  const output=await mkdtemp(join(tmpdir(),'studio-build-'));
  try {
    await buildSite({bridgeOrigin:'https://bridge.example.test',output});
    assert.match(await readFile(join(output,'index.html'),'utf8'), /connect-src 'self' https:\/\/bridge\.example\.test;/);
    assert.match(await readFile(join(output,'config.mjs'),'utf8'), /https:\/\/bridge\.example\.test/);
    assert.match(await readFile(join(output,'app.mjs'),'utf8'), /\.\/src\/workflows\.mjs/);
    assert.ok((await readFile(join(output,'src','routing.mjs'),'utf8')).includes('assessComplexity'));
  } finally {await rm(output,{recursive:true,force:true});}
});
test('rejects unsafe origins and nonempty output', async () => {
  const output=await mkdtemp(join(tmpdir(),'studio-build-'));
  try {
    for(const origin of ['http://bridge.example.test','https://bridge.example.test/path','https://user:secret@bridge.example.test']) await assert.rejects(buildSite({bridgeOrigin:origin,output}), /HTTPS bridge origin/);
    await writeFile(join(output,'existing'),'keep');
    await assert.rejects(buildSite({bridgeOrigin:'https://bridge.example.test',output}), /empty/);
    assert.equal(await readFile(join(output,'existing'),'utf8'),'keep');
  } finally {await rm(output,{recursive:true,force:true});}
});
