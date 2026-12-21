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
$('save').onclick = () => {
  try {
    localStorage.setItem('aws-workspace', JSON.stringify({org: $('org').value, model: $('model').value, task: $('task').value, items}));
    if (!running) setState('SAVED', 'Workspace saved in this browser for this server address.');
  } catch { if (!running) setState('ERROR', 'Browser storage is unavailable; workspace was not saved.'); }
};
$('clear').onclick = () => {
  try { localStorage.removeItem('aws-workspace'); if (!running) setState('IDLE', 'Saved workspace cleared. Current fields are unchanged.'); }
  catch { if (!running) setState('ERROR', 'Could not clear browser storage.'); }
};
try {
  const saved = JSON.parse(localStorage.getItem('aws-workspace'));
  if (saved && typeof saved === 'object') {
    $('org').value = typeof saved.org === 'string' ? saved.org : '';
    $('model').value = typeof saved.model === 'string' ? saved.model : '';
    $('task').value = typeof saved.task === 'string' ? saved.task : '';
    items = Array.isArray(saved.items) ? saved.items.filter(x => x && typeof x === 'object').map(x => ({name: typeof x.name === 'string' ? x.name : '', instructions: typeof x.instructions === 'string' ? x.instructions : '', skills: typeof x.skills === 'string' ? x.skills : ''})) : [];
  }
} catch { /* Storage is optional. */ }
render();
$('export').onclick = () => {
  const data = JSON.stringify({version: 1, org: $('org').value, model: $('model').value, task: $('task').value, items}, null, 2);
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
    $('org').value = data.org; $('model').value = data.model; $('task').value = data.task;
    items = data.items.map(x => ({name: x.name, instructions: x.instructions, skills: x.skills})); render();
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
