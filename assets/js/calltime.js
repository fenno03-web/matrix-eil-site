// Call time: een showdag in twaalf momenten. De klok loopt mee, de lucht wordt nacht, en aan het eind volgt je rol.
(() => {
  const root = document.querySelector('.ct');
  if (!root) return;
  const D = JSON.parse(root.dataset.ct), M = D.m, R = D.r, KEYS = Object.keys(R);
  const LANG = document.documentElement.lang || 'nl';
  const L = (nl, en, de) => (LANG === 'en' ? en : LANG === 'de' ? de : nl);
  const $ = s => root.querySelector(s);
  const cv = $('.ct-cv'), ctx = cv.getContext('2d');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hour = tc => { const [h, m] = tc.split(':').map(Number); return (h < 8 ? h + 24 : h) + m / 60; };
  let at = -1, hNow = 8, hTo = 8, picks = [], raf = 0;

  // ---------------------------------------------------------------- lucht
  const SKY = [[8, [120, 160, 190], [210, 205, 190]], [12, [110, 160, 205], [215, 220, 215]], [16, [150, 160, 180], [220, 190, 150]],
    [18.5, [90, 70, 110], [235, 120, 70]], [20, [30, 22, 50], [90, 40, 70]], [21.5, [6, 6, 14], [20, 12, 26]], [27, [4, 4, 10], [12, 8, 18]]];
  const mix = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const skyAt = h => {
    for (let i = 0; i < SKY.length - 1; i++) {
      if (h <= SKY[i + 1][0]) { const k = (h - SKY[i][0]) / (SKY[i + 1][0] - SKY[i][0]); return [mix(SKY[i][1], SKY[i + 1][1], k), mix(SKY[i][2], SKY[i + 1][2], k)]; }
    }
    return [SKY[SKY.length - 1][1], SKY[SKY.length - 1][2]];
  };
  let W = 0, H = 0;
  const fit = () => { const d = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
  const draw = now => {
    const t = still ? 0 : now / 1000;
    const [top, bot] = skyAt(hNow);
    const g = ctx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, `rgb(${top})`); g.addColorStop(1, `rgb(${bot})`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    // zon of maan op een boog
    const night = hNow >= 20.5;
    if (!night) {
      const k = (hNow - 7) / 13, x = W * (.08 + .84 * k), y = H * (.78 - Math.sin(Math.PI * k) * .6);
      const sg = ctx.createRadialGradient(x, y, 2, x, y, 60); sg.addColorStop(0, 'rgba(255,240,200,.95)'); sg.addColorStop(.25, 'rgba(255,200,120,.35)'); sg.addColorStop(1, 'rgba(255,200,120,0)');
      ctx.fillStyle = sg; ctx.fillRect(x - 60, y - 60, 120, 120);
    } else {
      const k = (hNow - 20.5) / 7, x = W * (.15 + .7 * k), y = H * (.2 + Math.abs(k - .5) * .2);
      ctx.fillStyle = 'rgba(235,235,245,.85)'; ctx.beginPath(); ctx.arc(x, y, 8, 0, 7); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,.55)'; for (let i = 0; i < 50; i++) ctx.fillRect((i * 91.7) % W, (i * 37.3) % (H * .55), 1, 1);
    }
    // podium
    const sw = Math.min(W * .5, 520), sx = (W - sw) / 2, deck = H * .78, truss = H * .3;
    const show = Math.max(0, Math.min(1, (hNow - 19.6) / .8)) * (hNow < 26.8 ? 1 : Math.max(0, 1 - (hNow - 26.8) * 5));
    if (show > 0) {
      ctx.globalCompositeOperation = 'lighter';
      const n = 8, beat = (t * 2.2) % 1, kick = Math.pow(1 - beat, 3);
      const col = hNow < 22 ? [255, 170, 80] : hNow < 24 ? [236, 10, 140] : [60, 203, 224];
      for (let i = 0; i < n; i++) {
        const x = sx + sw * (i + .5) / n, a = Math.sin(t * 1.3 + i * .8) * .5;
        const ex = x + Math.sin(a) * H, ey = truss + Math.cos(a) * H;
        const lg = ctx.createLinearGradient(x, truss, ex, ey);
        lg.addColorStop(0, `rgba(${col},${(.35 + .3 * kick) * show})`); lg.addColorStop(1, `rgba(${col},0)`);
        ctx.fillStyle = lg; ctx.beginPath(); ctx.moveTo(x - 1, truss + 4); ctx.lineTo(x + 1, truss + 4);
        ctx.lineTo(ex + Math.cos(a) * 12, ey - Math.sin(a) * 12); ctx.lineTo(ex - Math.cos(a) * 12, ey + Math.sin(a) * 12); ctx.fill();
      }
      ctx.globalCompositeOperation = 'source-over';
      ctx.fillStyle = `rgba(${col},${.5 * show})`; ctx.fillRect(sx + sw * .25, deck - H * .26, sw * .5, H * .2);
    }
    ctx.fillStyle = '#0a0a0a';
    ctx.fillRect(sx - 8, truss - 8, sw + 16, 8); ctx.fillRect(sx - 8, truss - 8, 6, deck - truss + 8); ctx.fillRect(sx + sw + 2, truss - 8, 6, deck - truss + 8);
    ctx.fillRect(sx - 14, deck, sw + 28, 10);
    ctx.fillStyle = '#030303'; ctx.fillRect(0, deck + 10, W, H);
    // huislicht aan na de laatste track
    if (hNow > 26.8) { const hl = ctx.createRadialGradient(W / 2, truss, 10, W / 2, truss, W * .6); hl.addColorStop(0, 'rgba(255,244,225,.35)'); hl.addColorStop(1, 'rgba(255,244,225,0)'); ctx.fillStyle = hl; ctx.fillRect(0, 0, W, H); }
    // publiek komt binnen vanaf 20:00
    const crowd = Math.max(0, Math.min(1, (hNow - 19.8) / 2)) * (hNow < 26.9 ? 1 : 0);
    if (crowd > 0) {
      ctx.fillStyle = show ? `rgba(${hNow < 22 ? '40,26,20' : hNow < 24 ? '38,14,30' : '14,30,36'},1)` : '#141214';
      for (let x = 6; x < W; x += 13) {
        if ((x * 7919) % 100 / 100 > crowd) continue;
        const bob = show ? Math.max(0, Math.sin(t * 13.8 + x)) * 3 : 0;
        ctx.beginPath(); ctx.arc(x, H - 26 - (x * 31 % 12) - bob, 6, 0, 7); ctx.fill(); ctx.fillRect(x - 5, H - 21 - (x * 31 % 12) - bob, 10, 30);
      }
    }
    raf = requestAnimationFrame(draw);
  };

  // ---------------------------------------------------------------- klok
  const clock = $('.ct-clock b');
  const fmt = h => { const hh = Math.floor(h) % 24, mm = Math.floor((h % 1) * 60), ss = Math.floor(((h * 60) % 1) * 60); return [hh, mm, ss].map(v => String(v).padStart(2, '0')).join(':'); };
  const run = (to, done) => {
    const from = hNow, t0 = performance.now(), dur = still ? 0 : 1100;
    hTo = to;
    const step = now => {
      const k = dur ? Math.min(1, (now - t0) / dur) : 1, e = 1 - Math.pow(1 - k, 3);
      hNow = from + (to - from) * e; clock.textContent = fmt(hNow);
      if (k < 1) requestAnimationFrame(step); else if (done) done();
    };
    requestAnimationFrame(step);
  };

  // ---------------------------------------------------------------- verloop
  const steps = $('.ct-steps');
  steps.innerHTML = M.map(m => `<i title="${m.tc}"></i>`).join('');
  const dots = [...steps.children];
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ask = () => {
    const m = M[at];
    dots.forEach((d, i) => { d.classList.toggle('on', i === at); d.classList.toggle('done', i < at); });
    $('.ct-q').classList.add('out');
    run(hour(m.tc), () => {
      $('.ct-text').innerHTML = `<span>${m.tc}</span>${m.q}`;
      const o = $('.ct-opts'); o.innerHTML = '';
      shuffle(m.a.slice()).forEach(a => {
        const b = document.createElement('button'); b.type = 'button'; b.className = 'ct-o'; b.textContent = a.t;
        b.addEventListener('click', () => pick(b, a)); o.appendChild(b);
      });
      $('.ct-q').classList.remove('out');
    });
  };
  const pick = (b, a) => {
    root.querySelectorAll('.ct-o').forEach(x => { x.disabled = true; });
    b.classList.add('on');
    picks.push({ tc: M[at].tc, q: M[at].q, a: a.t, r: a.r });
    setTimeout(() => { at++; at < M.length ? ask() : finish(); }, 380);
  };
  let top = 'op';
  const finish = () => {
    dots.forEach(d => { d.classList.remove('on'); d.classList.add('done'); });
    $('.ct-q').classList.add('out');
    run(27.25, () => {
      const n = Object.fromEntries(KEYS.map(k => [k, 0]));
      picks.forEach(p => { n[p.r]++; });
      const max = Math.max(...Object.values(n));
      // gelijkspel: de rol die je het laatst koos wint
      top = [...picks].reverse().find(p => n[p.r] === max).r;
      $('.ct-q').hidden = true; $('.ct-end').hidden = false;
      $('.ct-role').textContent = R[top].n;
      $('.ct-desc').textContent = R[top].d;
      const more = $('.ct-more'); more.href = R[top].h; more.textContent = R[top].l;
      $('.ct-bars').innerHTML = KEYS.slice().sort((a, b) => n[b] - n[a]).map(k =>
        `<div class="ct-bar${k === top ? ' top' : ''}"><span>${R[k].n}</span><i><b style="--w:${Math.round(n[k] / M.length * 100)}%"></b></i><em>${Math.round(n[k] / M.length * 100)}%</em></div>`).join('');
      requestAnimationFrame(() => root.classList.add('bars-in'));
      $('.ct-log ol').innerHTML = picks.map(p => `<li><b>${p.tc}</b><span>${p.q}</span><em>${p.a}</em></li>`).join('');
    });
  };
  const begin = () => {
    at = 0; picks = []; root.classList.remove('bars-in');
    $('.ct-intro').hidden = true; $('.ct-end').hidden = true; $('.ct-q').hidden = false;
    ask();
  };
  $('.ct-go').addEventListener('click', begin);
  $('.ct-again').addEventListener('click', () => { hNow = 8; begin(); });
  $('.ct-share').addEventListener('click', async () => {
    const txt = L(`Op een showdag bij MATRIX E.I.L. ben ik: ${R[top].n}. Wat ben jij?`, `On a show day at MATRIX E.I.L. I am: ${R[top].n}. What are you?`, `An einem Showtag bei MATRIX E.I.L. bin ich: ${R[top].n}. Und du?`);
    try { if (navigator.share) await navigator.share({ text: txt, url: location.href }); else { await navigator.clipboard.writeText(txt + ' ' + location.href); $('.ct-share').textContent = L('Gekopieerd', 'Copied', 'Kopiert'); } } catch (e) { /* geannuleerd */ }
  });

  clock.textContent = fmt(hNow);
  new ResizeObserver(fit).observe(cv);
  fit();
  new IntersectionObserver(es => es.forEach(e => { cancelAnimationFrame(raf); if (e.isIntersecting) raf = requestAnimationFrame(draw); })).observe(cv);
})();
