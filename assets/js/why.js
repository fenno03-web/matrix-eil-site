// Waarom MATRIX: een crossfader van A (gangbaar) naar B (MATRIX), en tellers die oplopen.
(() => {
  const root = document.querySelector('.wx');
  if (!root) return;
  const fader = root.querySelector('.wx-fader');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const set = v => { fader.value = v; root.style.setProperty('--x', (v / 100).toFixed(3)); root.classList.toggle('is-b', v >= 50); };
  let touched = false;
  fader.addEventListener('input', () => { touched = true; set(+fader.value); });
  // de eerste keer in beeld: de fader schuift vanzelf naar B
  const sweep = () => {
    if (touched) return;
    if (still) return set(100);
    const t0 = performance.now(), D = 2600;
    const step = now => {
      if (touched) return;
      const k = Math.min(1, (now - t0) / D), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
      set(Math.round(e * 100));
      if (k < 1) requestAnimationFrame(step);
    };
    setTimeout(() => requestAnimationFrame(step), 700);
  };
  set(0);
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.disconnect(); sweep(); } }), { threshold: .6 });
  io.observe(root.querySelector('.wx-xf'));

  // tellers
  const nums = document.querySelectorAll('.wx-stat b[data-to]');
  const count = el => {
    const to = +el.dataset.to;
    if (still) { el.textContent = to; return; }
    const t0 = performance.now(), D = 1400;
    const step = now => { const k = Math.min(1, (now - t0) / D); el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io2.unobserve(e.target); count(e.target); } }), { threshold: .5 });
  nums.forEach(n => io2.observe(n));
})();
