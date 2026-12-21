const {test} = require('node:test');
const assert = require('node:assert/strict');
const {validate, authorize, run, route, graphOrder} = require('../workflow.js');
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

test('routes by explicit heuristic with a standard fallback', () => {
  assert.deepEqual(route('Compare two options', 'small', 'large'), {complex: true, model: 'large'});
  assert.deepEqual(route('Hello', 'small', 'large'), {complex: false, model: 'small'});
  assert.equal(route('Design a plan', 'small', '').model, 'small');
});
test('runs branched workflows in dependency order and joins only selected outputs', async () => {
  const a = {...role('A'), id: 'a', depends: []}, b = {...role('B'), id: 'b', depends: []}, c = {...role('C'), id: 'c', depends: ['a','b']};
  const inputs = [];
  await run({roles: [c,b,a], model: 'm', task: 't'}, {onStep: () => {}, request: async p => { inputs.push(p); return 'result ' + inputs.length; }, onResult: () => {}});
  assert.equal(inputs.length, 3); assert.equal(inputs[0].prior, ''); assert.equal(inputs[1].prior, '');
  assert.match(inputs[2].prior, /Role A:\nresult 2/); assert.match(inputs[2].prior, /Role B:\nresult 1/);
});
test('rejects cyclic or missing workflow connections before consent', () => {
  const a = {...role('A'), id: 'a', depends: ['b']}, b = {...role('B'), id: 'b', depends: ['a']};
  assert.throws(() => graphOrder([a,b]), /cycle/);
  let called = false;
  assert.equal(authorize({roles: [a,b], model:'m', task:'t'}, () => { called = true; return true; }), 'connections');
  assert.equal(called, false);
});
