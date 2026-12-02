// Aftermovies: klik op een film -> speler met geluid in een overlay. Esc of klik naast de film sluit.
(() => {
  const modal = document.querySelector('.film-modal');
  if (!modal) return;
  const v = modal.querySelector('.fm-v');
  const t = modal.querySelector('.fm-t');
  let last = null;
  const close = () => { v.pause(); v.removeAttribute('src'); v.load(); modal.hidden = true; document.body.style.overflow = ''; if (last) last.focus(); };
  document.querySelectorAll('.film').forEach((b) => b.addEventListener('click', () => {
    last = b;
    v.src = b.dataset.src;
    v.poster = b.querySelector('img').src;
    t.textContent = b.dataset.title;
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
    v.play().catch(() => {});
    modal.querySelector('.fm-x').focus();
  }));
  modal.querySelector('.fm-x').addEventListener('click', close);
  modal.addEventListener('click', (e) => { if (e.target === modal) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !modal.hidden) close(); });
  // Achtergrondfilm in de hero stilzetten als iemand minder beweging wil
  const bg = document.querySelector('.fh-bg');
  if (bg && matchMedia('(prefers-reduced-motion: reduce)').matches) bg.pause();
})();
