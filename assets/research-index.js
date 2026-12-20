(() => {
  const form = document.querySelector('#article-filters');
  if (!form) return;
  const search = document.querySelector('#article-search');
  const topic = document.querySelector('#article-topic');
  const entries = Array.from(document.querySelectorAll('.article-entry'));
  const empty = document.querySelector('#article-empty');
  function filter() {
    const tokens = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const entry of entries) {
      const text = entry.textContent.toLowerCase();
      const matches = (!topic.value || topic.value === entry.dataset.topic)
        && tokens.every(token => text.includes(token));
      entry.hidden = !matches;
      if (matches) shown++;
    }
    empty.hidden = shown !== 0;
  }
  form.hidden = false;
  form.addEventListener('submit', e => e.preventDefault());
  search.addEventListener('input', filter);
  topic.addEventListener('change', filter);
})();
