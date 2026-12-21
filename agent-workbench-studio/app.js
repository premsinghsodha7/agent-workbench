'use strict';
const $ = id => document.getElementById(id);
const roles = $('roles');
let items = [];
let running = false;
const token = new URL(location.href).searchParams.get('session');
history.replaceState(null, '', '/');
function setState(label, message) {
  $('state-tag').textContent = label;
  $('state').textContent = message;
}
function render() {
  roles.replaceChildren();
  if (!items.length) {
    const empty = document.createElement('p');
    empty.className = 'hint';
    empty.textContent = 'Your workflow is empty. Add a role to get started.';
    roles.append(empty);
  }
  items.forEach((item, i) => {
    const el = document.createElement('div');
    el.className = 'role';
    el.innerHTML = '<div class="rolehead"><strong class="number"></strong><div class="role-actions"><button class="secondary up" type="button">↑</button><button class="secondary down" type="button">↓</button><button class="secondary remove" type="button">Remove</button></div></div><label>Role name<input class="name" maxlength="200" placeholder="e.g. Researcher"></label><label>Responsibilities<textarea class="instructions" maxlength="14000" placeholder="What should this role be responsible for?"></textarea></label><label>Skills and methods<textarea class="skills" maxlength="14000" placeholder="Describe the methods this role should use"></textarea></label>';
    el.querySelector('strong').textContent = `STEP ${String(i + 1).padStart(2, '0')}`;
    for (const field of ['name', 'instructions', 'skills']) {
      const input = el.querySelector('.' + field);
      input.value = item[field] || '';
      input.oninput = () => { item[field] = input.value; };
    }
    const up = el.querySelector('.up'), down = el.querySelector('.down'), remove = el.querySelector('.remove');
    up.setAttribute('aria-label', `Move role ${i + 1} up`);
    down.setAttribute('aria-label', `Move role ${i + 1} down`);
    remove.setAttribute('aria-label', `Remove role ${i + 1}`);
    up.disabled = i === 0; down.disabled = i === items.length - 1;
    remove.onclick = () => { items.splice(i, 1); render(); };
    up.onclick = () => { if (i) { [items[i - 1], items[i]] = [items[i], items[i - 1]]; render(); } };
    down.onclick = () => { if (i < items.length - 1) { [items[i + 1], items[i]] = [items[i], items[i + 1]]; render(); } };
    roles.append(el);
  });
}
$('add').onclick = () => { if (items.length >= 20) { if (!running) setState('LIMIT', 'A workflow can have at most 20 roles.'); return; } items.push({name: '', instructions: '', skills: ''}); render(); };
function workspaceData() {
  return {version: 1, org: $('org').value, model: $('model').value, task: $('task').value, items: items.map(item => ({...item}))};
}
function applyWorkspace(data) {
  $('org').value = data.org; $('model').value = data.model; $('task').value = data.task;
  items = data.items.map(x => ({name: x.name, instructions: x.instructions, skills: x.skills})); render();
}
async function workspaceRequest(action, data = {}) {
  const response = await fetch('/workspace/' + action, {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Session': token}, body: JSON.stringify(data)});
  const result = await response.json();
  if (!response.ok) throw Error(result.error || 'Workspace request failed.');
  return result;
}
$('connect').onclick = async () => {
  const key = $('api-key').value;
  if (!key) { $('credential-status').textContent = 'Enter a key first.'; return; }
  try {
    const response = await fetch('/credential/connect', {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Session': token}, body: JSON.stringify({key})});
    if (!response.ok) throw Error('Key could not be connected.');
    $('credential-status').textContent = 'Session key connected. Model access has not been verified.';
  } catch (error) { $('credential-status').textContent = error.message; }
  finally { $('api-key').value = ''; }
};
$('disconnect').onclick = async () => {
  $('api-key').value = '';
  try {
    const response = await fetch('/credential/disconnect', {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Session': token}, body: '{}'});
    if (!response.ok) throw Error('Could not disconnect.');
    const data = await response.json();
    $('credential-status').textContent = data.environment_key_available ? 'Session key cleared. An environment key is still available until the server stops.' : 'Session key cleared. In-flight requests may continue.';
  } catch (error) { $('credential-status').textContent = error.message; }
};
$('save').onclick = async () => {
  try { await workspaceRequest('save', workspaceData()); if (!running) setState('SAVED', 'Workspace saved on this computer.'); }
  catch (error) { if (!running) setState('ERROR', error.message); }
};
$('load').onclick = async () => {
  if (!confirm('Replace the current office, task and roles with the saved workspace?')) return;
  try { const result = await workspaceRequest('load'); applyWorkspace(result.workspace); if (!running) setState('LOADED', 'Saved workspace loaded.'); }
  catch (error) { if (!running) setState('ERROR', error.message); }
};
$('clear').onclick = async () => {
  if (!confirm('Delete the saved workspace from this computer? Current fields and exports are unchanged.')) return;
  try { await workspaceRequest('clear'); if (!running) setState('IDLE', 'Saved workspace deleted. Current fields are unchanged.'); }
  catch (error) { if (!running) setState('ERROR', error.message); }
};
render();
$('export').onclick = () => {
  const data = JSON.stringify(workspaceData(), null, 2);
  const url = URL.createObjectURL(new Blob([data], {type: 'application/json'}));
  const link = document.createElement('a'); link.href = url; link.download = 'workbench-workspace.json'; link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
};
$('import').onclick = () => $('import-file').click();
$('import-file').onchange = async event => {
  const file = event.target.files[0]; event.target.value = '';
  if (!file) return;
  try {
    if (file.size > 100000) throw Error('File is too large.');
    const data = JSON.parse(await file.text());
    if (!data || data.version !== 1 || !Array.isArray(data.items) || data.items.length > 20 ||
        !['org', 'model', 'task'].every(k => typeof data[k] === 'string' && data[k].length <= 30000) ||
        !data.items.every(x => x && ['name', 'instructions', 'skills'].every(k => typeof x[k] === 'string' && x[k].length <= 14000))) throw Error('Invalid workspace file.');
    if (!confirm('Replace the current office, task and roles with this file?')) return;
    applyWorkspace(data);
    if (!running) setState('IMPORTED', 'Workspace imported. Save or export it to keep the changes.');
  } catch { if (!running) setState('ERROR', 'Could not import this workspace file.'); }
};
$('run').onclick = async () => {
  if (running) return;
  const snapshot = items.map(x => ({...x})), task = $('task').value, model = $('model').value;
  const consent = Workflow.authorize({roles: snapshot, task, model}, count => confirm(`Send the task and ${count} role(s) to OpenAI? Each role receives the previous output. Provider charges may apply.`));
  if (consent === 'invalid') {
    setState('NEEDS INPUT', 'Add a task, model, and at least one role with a name, responsibilities and skills.'); return;
  }
  if (consent === 'cancelled') {
    setState('CANCELLED', 'Run cancelled before any request was sent.'); return;
  }
  running = true; $('run').disabled = true; $('results').replaceChildren();
  try {
    await Workflow.run({roles: snapshot, task, model}, {
      onStep: (i, role) => setState('RUNNING', `Running step ${i + 1} of ${snapshot.length}: ${role.name}`),
      request: async payload => {
        const response = await fetch('/run', {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Session': token}, body: JSON.stringify(payload)});
        const data = await response.json();
        if (!response.ok) throw Error(typeof data.error === 'string' ? data.error : 'Request failed.');
        return data.output;
      },
      onResult: (i, role, text) => {
        const heading = document.createElement('h3'), output = document.createElement('pre');
        heading.className = 'result-title'; heading.textContent = `Step ${i + 1} · ${role.name}`; output.textContent = text;
        $('results').append(heading, output);
      }
    });
    setState('COMPLETED', 'All steps returned text. Review the outputs; completion does not verify their claims.');
  } catch (error) { setState('FAILED', `Workflow stopped. ${error.message}`); }
  finally { running = false; $('run').disabled = false; }
};
