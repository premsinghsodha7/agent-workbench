import {test} from 'node:test';
import assert from 'node:assert/strict';
import {assessComplexity, suggestRoute} from '../src/routing.mjs';
test('routes using configured provider priorities and discloses the heuristic', () => {
  const result = suggestRoute('Compare two plans', [
    {connectionId:'openai-workspace',model:'small',tier:'standard',priority:0,enabled:true},
    {connectionId:'anthropic-workspace',model:'large',tier:'complex',priority:2,enabled:true},
    {connectionId:'bedrock-workspace',model:'chosen',tier:'complex',priority:1,enabled:true},
  ]);
  assert.equal(result.assessment.tier, 'complex');
  assert.match(result.assessment.basis, /heuristic/);
  assert.deepEqual(result.suggestion, {connectionId:'bedrock-workspace',model:'chosen'});
});
test('never silently chooses a disabled or unconfigured model', () => {
  assert.equal(suggestRoute('Hello', [{connectionId:'a',model:'m',tier:'standard',enabled:false}]).suggestion, null);
  assert.equal(suggestRoute('Hello', []).suggestion, null);
  assert.throws(()=>assessComplexity('   '), /required/);
});
