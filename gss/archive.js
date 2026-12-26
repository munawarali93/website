// Schedules and abstracts remain available through native disclosures without JS.
const query = document.getElementById('query');
const matches = document.getElementById('matches');
const terms = [...document.querySelectorAll('.term')];
const normalize = value => value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
const rows = terms.map(term => [...term.querySelectorAll('tbody tr')].map(row => {
  const fields = [...row.querySelectorAll('time, strong, span, p')].map(item => item.textContent);
  return { row, text: normalize([term.id.replace('-', ' '), ...fields].join(' ')) };
}));

let savedState;
function filterArchive() {
  const words = normalize(query.value).trim().split(/\s+/).filter(Boolean);
  document.getElementById('archive-search').classList.toggle('filtering', words.length > 0);
  if (words.length && !savedState) savedState = terms.map(term => term.open);
  let total = 0;
  terms.forEach((term, index) => {
    let visible = 0;
    for (const { row, text } of rows[index]) {
      row.hidden = !words.every(word => text.includes(word));
      if (!row.hidden) visible++;
    }
    term.hidden = !visible;
    if (words.length) term.open = visible > 0;
    else if (savedState) term.open = savedState[index];
    total += visible;
  });
  if (!words.length) savedState = null;
  matches.textContent = words.length ? (total ? `${total} matching ${total === 1 ? 'entry' : 'entries'}` : 'No matching entries. Try another name or topic.') : '';
}

query.addEventListener('input', filterArchive);
document.getElementById('archive-search').hidden = false;
if (query.value) filterArchive();
