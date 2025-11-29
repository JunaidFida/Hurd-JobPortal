// job_form.js
document.addEventListener('DOMContentLoaded', () => {
  const jobForm = document.getElementById('jobForm');
  if (!jobForm) {
    return;
  }

  const recommended = [
    "Ratios", "Enterprise Solution Design", "Analytical Skills", "Business",
    "Insurance", "Commercial Insurance", "Underwriting", "Actuarial Science",
    "Negotiation", "Portfolio Management"
  ];

  const skillInput = document.getElementById('skillInput');
  const suggestionsDiv = document.getElementById('skillSuggestions');
  const chipsDiv = document.getElementById('skillChips');
  const desc = document.getElementById('description');
  const descCount = document.getElementById('descCount');
  const resetBtn = document.getElementById('resetBtn');
  const previewBtn = document.getElementById('previewBtn');
  const previewBody = document.getElementById('previewBody');
  const skillsField = document.getElementById('skillsField');
  const jobFuncSelect = document.getElementById('jobFunc');
  const submitBtn = document.getElementById('submitBtn');

  let skills = [];
  if (skillsField.value) {
    skills = skillsField.value.split(',').map(s => s.trim()).filter(Boolean);
  }

  // render suggestions buttons
  function renderSuggestions() {
    suggestionsDiv.innerHTML = '';
    recommended.forEach(s => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'btn btn-outline-secondary btn-sm';
      b.textContent = s;
      b.onclick = () => addSkill(s);
      suggestionsDiv.appendChild(b);
    });
  }

  function renderChips() {
    chipsDiv.innerHTML = '';
    skills.forEach((s, i) => {
      const chip = document.createElement('div');
      chip.className = 'skill-chip';
      chip.innerHTML = `<span>${s}</span><span class="remove badge bg-transparent text-danger"><i class="bi bi-x-lg"></i></span>`;
      chip.querySelector('.remove').onclick = () => {
        skills.splice(i, 1);
        renderChips();
      };
      chipsDiv.appendChild(chip);
    });
  }

  function addSkill(value) {
    if (!value) return;
    value = value.trim();
    if (!value) return;
    if (skills.includes(value)) return;
    if (skills.length >= 10) {
      alert('Maximum 10 skills allowed.');
      return;
    }
    skills.push(value);
    skillInput.value = '';
    renderChips();
    syncHiddenField();
  }

  // Enter key to add
  skillInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.preventDefault();
      addSkill(skillInput.value);
    }
  });

  // simple autocomplete filter on input
  skillInput.addEventListener('input', () => {
    const q = skillInput.value.trim().toLowerCase();
    suggestionsDiv.innerHTML = '';
    const matches = recommended.filter(s => s.toLowerCase().includes(q));
    matches.slice(0, 8).forEach(s => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'btn btn-outline-secondary btn-sm';
      b.textContent = s;
      b.onclick = () => addSkill(s);
      suggestionsDiv.appendChild(b);
    });
  });

  // description count
  desc.addEventListener('input', () => {
    const len = desc.value.length;
    descCount.textContent = len;
    if (len > 2000) desc.value = desc.value.slice(0, 2000);
  });

  jobFuncSelect.addEventListener('change', () => {
    const selected = Array.from(jobFuncSelect.selectedOptions);
    if (selected.length > 3) {
      selected.pop().selected = false;
      alert('Please select up to 3 job functions.');
    }
  });

  // reset
  resetBtn.addEventListener('click', (e) => {
    e.preventDefault();
    if (!confirm('Reset the form?')) return;
    document.getElementById('jobForm').reset();
    desc.value = '';
    descCount.textContent = '0';
    skills = [];
    renderChips();
    syncHiddenField();
  });

  // preview
  previewBtn.addEventListener('click', (e) => {
    e.preventDefault();
    buildPreview();
  });

  // quick submit without preview
  submitBtn.addEventListener('click', (e) => {
    e.preventDefault();
    syncHiddenField();
    jobForm.submit();
  });

  function buildPreview() {
    const company = document.getElementById('company').value || '(No company)';
    const title = document.getElementById('jobTitle').value || '(No title)';
    const workplace = document.getElementById('workplace').value;
    const location = document.getElementById('location').value;
    const employment = document.getElementById('employment').value;
    const seniority = document.getElementById('seniority').value;
    const industries = document.getElementById('industries').value;
    const jobFuncSel = Array.from(document.getElementById('jobFunc').selectedOptions).map(o => o.value);
    if (jobFuncSel.length > 3) {
      alert('Please select up to 3 job functions.');
      return;
    }

    let html = `<h4 class="mb-2">${title}</h4>`;
    html += `<p class="text-muted mb-1"><strong>${company}</strong> — ${location}</p>`;
    html += `<p><strong>Workplace:</strong> ${workplace} &nbsp; <strong>Employment:</strong> ${employment} &nbsp; <strong>Seniority:</strong> ${seniority}</p>`;
    html += `<p><strong>Industries:</strong> ${industries || '(none)'}</p>`;
    html += `<p><strong>Job functions:</strong> ${jobFuncSel.length ? jobFuncSel.join(', ') : '(none)'}</p>`;
    html += `<hr>`;
    html += `<h6>Description</h6><p>${escapeHtml(desc.value).replace(/\n/g,'<br>') || '(no description)'}</p>`;
    html += `<h6>Skills</h6>`;
    html += skills.length ? `<p>${skills.join(', ')}</p>` : '<p>(no skills)</p>';

    previewBody.innerHTML = html;
    const previewModal = new bootstrap.Modal(document.getElementById('previewModal'));
    previewModal.show();
  }

  // confirm submit sends the form to backend
  document.getElementById('confirmSubmit').addEventListener('click', () => {
    // simple validation
    const company = document.getElementById('company').value.trim();
    const title = document.getElementById('jobTitle').value.trim();
    if (!company || !title) {
      alert('Please fill required fields: Company and Job title.');
      return;
    }
    const jobFuncSel = Array.from(jobFuncSelect.selectedOptions);
    if (jobFuncSel.length > 3) {
      alert('Please select up to 3 job functions.');
      return;
    }
    syncHiddenField();
    jobForm.submit();
  });

  // utility: escape html
  function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/[&<>"'`=\/]/g, function(s) {
      return ({
        '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;','`':'&#96;','=':'&#61;','/':'&#47;'
      })[s];
    });
  }

  function syncHiddenField() {
    skillsField.value = skills.join(',');
  }

  // initial render
  renderSuggestions();
  renderChips();
  syncHiddenField();
});
