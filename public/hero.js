(() => {
  const toggle = document.querySelector('.globe-toggle');
  const video = toggle?.querySelector('video');
  if (video) {
    const preference = matchMedia('(prefers-reduced-motion: reduce)');
    let userPaused = false, inView = true, loaded = false;
    const sync = () => {
      const shouldPlay = !userPaused && !preference.matches && inView && !document.hidden;
      toggle.disabled = preference.matches;
      toggle.setAttribute('aria-pressed', String(userPaused || preference.matches));
      toggle.setAttribute('aria-label', preference.matches ? 'Globe motion disabled by your preference' : userPaused ? 'Resume globe rotation' : 'Pause globe rotation');
      toggle.title = toggle.getAttribute('aria-label');
      if (shouldPlay) {
        if (!loaded) {
          video.querySelectorAll('source').forEach(source => { source.src = source.dataset.src; });
          loaded = true; video.load();
        }
        video.play().catch(() => { /* Poster remains available when playback is blocked. */ });
      } else video.pause();
    };
    toggle.addEventListener('click', () => { userPaused = !userPaused; sync(); });
    preference.addEventListener('change', sync);
    document.addEventListener('visibilitychange', sync);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries => { inView = entries[0].isIntersecting; sync(); }, {threshold: 0.01}).observe(toggle);
    }
    sync();
  }
})();
