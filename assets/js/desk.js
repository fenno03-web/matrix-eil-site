// Lichttafel: een podium op canvas met spots, vloerlampen, blinders, strobe en haze, bestuurd vanaf een tafel in de pagina.
(() => {
  const cv = document.querySelector('.lt-stage');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const desk = document.querySelector('.lt-desk');
  const stEl = document.querySelector('.lt-st'), bpmEl = document.querySelector('.lt-bpm b');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const LANG = document.documentElement.lang || 'nl';
  const L = (nl, en, de) => (LANG === 'en' ? en : LANG === 'de' ? de : nl);
  const say = (html, ms) => { if (typeof window.toast === 'function') window.toast(html, ms); };

  const COL = { w: [255, 242, 225], m: [236, 10, 140], p: [60, 203, 224], a: [255, 165, 50], r: [255, 40, 30], u: [120, 50, 255] };
  const S = { master: .9, spots: 1, floor: .8, blind: 0, haze: .6, speed: .5, col: 'm', split: false, pos: 'fan', fx: 'sweep', bo: false, flash: { blinder: false, strobe: false }, bpm: 128, aim: null };

  const NAMES = { fan: L('Fan', 'Fan', 'Fächer'), recht: L('Recht', 'Straight', 'Gerade'), kruis: L('Kruis', 'Cross', 'Kreuz'), publiek: L('Publiek', 'Crowd', 'Publikum'),
    sweep: 'Sweep', bally: 'Ballyhoo', chase: 'Chase', wave: L('Golf', 'Wave', 'Welle'), off: L('Stil', 'Hold', 'Halt'),
    w: L('Wit', 'White', 'Weiß'), m: 'Magenta', p: 'Petrol', a: 'Amber', r: L('Rood', 'Red', 'Rot'), u: 'UV' };
  let beat0 = 0;
  let W = 0, H = 0, spots = [], floors = [], crowd = [];
  const fit = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = cv.clientWidth; H = cv.clientHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const n = W < 600 ? 6 : 8;
    spots = Array.from({ length: n }, (_, i) => ({ i, n, x: W * (.12 + .76 * i / (n - 1)), y: H * .12, a: spots[i]?.a ?? 0, d: spots[i]?.d ?? 1 }));
    const m = W < 600 ? 4 : 6;
    floors = Array.from({ length: m }, (_, i) => ({ i, n: m, x: W * (.2 + .6 * i / (m - 1)), y: H * .7, a: floors[i]?.a ?? 0, d: 1 }));
    crowd = [];
    for (let x = -10; x < W + 20; x += 14 + Math.random() * 16) crowd.push({ x, h: 26 + Math.random() * 30, r: 9 + Math.random() * 5, ph: Math.random() * 6 });
  };

  // ---------------------------------------------------------------- tafel
  desk.querySelectorAll('[data-f]').forEach(inp => {
    const out = inp.parentElement.querySelector('b');
    const set = () => { S[inp.dataset.f] = inp.value / 100; out.textContent = inp.value; status(); };
    inp.addEventListener('input', set); set();
  });
  const group = (attr, fn) => desk.querySelectorAll(`[data-${attr}]`).forEach(b => b.addEventListener('click', () => {
    desk.querySelectorAll(`[data-${attr}]`).forEach(x => x.classList.toggle('on', x === b));
    fn(b.dataset[attr]); status();
  }));
  group('col', v => { if (v === 'split') S.split = true; else { S.col = v; S.split = false; } });
  group('pos', v => { S.pos = v; S.aim = null; });
  group('fx', v => { S.fx = v; });
  const bo = desk.querySelector('[data-bo]');
  bo.addEventListener('click', () => { S.bo = !S.bo; bo.classList.toggle('on', S.bo); status(); });
  let drops = 0;
  desk.querySelectorAll('[data-flash]').forEach(b => {
    const k = b.dataset.flash;
    const on = e => { e.preventDefault(); S.flash[k] = true; b.classList.add('on');
      if (S.flash.blinder && S.flash.strobe && ++drops === 1) say(L('<b>Dat is de drop.</b> Zo voelt het achter de tafel.', '<b>That’s the drop.</b> This is how it feels behind the desk.', '<b>Das ist der Drop.</b> So fühlt es sich am Pult an.'), 3600); };
    const off = () => { S.flash[k] = false; b.classList.remove('on'); };
    b.addEventListener('pointerdown', on); ['pointerup', 'pointerleave', 'pointercancel'].forEach(ev => b.addEventListener(ev, off));
  });
  // tap tempo
  let taps = [];
  const tap = () => {
    const now = performance.now();
    taps = taps.filter(t => now - t < 2500); taps.push(now);
    if (taps.length >= 2) {
      const iv = (taps[taps.length - 1] - taps[0]) / (taps.length - 1);
      S.bpm = Math.max(60, Math.min(200, Math.round(60000 / iv)));
      bpmEl.textContent = S.bpm; beat0 = now / 1000;
    }
    const t = desk.querySelector('.lt-tap'); t.classList.remove('hit'); void t.offsetWidth; t.classList.add('hit');
  };
  desk.querySelector('[data-tap]').addEventListener('click', tap);
  document.addEventListener('keydown', e => { if ((e.key === 't' || e.key === 'T') && !e.target.closest('input, textarea')) tap(); });

  // spots richten door te klikken of te slepen op het podium
  let dragging = false;
  const aim = e => { const r = cv.getBoundingClientRect(); S.aim = [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener('pointerdown', e => { dragging = true; cv.setPointerCapture(e.pointerId); aim(e); desk.querySelectorAll('[data-pos]').forEach(x => x.classList.remove('on')); status(); });
  cv.addEventListener('pointermove', e => { if (dragging) aim(e); });
  cv.addEventListener('pointerup', () => { dragging = false; });

  function status() {
    if (!stEl) return;
    stEl.textContent = S.bo ? 'Blackout' : [S.aim ? L('Gericht', 'Aimed', 'Gezielt') : NAMES[S.pos], S.split ? 'Split' : NAMES[S.col], NAMES[S.fx]].join(' · ');
  }

  // ---------------------------------------------------------------- show
  const colOf = i => (S.split && i % 2 ? COL.w : COL[S.col]);
  const posAngle = (f, i) => {
    const u = f.n > 1 ? i / (f.n - 1) - .5 : 0;
    if (S.aim) return Math.max(-1.3, Math.min(1.3, Math.atan2(-(S.aim[0] - f.x), Math.max(10, S.aim[1] - f.y))));
    return { fan: u * 1.1, recht: 0, kruis: (u < 0 ? -1 : 1) * -.5, publiek: -u * .55 }[S.pos];
  };
  const fxOf = (f, i, beat) => {
    switch (S.fx) {
      case 'sweep': return [Math.sin(beat * Math.PI / 2 - i * .45) * .35, 1];
      case 'bally': return [Math.sin(beat * Math.PI * .8 + i * 2.1) * .45, 1];
      case 'chase': return [0, Math.floor(beat) % f.n === i || Math.floor(beat) % f.n === f.n - 1 - i ? 1 : .07];
      case 'wave': return [Math.sin(beat * Math.PI / 4 + i * .5) * .18, .15 + .85 * Math.max(0, Math.sin(beat * Math.PI / 2 - i * .6))];
      default: return [0, 1];
    }
  };

  const beam = (x, y, ang, len, spread, c, a) => {
    if (a < .01) return;
    const dx = -Math.sin(ang), dy = Math.cos(ang), ex = x + dx * len, ey = y + dy * len, nx = -dy, ny = dx, w1 = len * spread;
    const g = ctx.createLinearGradient(x, y, ex, ey);
    g.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},${.6 * a})`); g.addColorStop(.35, `rgba(${c[0]},${c[1]},${c[2]},${.18 * a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x + nx * 3, y + ny * 3); ctx.lineTo(ex + nx * w1, ey + ny * w1); ctx.lineTo(ex - nx * w1, ey - ny * w1); ctx.lineTo(x - nx * 3, y - ny * 3); ctx.closePath(); ctx.fill();
    const g2 = ctx.createLinearGradient(x, y, ex, ey);
    g2.addColorStop(0, `rgba(255,255,255,${.4 * a})`); g2.addColorStop(.3, `rgba(${c[0]},${c[1]},${c[2]},${.08 * a})`); g2.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g2; ctx.beginPath(); ctx.moveTo(x + nx, y + ny); ctx.lineTo(ex + nx * w1 * .25, ey + ny * w1 * .25); ctx.lineTo(ex - nx * w1 * .25, ey - ny * w1 * .25); ctx.lineTo(x - nx, y - ny); ctx.closePath(); ctx.fill();
  };
  const glow = (x, y, r, c, a) => {
    if (a < .01) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, `rgba(255,255,255,${a})`); g.addColorStop(.15, `rgba(${c[0]},${c[1]},${c[2]},${.7 * a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
  };

  const draw = now => {
    const t = now / 1000;
    const mult = .25 + S.speed * 1.75;
    const beat = (t - beat0) * S.bpm / 60 * mult;
    const M = S.bo ? 0 : S.master;
    const hz = .15 + .85 * S.haze;
    ctx.globalCompositeOperation = 'source-over';
    // achtergrond: zaal en podium
    const bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#060606'); bg.addColorStop(.7, '#0b0a0a'); bg.addColorStop(1, '#030303');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
    // LED-wand achter de booth, kleurt mee
    const c0 = colOf(0), lw = W * .34, lh = H * .26, lx = W / 2 - lw / 2, ly = H * .34;
    const cols = 24, rows = 9, cw = lw / cols, ch = lh / rows;
    for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) {
      const v = M * (.12 + .5 * Math.max(0, Math.sin(beat * Math.PI / 2 - k * .35 + r * .2)));
      const c = S.split && (k + r) % 2 ? COL.w : c0;
      ctx.fillStyle = `rgba(${c[0]},${c[1]},${c[2]},${v * .55})`; ctx.fillRect(lx + k * cw + .5, ly + r * ch + .5, cw - 1, ch - 1);
    }
    // vloer
    ctx.fillStyle = '#0d0c0c'; ctx.fillRect(0, H * .7, W, H * .3);
    ctx.strokeStyle = 'rgba(255,255,255,.04)';
    for (let k = -8; k <= 8; k++) { ctx.beginPath(); ctx.moveTo(W / 2 + k * W * .04, H * .7); ctx.lineTo(W / 2 + k * W * .16, H); ctx.stroke(); }
    // booth
    ctx.fillStyle = '#111'; ctx.fillRect(W / 2 - W * .09, H * .6, W * .18, H * .1);
    ctx.fillStyle = '#080808'; ctx.fillRect(W / 2 - 10, H * .5, 20, H * .1); ctx.beginPath(); ctx.arc(W / 2, H * .48, 11, 0, 7); ctx.fill();

    // licht
    ctx.globalCompositeOperation = 'lighter';
    const k = still ? 1 : .09;
    spots.forEach((f, i) => {
      const [off, dim] = fxOf(f, i, beat);
      const ta = posAngle(f, i) + off;
      f.a += (ta - f.a) * (S.aim && dragging ? .25 : k);
      f.d += (dim - f.d) * (still ? 1 : .3);
      const a = M * S.spots * f.d;
      beam(f.x, f.y + 14, f.a, H * 1.1, .07, colOf(i), a * hz);
      glow(f.x - Math.sin(f.a) * 10, f.y + 10 + Math.cos(f.a) * 6, 16, colOf(i), a);
      // vlek op de vloer
      const fx = f.x - Math.tan(f.a) * (H * .78 - f.y), c = colOf(i);
      if (Math.abs(f.a) < 1.1 && fx > -50 && fx < W + 50) {
        const g = ctx.createRadialGradient(fx, H * .8, 0, fx, H * .8, 40);
        g.addColorStop(0, `rgba(${c[0]},${c[1]},${c[2]},${.35 * a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
        ctx.fillStyle = g; ctx.fillRect(fx - 60, H * .8 - 30, 120, 60);
      }
    });
    floors.forEach((f, i) => {
      const u = f.n > 1 ? i / (f.n - 1) - .5 : 0;
      const [off, dim] = fxOf(f, i, beat + .5);
      const ta = Math.PI + u * .9 - off * .6;
      f.a += (ta - f.a) * k; f.d += (dim - f.d) * (still ? 1 : .3);
      const c = S.split ? (i % 2 ? COL[S.col] : COL.w) : COL[S.col];
      const a = M * S.floor * f.d;
      beam(f.x, f.y, f.a, H * .9, .05, c, a * hz * .9);
      glow(f.x, f.y, 12, c, a);
    });
    // blinders: fader plus flashknop, flash werkt ook in blackout
    const bl = Math.max(S.blind * M, S.flash.blinder ? 1 : 0);
    [.3, .43, .57, .7].forEach(px => { glow(W * px, H * .1, 70 + 90 * bl, COL.a, bl * .9); glow(W * px, H * .1, 8, COL.w, Math.min(1, bl * 2)); });
    if (bl > .05) { ctx.fillStyle = `rgba(255,190,120,${bl * .16})`; ctx.fillRect(0, 0, W, H); }
    // strobe
    if (S.flash.strobe && Math.floor(t * 14) % 2 === 0) { ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fillRect(0, 0, W, H); }

    // haze
    ctx.globalCompositeOperation = 'source-over';
    for (let j = 0; j < 4; j++) {
      const hx = ((t * 12 * (j % 2 ? 1 : -1) + j * W * .3) % (W * 1.4) + W * 1.4) % (W * 1.4) - W * .2;
      const g = ctx.createRadialGradient(hx, H * (.35 + j * .1), 0, hx, H * (.35 + j * .1), W * .35);
      g.addColorStop(0, `rgba(160,150,150,${.04 * S.haze})`); g.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
    // truss
    ctx.fillStyle = '#0a0a0a'; ctx.fillRect(0, H * .12 - 10, W, 12);
    ctx.strokeStyle = 'rgba(170,160,150,.25)'; ctx.beginPath();
    for (let x = 0; x < W; x += 12) { ctx.moveTo(x, H * .12 - 10); ctx.lineTo(x + 6, H * .12 + 2); ctx.lineTo(x + 12, H * .12 - 10); } ctx.stroke();
    spots.forEach(f => { ctx.save(); ctx.translate(f.x, f.y + 8); ctx.rotate(f.a); ctx.fillStyle = '#161616'; ctx.fillRect(-9, -6, 18, 16); ctx.restore(); });
    // publiek op de voorgrond, springt op de beat
    const jump = S.bo ? 0 : Math.max(0, Math.sin(beat * Math.PI)) * 5 * Math.min(1, M + bl);
    ctx.fillStyle = '#020202';
    crowd.forEach((p, i) => {
      const y = H - p.h - (i % 3 === 0 ? jump : jump * .4);
      ctx.beginPath(); ctx.arc(p.x, y, p.r, 0, 7); ctx.fill();
      ctx.fillRect(p.x - p.r * 1.6, y + p.r * .8, p.r * 3.2, H);
      if (i % 5 === 2 && S.fx !== 'off' && !S.bo) { ctx.fillRect(p.x + p.r * .6, y - p.r * 2.4 - jump, 4, p.r * 2.2); }
    });
    if (!still) requestAnimationFrame(draw);
  };

  fit(); status();
  window.addEventListener('resize', fit);
  if (still) { draw(0); desk.addEventListener('input', () => draw(performance.now())); desk.addEventListener('click', () => draw(performance.now())); }
  else requestAnimationFrame(draw);
})();
