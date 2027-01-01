import {test} from 'node:test';
import assert from 'node:assert/strict';
import {planWorkflow, transitionRun, createsDependencyCycle, agentSetupIssues, selectModelTargets} from '../src/workflows.mjs';
const connection = (id, models = ['m']) => ({id, enabled:true, allowedModels:models});
const node = (id, connectionId, dependsOn = [], model = 'm') => ({id, agentId:`agent-${id}`, connectionId, model, dependsOn});
test('plans a cross-provider branching workflow in dependency order', () => {
  const plan = planWorkflow({nodes:[node('join','anthropic',['a','b']), node('a','openai'), node('b','bedrock')]}, [connection('openai'),connection('anthropic'),connection('bedrock')]);
  assert.deepEqual(plan.map(n=>n.id), ['a','b','join']);
  assert.deepEqual(plan.map(n=>n.connectionId), ['openai','bedrock','anthropic']);
});
test('rejects cycles, unknown dependencies and models outside enabled connections', () => {
  assert.throws(()=>planWorkflow({nodes:[node('a','x',['b']),node('b','x',['a'])]},[connection('x')]), /cycle/);
  assert.throws(()=>planWorkflow({nodes:[node('a','x',['missing'])]},[connection('x')]), /dependency/);
  assert.throws(()=>planWorkflow({nodes:[node('a','other')]},[connection('x')]), /unavailable/);
  assert.throws(()=>planWorkflow({nodes:[node('a','x',[],'not-enabled')]},[connection('x')]), /unavailable/);
});
test('run states cannot skip approval or claim a cancelled call was stopped', () => {
  assert.throws(()=>transitionRun('draft','start'), /Invalid/);
  assert.equal(transitionRun('draft','approve'), 'queued');
  assert.equal(transitionRun('running','cancel'), 'cancelling');
  assert.equal(transitionRun('cancelling','unknown'), 'outcome_unknown');
  assert.throws(()=>transitionRun('cancelling','finish'), /Invalid/);
});

test('prevents circular handoffs without blocking valid branches', () => {
  const roles = [node('a','x'), node('b','x',['a']), node('c','x',['b']), node('d','x')];
  assert.equal(createsDependencyCycle(roles, 'a', 'c'), true);
  assert.equal(createsDependencyCycle(roles, 'a', 'a'), true);
  assert.equal(createsDependencyCycle(roles, 'c', 'a'), false);
  assert.equal(createsDependencyCycle(roles, 'c', 'd'), false);
  assert.throws(() => createsDependencyCycle(roles, 'c', 'missing'), /Unknown role/);
});

test('checks editable agent fields without claiming automatic model access', () => {
  const a={name:'',instructions:'Do work',skills:'',mode:'manual',connectionId:'missing',model:'m'};
  assert.deepEqual(agentSetupIssues(a,[]),['name','skills','provider and model']);
  assert.deepEqual(agentSetupIssues({...a,name:'Writer',skills:'Review',mode:'auto'},[]),[]);
  assert.deepEqual(agentSetupIssues({...a,name:'Writer',skills:'Review',connectionId:'c'},['c']),[]);
});

test('bulk assignment leaves configured and automatic agents unchanged by default', () => {
  const a=[{id:'missing',mode:'manual',connectionId:'',model:''},{id:'chosen',mode:'manual',connectionId:'c',model:'m'},{id:'auto',mode:'auto',connectionId:'',model:''},{id:'disconnected',mode:'manual',connectionId:'old',model:'m'}];
  assert.deepEqual(selectModelTargets(a,['c'],'missing').map(x=>x.id),['missing','disconnected']);
  assert.equal(selectModelTargets(a,['c'],'all').length,4);
  assert.throws(()=>selectModelTargets(a,['c'],'bad'),/Invalid/);
});
