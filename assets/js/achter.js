// Achter MATRIX: knopjes die terugpraten, een ontwerp dat pas op de programmeeravond past, en een geluidsman die SUPER GEIL roept.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Q2: de tafel. Elke knop vertelt wat hij doet.
  const lcd = document.querySelector('.am-lcd span');
  const keys = [...document.querySelectorAll('.am-key')];
  const faders = [...document.querySelectorAll('.am-fd i')];
  let typing = 0;
  const type = (txt) => {
    if (!lcd) return;
    clearInterval(typing);
    if (reduce) { lcd.textContent = txt; return; }
    let n = 0; lcd.textContent = '';
    typing = setInterval(() => { lcd.textContent = txt.slice(0, ++n); if (n >= txt.length) clearInterval(typing); }, 22);
  };
  const pressed = new Set();
  keys.forEach((k, i) => k.addEventListener('click', () => {
    keys.forEach(o => o.classList.remove('on'));
    k.classList.add('on');
    pressed.add(i);
    type(k.dataset.say);
    faders.forEach((f, j) => f.style.setProperty('--v', (0.15 + ((i * 7 + j * 3) % 10) / 12).toFixed(2)));
    if (pressed.size === keys.length) {
      setTimeout(() => type(T('Alle twaalf geprobeerd. Jij mag de volgende show bedienen.', 'All twelve tried. You get to run the next show.', 'Alle zwölf probiert. Du darfst die nächste Show fahren.')), 1600);
    }
  }));

  // Q3: het ontwerp past niet, tot de programmeeravond. Scrollen bouwt de show op.
  const build = document.querySelector('.am-build');
  const steps = [...document.querySelectorAll('.am-steps li')];
  if (build && steps.length) {
    let last = -1;
    const set = (n) => {
      if (n === last) return; last = n;
      build.dataset.step = n;
      steps.forEach((s, i) => s.classList.toggle('on', i <= n));
    };
    if (reduce) set(steps.length - 1);
    else {
      const tick = () => {
        const r = build.getBoundingClientRect();
        const p = Math.min(0.999, Math.max(0, (innerHeight * 0.8 - r.top) / (innerHeight * 0.6)));
        set(Math.min(steps.length - 1, Math.floor(p * steps.length)));
      };
      addEventListener('scroll', tick, { passive: true });
      addEventListener('resize', tick);
      tick();
    }
    steps.forEach((s, i) => s.addEventListener('click', () => { last = -1; set(i); }));
  }

  // SUPER GEIL: komt binnen als je erbij bent, en nog een keer als je erop klikt
  const shout = document.querySelector('.am-shout');
  if (shout) {
    const go = () => { shout.classList.remove('go'); void shout.offsetWidth; shout.classList.add('go'); };
    new IntersectionObserver((es, ob) => es.forEach(e => { if (e.isIntersecting) { go(); ob.disconnect(); } }), { threshold: 0.6 }).observe(shout);
    shout.addEventListener('click', go);
  }
})();
