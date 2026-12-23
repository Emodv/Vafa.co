(() => {
  const rail = document.getElementById('dealer-rail');
  if (!rail) return;
  const previous = document.querySelector('[data-dealer-prev]');
  const next = document.querySelector('[data-dealer-next]');
  const status = document.getElementById('dealer-gallery-status');
  const controls = document.querySelector('.dealer-gallery-controls');
  const cards = [...rail.children];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  function update() {
    previous.disabled = rail.scrollLeft <= 2;
    next.disabled = rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 2;
    const box = rail.getBoundingClientRect();
    const visible = cards.map((card, index) => ({box: card.getBoundingClientRect(), index}))
      .filter(item => item.box.right > box.left + 8 && item.box.left < box.right - 8);
    if (visible.length) status.textContent = `${visible[0].index + 1}–${visible.at(-1).index + 1} of ${cards.length}`;
  }
  function move(direction) {
    rail.scrollBy({left: direction * (cards[0].getBoundingClientRect().width + 14), behavior: reduced.matches ? 'instant' : 'smooth'});
  }
  previous.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  rail.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault(); move(event.key === 'ArrowRight' ? 1 : -1);
    }
  });
  let frame;
  rail.addEventListener('scroll', () => {
    cancelAnimationFrame(frame); frame = requestAnimationFrame(update);
  }, {passive: true});
  window.addEventListener('resize', update);
  controls.hidden = false;
  update();
})();
