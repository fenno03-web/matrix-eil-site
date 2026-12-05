// Soundcheck: negen situaties. Elke keuze schuift jouw golf dichter bij (of verder van) die van MATRIX.
(() => {
  const root = document.querySelector('.sc');
  if (!root) return;
  const Q = JSON.parse(root.dataset.q), RES = JSON.parse(root.dataset.res);
  const LANG = document.documentElement.lang || 'nl';
  const L = (nl, en, de) => (LANG === 'en' ? en : LANG === 'de' ? de : nl);
  const $ = s => root.querySelector(s);
  const cv = $('.sc-wave'), ctx = cv.getContext('2d');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const MAX = Q.length * 3;
  let at = 0, pts = 0, done = 0, phase = Math.PI, target = Math.PI, raf = 0, pct = 0;

  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  // fase: start in tegenfase; elke vraag schuift naar 0 naar rato van je punten
  const aim = () => { const got = done ? pts / (done * 3) : 0; target = Math.PI * (1 - got) * (done / Q.length) + Math.PI * (1 - done / Q.length); };

  // ---------------------------------------------------------------- scope
  let W = 0, H = 0;
  const fit = () => { const d = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
  const wave = (ph, col, wdt, t) => {
    ctx.beginPath();
    for (let x = 0; x <= W; x += 3) {
      const y = H / 2 + Math.sin(x / W * Math.PI * 6 - t * 2 + ph) * H * .3 * (.85 + .15 * Math.sin(t + x / 90));
      x ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.strokeStyle = col; ctx.lineWidth = wdt; ctx.stroke();
  };
  const draw = now => {
    const t = still ? 0 : now / 1000;
    phase += (target - phase) * .05;
    ctx.clearRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(255,255,255,.06)'; ctx.lineWidth = 1;
    for (let i = 1; i < 8; i++) { ctx.beginPath(); ctx.moveTo(W * i / 8, 0); ctx.lineTo(W * i / 8, H); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(0, H / 2); ctx.lineTo(W, H / 2); ctx.stroke();
    ctx.globalCompositeOperation = 'lighter';
    wave(0, 'rgba(236,10,140,.95)', 2.5, t);
    wave(phase, 'rgba(239,233,223,.85)', 1.5, t);
    ctx.globalCompositeOperation = 'source-over';
    $('.sc-phase b').textContent = done ? Math.round(phase / Math.PI * 180) + '°' : '—';
    raf = requestAnimationFrame(draw);
  };

  // ---------------------------------------------------------------- vragen
  const ask = () => {
    const q = Q[at];
    $('.sc-n b').textContent = String(at + 1).padStart(2, '0');
    $('.sc-text').textContent = q.q;
    const o = $('.sc-opts');
    o.innerHTML = '';
    shuffle(q.a.slice()).forEach(a => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'sc-o'; b.textContent = a.t;
      b.addEventListener('click', () => pick(b, a.p));
      o.appendChild(b);
    });
    $('.sc-q').classList.remove('out');
  };
  const pick = (b, p) => {
    root.querySelectorAll('.sc-o').forEach(x => { x.disabled = true; });
    b.classList.add('on');
    pts += p; done++; aim();
    setTimeout(() => {
      $('.sc-q').classList.add('out');
      setTimeout(() => { at++; at < Q.length ? ask() : finish(); }, 260);
    }, 420);
  };
  const finish = () => {
    pct = Math.round(pts / MAX * 100);
    const key = pct >= 80 ? 'top' : pct >= 50 ? 'mid' : 'low';
    $('.sc-q').hidden = true; $('.sc-end').hidden = false;
    $('.sc-rank').textContent = RES[key][0];
    $('.sc-pct').innerHTML = `${pct}<small>% ${L('in fase', 'in phase', 'in Phase')}</small>`;
    $('.sc-line').textContent = RES[key][1];
    $('.sc-top-btns').hidden = key === 'low';
    root.classList.toggle('is-sync', key === 'top');
  };
  const begin = () => {
    at = 0; pts = 0; done = 0; aim();
    $('.sc-intro').hidden = true; $('.sc-end').hidden = true; $('.sc-q').hidden = false;
    root.classList.remove('is-sync');
    ask();
  };
  $('.sc-go').addEventListener('click', begin);
  $('.sc-again').addEventListener('click', begin);
  $('.sc-share').addEventListener('click', async () => {
    const txt = L(`Ik zit ${pct}% in fase met MATRIX E.I.L. Doe jij de soundcheck?`, `I am ${pct}% in phase with MATRIX E.I.L. Will you run the soundcheck?`, `Ich bin zu ${pct}% in Phase mit MATRIX E.I.L. Machst du den Soundcheck?`);
    try { if (navigator.share) await navigator.share({ text: txt, url: location.href }); else { await navigator.clipboard.writeText(txt + ' ' + location.href); $('.sc-share').textContent = L('Gekopieerd', 'Copied', 'Kopiert'); } } catch (e) { /* geannuleerd */ }
  });

  new ResizeObserver(fit).observe(cv);
  fit();
  new IntersectionObserver(es => es.forEach(e => { cancelAnimationFrame(raf); if (e.isIntersecting) raf = requestAnimationFrame(draw); })).observe(cv);
})();
