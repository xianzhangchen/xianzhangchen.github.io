(() => {
  'use strict';
  const root = document.querySelector('.pub-index');
  if (!root) return;
  const zh = root.dataset.lang === 'zh';
  const search = root.querySelector('#publication-search');
  const year = root.querySelector('#publication-year');
  const kinds = root.querySelectorAll('[data-kind]');
  const count = root.querySelector('#publication-count');
  const results = root.querySelector('.pub-results');
  const empty = root.querySelector('#publication-empty');
  const normalize = text => text.normalize('NFD').replace(/\p{M}/gu, '')
    .toLowerCase().replace(/[−–—-]/g, ' ').replace(/\s+/g, ' ').trim();
  const aliases = new Map([
    ['石墨烯', 'graphene'], ['交错磁', 'altermagnet'], ['量子疤痕', 'scar'],
    ['拓扑', 'topolog'], ['输运', 'transport'], ['自旋', 'spin'],
    ['超导', 'superconduct'], ['约瑟夫森', 'josephson'], ['陈宪章', 'x. z. chen'],
    ['xian zhang chen', 'x. z. chen'], ['xianzhang chen', 'x. z. chen']
  ]);
  const groups = [...root.querySelectorAll('.publication-group')].map(group => ({
    group,
    records: [...group.querySelectorAll('.publication-item')].map(item => ({
      item, haystack: normalize(item.dataset.search)
    }))
  }));
  let kind = '';

  function filter() {
    let query = normalize(search.value);
    for (const [key, value] of aliases) query = query.replaceAll(key, ' ' + value + ' ');
    const terms = query.trim().split(/\s+/);
    let matches = 0;
    for (const {group, records} of groups) {
      const wrongYear = year.value && group.dataset.year !== year.value;
      let visible = 0;
      for (const {item, haystack} of records) {
        item.hidden = wrongYear || (kind && kind !== item.dataset.status)
          || !terms.every(term => haystack.includes(term));
        if (!item.hidden) visible++;
      }
      group.hidden = visible === 0;
      matches += visible;
    }
    for (const button of kinds) {
      button.setAttribute('aria-pressed', String(kind === button.dataset.kind));
    }
    results.hidden = !kind && !year.value && !search.value.trim();
    count.textContent = zh ? '共 ' + matches + ' 篇' : matches + (matches === 1 ? ' paper' : ' papers');
    empty.hidden = matches !== 0;
  }

  function reset() {
    kind = '';
    search.value = '';
    year.value = '';
    filter();
  }

  // Keep inbound links to individual results usable after a narrow search.
  function revealLinkedEntry() {
    const target = document.getElementById(location.hash.slice(1));
    if (target && root.contains(target) && target.closest('[hidden]')) {
      reset();
      target.scrollIntoView({block: 'start'});
    }
  }

  search.addEventListener('input', filter);
  year.addEventListener('change', filter);
  root.querySelector('.pub-reset').addEventListener('click', () => {
    reset();
    search.focus({preventScroll: true});
  });
  for (const button of kinds) {
    button.addEventListener('click', () => {
      kind = button.dataset.kind;
      filter();
    });
  }
  window.addEventListener('hashchange', revealLinkedEntry);
  root.querySelector('.pub-filters').hidden = false;
  filter();
  revealLinkedEntry();

  for (const button of root.querySelectorAll('.pub-copy')) {
    const details = button.closest('.publication-item').querySelector('.pub-bib');
    const code = details.querySelector('code');
    const label = button.querySelector('span');
    const original = label.textContent;
    let timer;
    button.hidden = false;
    details.hidden = true;
    button.addEventListener('click', async () => {
      clearTimeout(timer);
      try {
        await navigator.clipboard.writeText(code.textContent);
        label.textContent = zh ? '已复制' : 'Copied';
        details.hidden = true;
      } catch {
        // For non-HTTPS previews or clipboard restrictions, offer selectable text.
        details.hidden = false;
        details.open = true;
        const selection = window.getSelection();
        if (selection) selection.selectAllChildren(code);
        label.textContent = zh ? '请手动复制' : 'Copy manually';
      }
      timer = setTimeout(() => { label.textContent = original; }, 2500);
    });
  }
})();
