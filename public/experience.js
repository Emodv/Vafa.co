(() => {
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.brand-card')];
  const search = document.getElementById('brand-search');
  const count = document.getElementById('result-count');
  const empty = document.getElementById('empty-state');
  const fullList = document.getElementById('full-list');
  let openedByFilter = false;
  let settingFullList = false;
  fullList?.addEventListener('toggle', () => { if (!settingFullList) openedByFilter = false; });
  const params = new URLSearchParams(window.location.search);
  const industryPage = [...document.querySelectorAll('[data-industry-page]')].find(link => link.dataset.industryPage === params.get('industry'));
  if (industryPage) { window.location.replace(industryPage.href); return; }
  let filter = buttons.some(button => button.dataset.filter === params.get('industry')) ? params.get('industry') : 'All';
  search.value = params.get('brand') || '';
  buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === filter)));
  function update() {
    const query = search.value.trim().toLowerCase();
    const active = filter !== 'All' || query !== '';
    if (fullList) {
      settingFullList = true;
      if (active) { if (!fullList.open) { fullList.open = true; openedByFilter = true; } }
      else if (openedByFilter) { fullList.open = false; openedByFilter = false; }
      settingFullList = false;
    }
    let visible = 0;
    cards.forEach(card => {
      card.hidden = (filter !== 'All' && card.dataset.industry !== filter) || !card.textContent.toLowerCase().includes(query);
      if (!card.hidden) visible++;
    });
    count.textContent = `${visible} selected ${visible === 1 ? 'profile' : 'profiles'}`;
    empty.hidden = visible !== 0;
    document.querySelectorAll('.tier-heading').forEach(heading => {
      const grid = heading.nextElementSibling;
      heading.hidden = Boolean(grid && ![...grid.querySelectorAll('.brand-card')].some(card => !card.hidden));
    });
  }
  buttons.forEach(button => button.addEventListener('click', () => {
    filter = button.dataset.filter;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    update();
  }));
  update();
  search.addEventListener('input', update);
  document.getElementById('print-experience').addEventListener('click', () => window.print());
  let openStates;
  window.addEventListener('beforeprint', () => {
    openStates = [...document.querySelectorAll('details')].map(el => [el, el.open]);
    openStates.forEach(([el]) => { el.open = true; });
  });
  window.addEventListener('afterprint', () => openStates?.forEach(([el, open]) => { el.open = open; }));
})();
