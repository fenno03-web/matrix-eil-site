// METRON-signaal op de home: schuift na een paar seconden (of zodra je voorbij de hero scrolt) in,
// "lockt" op het tempo en wijst naar de beta-aanmelding. Wegklikken verkleint het tot een pil,
// die keuze wordt onthouden. Na een aanmelding (metron-beta.js zet 'done') verschijnt het niet meer.
(() => {
  const sig = document.getElementById('metron-signal');
  const pill = document.querySelector('.mt-pill');
  if (!sig || !pill) return;
  const KEY = 'argus.metron.signal';
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const set = (v) => { try { localStorage.setItem(KEY, v); } catch (e) { /* privévenster: dan maar niet onthouden */ } };
  const state = get();
  if (state === 'done') return;

  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const BPM = 128;
  const beat = 60000 / BPM;
  const v = sig.querySelector('.mt-v');
  const lock = sig.querySelector('.mt-lock');
  const beats = [...sig.querySelectorAll('.mt-beats i')];
  const lockTxt = { nl: 'gelockt', en: 'locked', de: 'gelockt' }[document.documentElement.lang] || 'locked';
  let tick = null;

  function sync() {
    // Tempo zoeken: getal zoekt rond, valt dan op 128.0 en de beats gaan mee.
    clearInterval(tick);
    sig.classList.remove('locked');
    if (calm) { v.textContent = BPM.toFixed(1); lock.textContent = lockTxt; sig.classList.add('locked'); return; }
    const t0 = performance.now();
    const dur = 1500;
    (function hunt(now) {
      const k = Math.min(1, (now - t0) / dur);
      const wobble = (1 - k) * (Math.sin(now / 37) * 22 + Math.sin(now / 91) * 9);
      v.textContent = (BPM * (0.35 + 0.65 * (1 - Math.pow(1 - k, 3))) + wobble).toFixed(1).padStart(5, '0');
      if (k < 1) return requestAnimationFrame(hunt);
      v.textContent = BPM.toFixed(1);
      lock.textContent = lockTxt;
      sig.classList.add('locked');
      let n = 0;
      tick = setInterval(() => {
        beats.forEach((b, i) => b.classList.toggle('on', i === n % 4));
        n++;
      }, beat);
    })(t0);
  }

  function open(auto) {
    pill.hidden = true;
    pill.setAttribute('aria-expanded', 'true');
    sig.hidden = false;
    requestAnimationFrame(() => requestAnimationFrame(() => sig.classList.add('in')));
    setTimeout(sync, calm ? 0 : 450);
    if (!auto) sig.querySelector('.mt-go').focus({ preventScroll: true });
  }

  function minimise() {
    sig.classList.remove('in');
    clearInterval(tick);
    pill.setAttribute('aria-expanded', 'false');
    set('min');
    setTimeout(() => { sig.hidden = true; pill.hidden = false; requestAnimationFrame(() => pill.classList.add('in')); }, calm ? 0 : 380);
  }

  sig.querySelector('.mt-x').addEventListener('click', minimise);
  pill.addEventListener('click', () => { pill.classList.remove('in'); open(false); });
  sig.querySelector('.mt-go').addEventListener('click', () => set('min'));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && sig.classList.contains('in')) minimise(); });

  if (state === 'min') {
    // Al eens gezien: alleen de kleine pil, pas als je begint te scrollen.
    const showPill = () => { if (scrollY > 200) { pill.hidden = false; requestAnimationFrame(() => pill.classList.add('in')); removeEventListener('scroll', showPill); } };
    addEventListener('scroll', showPill, { passive: true });
    showPill();
    return;
  }

  // Eerste bezoek: na 5 seconden, of eerder zodra de hero half uit beeld is.
  let shown = false;
  const go = () => { if (shown) return; shown = true; removeEventListener('scroll', onScroll); open(true); };
  const hero = document.querySelector('.hero');
  const onScroll = () => { if (!hero || scrollY > hero.offsetHeight * 0.5) go(); };
  addEventListener('scroll', onScroll, { passive: true });
  setTimeout(go, 5000);
})();
