/* Navigation and portfolio exploration. Page content stays accessible without JS. */
(() => {
  const header = document.querySelector('.ev-header');
  const menu = document.querySelector('.ev-menu');
  const nav = document.getElementById('ev-nav');
  const narrow = window.matchMedia('(max-width: 760px)');
  if (header && menu && nav) {
    header.dataset.enhanced = 'true';
    menu.hidden = !narrow.matches;
    const close = (focus = false) => {
      nav.dataset.open = 'false'; menu.setAttribute('aria-expanded', 'false');
      if (focus) menu.focus();
    };
    menu.addEventListener('click', () => {
      const opening = menu.getAttribute('aria-expanded') !== 'true';
      menu.setAttribute('aria-expanded', String(opening));
      nav.dataset.open = String(opening);
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') close(true);
    });
    document.addEventListener('click', event => {
      if (!header.contains(event.target)) close();
    });
    nav.addEventListener('click', event => { if (event.target.closest('a')) close(); });
    narrow.addEventListener('change', () => { menu.hidden = !narrow.matches; close(); });
  }
  const input = document.getElementById('ev-search');
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.ev-brand')];
  const status = document.getElementById('ev-filter-status');
  if (!input || !status) return;
  let active = 'All';
  const update = () => {
    const query = input.value.trim().toLocaleLowerCase();
    let visible = 0;
    cards.forEach(card => {
      card.hidden = !((active === 'All' || card.dataset.field === active) && card.textContent.toLocaleLowerCase().includes(query));
      if (!card.hidden) visible += 1;
    });
    document.querySelectorAll('.ev-directory-group').forEach(group => {
      group.hidden = ![...group.querySelectorAll('.ev-brand')].some(card => !card.hidden);
    });
    status.textContent = visible ? `${visible} portfolio entries shown` : 'No matches. Try another name or choose All.';
  };
  buttons.forEach(button => button.addEventListener('click', () => {
    active = button.dataset.filter;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    update();
  }));
  input.addEventListener('input', update);
  update();
})();
