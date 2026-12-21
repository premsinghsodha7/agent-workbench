'use strict';
const Workflow = (() => {
  function validate({roles, task, model}) {
    return typeof task === 'string' && !!task.trim() && typeof model === 'string' && !!model.trim() &&
      Array.isArray(roles) && roles.length > 0 && roles.length <= 20 && roles.every(role =>
        role && ['name', 'instructions', 'skills'].every(key => typeof role[key] === 'string' && role[key].trim()));
  }
  function authorize(input, confirmRun) {
    if (!validate(input)) return 'invalid';
    return confirmRun(input.roles.length) ? 'approved' : 'cancelled';
  }
  async function run({roles, task, model}, {onStep, request, onResult}) {
    if (!validate({roles, task, model})) throw Error('Invalid workflow');
    let prior = '';
    for (const [index, role] of roles.entries()) {
      onStep(index, role);
      const output = await request({model, role: `Role: ${role.name}\nResponsibilities: ${role.instructions}\nSkills and methods: ${role.skills}`, task, prior});
      if (typeof output !== 'string') throw Error('Invalid response from local server.');
      prior = output;
      onResult(index, role, output);
    }
  }
  return {validate, authorize, run};
})();
if (typeof module !== 'undefined') module.exports = Workflow;
