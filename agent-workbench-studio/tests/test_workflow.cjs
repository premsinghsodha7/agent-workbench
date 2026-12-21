const {test} = require('node:test');
const assert = require('node:assert/strict');
const {validate, authorize, run} = require('../workflow.js');
const role = name => ({name, instructions: 'responsibility', skills: 'method'});
test('rejects incomplete work before executing', () => {
  assert.equal(validate({roles: [role('')], model: 'm', task: 't'}), false);
  assert.equal(validate({roles: [], model: 'm', task: 't'}), false);
  assert.equal(validate({roles: [role('A')], model: '', task: 't'}), false);
});
test('runs sequentially and passes only the previous result', async () => {
  const events = [], requests = [];
  await run({roles: [role('A'), role('B'), role('C')], model: 'm', task: 't'}, {
    onStep: (i) => events.push(`start${i}`),
    request: async payload => { requests.push(payload); return `output${requests.length}`; },
    onResult: i => events.push(`result${i}`)
  });
  assert.deepEqual(events, ['start0','result0','start1','result1','start2','result2']);
  assert.deepEqual(requests.map(x => x.prior), ['', 'output1', 'output2']);
});
test('stops after a failed or malformed response', async () => {
  for (const result of ['failure', 'malformed']) {
    let calls = 0, completed = 0;
    await assert.rejects(run({roles: [role('A'), role('B')], model: 'm', task: 't'}, {
      onStep: () => {}, request: async () => { calls++; if (result === 'failure') throw Error('failed'); return null; }, onResult: () => completed++
    }));
    assert.equal(calls, 1); assert.equal(completed, 0);
  }
});

test('consent gates a valid run and is never requested for invalid input', () => {
  let prompts = 0;
  assert.equal(authorize({roles: [], model: 'm', task: 't'}, () => { prompts++; return true; }), 'invalid');
  assert.equal(prompts, 0);
  const input = {roles: [role('A')], model: 'm', task: 't'};
  assert.equal(authorize(input, count => { prompts++; assert.equal(count, 1); return false; }), 'cancelled');
  assert.equal(authorize(input, () => true), 'approved');
  assert.equal(prompts, 1);
});
