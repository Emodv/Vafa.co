(() => {
  const search = document.getElementById('client-search');
  const industry = document.getElementById('client-industry');
  const cards = [...document.querySelectorAll('.client-card[data-category]')];
  const more = document.querySelector('.client-more');
  const count = document.getElementById('client-count');
  if (search && industry && cards.length) {
    document.querySelector('.directory-tools').hidden = false;
    let wasOpen = false, filtering = false;
    function filter() {
      const query = search.value.trim().toLocaleLowerCase();
      const active = Boolean(query) || industry.value !== 'All';
      if (active && !filtering) wasOpen = more.open;
      if (active) more.open = true;
      else if (filtering) more.open = wasOpen;
      filtering = active;
      let matches = 0;
      cards.forEach(card => {
        card.hidden = !(card.textContent.toLocaleLowerCase().includes(query) && (industry.value === 'All' || card.dataset.category === industry.value));
        if (!card.hidden) matches++;
      });
      count.textContent = `${matches} ${matches === 1 ? 'business' : 'businesses'}${active ? ' match' : ' to explore'}`;
      document.getElementById('client-empty').hidden = matches > 0;
      more.hidden = active && ![...more.querySelectorAll('.client-card')].some(card => !card.hidden);
    }
    search.addEventListener('input', filter);
    industry.addEventListener('change', filter);
    document.getElementById('client-reset').addEventListener('click', () => { search.value = ''; industry.value = 'All'; filter(); search.focus(); });
    filter();
  }
  const load = document.getElementById('load-calendar');
  const container = document.getElementById('booking-calendar');
  if (load && container) {
    load.hidden = false;
    load.addEventListener('click', () => {
      const frame = document.createElement('iframe');
      const theme = document.documentElement.dataset.theme === 'light' ? 'light' : 'dark';
      frame.src = `https://cal.com/emodvafa/30min?theme=${theme}`;
      frame.title = 'Book a conversation with Emod Vafa';
      frame.referrerPolicy = 'no-referrer-when-downgrade';
      container.replaceChildren(frame);
      container.hidden = false;
      load.hidden = true;
      frame.focus();
    }, {once: true});
  }
})();
