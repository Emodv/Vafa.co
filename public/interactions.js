(() => {
  // One event, one optional provider. No free text, email addresses, or query strings.
  const allowed = new Set(['work_with_me_click','experience_visit','venture_visit','growth_pathway','executive_pathway','partnership_pathway','calendar_click','calendar_open','email_click','linkedin_click','case_study_visit','insights_visit','email_copy','article_share','case_study_engagement','article_engagement','resume_print','phone_click','about_visit']);
  function track(name) {
    if (!allowed.has(name)) return;
    const payload = {event_category: 'vafa_public_site'};
    if (typeof window.gtag === 'function') window.gtag('event', name, payload);
    else if (typeof window.plausible === 'function') window.plausible(name);
    else if (Array.isArray(window.dataLayer)) window.dataLayer.push({event: name});
    window.dispatchEvent(new CustomEvent('vafa:interaction', {detail: {name}}));
  }
  document.addEventListener('click', event => {
    const target = event.target.closest('[data-track]');
    if (target) track(target.dataset.track);
    else {
      const anchor = event.target.closest('a[href]');
      const href = anchor?.getAttribute('href') || '';
      if (href.startsWith('mailto:')) track('email_click');
      else if (href.startsWith('https://ca.linkedin.com/in/emodvafa')) track('linkedin_click');
      else if (href.startsWith('https://cal.com/emodvafa')) track('calendar_click');
      if (event.target.closest('#print-experience')) track('resume_print');
    }
    const purpose = event.target.closest('[data-purpose]');
    if (purpose && select) { select.value = purpose.dataset.purpose; updatePurpose(); }
  });
  const select = document.getElementById('contact-purpose');
  const email = document.getElementById('purpose-email');
  const status = document.getElementById('contact-status');
  const address = document.getElementById('copy-email')?.dataset.email;
  function updatePurpose() {
    if (!select || !email || !address) return;
    email.href = `mailto:${address}?subject=${encodeURIComponent(select.value + ' — Vafa.co')}`;
  }
  select?.addEventListener('change', updatePurpose); updatePurpose();
  const copy = document.getElementById('copy-email');
  if (copy && navigator.clipboard?.writeText) {
    copy.hidden = false;
    copy.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(address); status.textContent = 'Email address copied.'; track('email_copy'); }
      catch { status.textContent = 'Copy is unavailable. You can select the email address or open the email link.'; }
    });
  }
  document.querySelectorAll('.share-note').forEach(button => {
    if (!navigator.share) return;
    button.hidden = false;
    button.addEventListener('click', async () => {
      try { await navigator.share({title: document.title, url: document.querySelector('link[rel="canonical"]').href}); track('article_share'); }
      catch { /* A cancelled share does not count as engagement. */ }
    });
  });
  const contentEvent = location.pathname.startsWith('/case-studies/') ? 'case_study_engagement' : /^\/insights\/[^/]+\/$/.test(location.pathname) ? 'article_engagement' : null;
  if (contentEvent) {
    let eligible = false, sent = false;
    const inspect = () => {
      if (sent || !eligible || document.hidden) return;
      const range = document.documentElement.scrollHeight - innerHeight;
      if (range > 0 && scrollY / range < 0.5) return;
      sent = true; track(contentEvent); window.removeEventListener('scroll', inspect);
    };
    window.addEventListener('scroll', inspect, {passive: true});
    setTimeout(() => { eligible = true; inspect(); }, 10000);
  }
  const loadCalendar = document.getElementById('load-calendar');
  loadCalendar?.addEventListener('click', () => track('calendar_open'), {once: true});
})();
