(() => {
 const globe = document.querySelector('.globe-toggle');
 const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
 let paused = motion.matches;
 const updateGlobe = () => {
   if (!globe) return;
   const stopped = paused || motion.matches;
   globe.querySelector('img').src = stopped ? '/globe-poster.png' : '/globe-turning.webp';
   globe.setAttribute('aria-pressed', String(stopped));
   globe.setAttribute('aria-label', motion.matches ? 'Globe rotation disabled by reduced motion preference' : stopped ? 'Resume globe rotation' : 'Pause globe rotation');
   globe.title = globe.getAttribute('aria-label');
   globe.disabled = motion.matches;
 };
 globe?.addEventListener('click', () => { paused = !paused; updateGlobe(); });
 motion.addEventListener('change', () => { paused = motion.matches; updateGlobe(); });
 updateGlobe();
 const rail = document.querySelector('.orbit-rail');
 if (!rail) return;
 const buttons = [...document.querySelectorAll('[data-orbit-direction]')];
 const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
 const paint = () => buttons.forEach(button => {
   button.disabled = Number(button.dataset.orbitDirection) < 0 ? rail.scrollLeft <= 2 : rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 2;
 });
 buttons.forEach(button => button.addEventListener('click', () => {
   const card = rail.querySelector('.orbit-card');
   rail.scrollBy({left: Number(button.dataset.orbitDirection) * (card.getBoundingClientRect().width + parseFloat(getComputedStyle(rail).gap)), behavior: reduced.matches ? 'auto' : 'smooth'});
 }));
 rail.addEventListener('scroll', paint, {passive: true});
 window.addEventListener('resize', paint);
 paint();
})();
