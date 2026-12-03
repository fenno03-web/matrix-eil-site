// Showkaart op de home: stippen per plek, filter op jaar, GO loopt de jaren door
(() => {
  const root = document.querySelector('.show-map');
  if (!root) return;
  const LANG = document.documentElement.lang || 'nl';
  const L = (nl, en, de) => (LANG === 'en' ? en : LANG === 'de' ? de : nl);
  const pins = [...root.querySelectorAll('.mp-pin')];
  const info = root.querySelector('.mp-info');
  const btns = [...root.querySelectorAll('.mp-years [data-y]')];
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let year = '', sel = null, timer = 0;

  const shows = p => JSON.parse(p.dataset.shows).filter(s => !year || s.y.includes(year));
  const render = () => {
    pins.forEach(p => { const n = shows(p).length; p.classList.toggle('off', n === 0); p.classList.toggle('sel', p === sel); });
    if (sel && shows(sel).length) {
      info.innerHTML = `<h3>${esc(sel.dataset.place)}</h3><ul>` + shows(sel).map(s => `<li><b>${esc(s.yl)}</b><span>${esc(s.s)}</span><small>${esc(s.r)}</small></li>`).join('') + '</ul>';
    } else if (year) {
      const n = pins.reduce((a, p) => a + shows(p).length, 0), m = pins.filter(p => shows(p).length).length;
      info.innerHTML = `<p class="mp-hint"><b>${year}</b> · ${n} shows ${L('op', 'in', 'an')} ${m} ${L('plekken', 'places', 'Orten')}</p>`;
    }
  };
  const pick = p => { sel = sel === p ? null : p; render(); };
  pins.forEach(p => {
    p.addEventListener('click', () => { stop(); pick(p); });
    p.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); stop(); pick(p); } });
  });
  const setYear = y => { year = y; btns.forEach(b => b.classList.toggle('on', b.dataset.y === y)); if (sel && !shows(sel).length) sel = null; render(); };
  btns.forEach(b => b.addEventListener('click', () => { stop(); setYear(b.dataset.y); }));
  // inzoomen op Zuid-Limburg: viewBox vloeiend verschuiven, stippen even groot houden
  const svg = root.querySelector('svg'), zb = root.querySelector('.mp-zoom');
  const vb = k => svg.dataset[k].split(' ').map(Number);
  const full = vb('full');
  let cur = full.slice(), anim = 0;
  const apply = v => {
    svg.setAttribute('viewBox', v.map(n => n.toFixed(1)).join(' '));
    const sc = v[2] / full[2];
    pins.forEach(p => p.setAttribute('transform', `translate(${p.dataset.x},${p.dataset.y}) scale(${sc.toFixed(3)})`));
  };
  const zoomTo = (to, zoomed) => {
    cancelAnimationFrame(anim);
    const from = cur.slice(), t0 = performance.now();
    root.classList.toggle('zoomed', zoomed);
    zb.textContent = zoomed ? L('Heel de kaart', 'Whole map', 'Ganze Karte') : L('Zoom op Zuid-Limburg', 'Zoom into South Limburg', 'Auf Süd-Limburg zoomen');
    const step = now => {
      const k = Math.min(1, (now - t0) / 900), e = k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
      cur = from.map((f, i) => f + (to[i] - f) * e); apply(cur);
      if (k < 1) anim = requestAnimationFrame(step);
    };
    anim = requestAnimationFrame(step);
  };
  zb.addEventListener('click', () => zoomTo(root.classList.contains('zoomed') ? full : vb('zoom'), !root.classList.contains('zoomed')));
  pins.forEach(p => p.addEventListener('click', () => { if (p.classList.contains('cl') && !root.classList.contains('zoomed')) zoomTo(vb('zoom'), true); }));
  const go = root.querySelector('.mp-go');
  const years = btns.map(b => b.dataset.y).filter(Boolean);
  function stop() { clearInterval(timer); timer = 0; go.classList.remove('on'); }
  go.addEventListener('click', () => {
    if (timer) { stop(); return; }
    let i = 0; sel = null; go.classList.add('on'); setYear(years[0]);
    timer = setInterval(() => { i++; if (i >= years.length) { stop(); setYear(''); return; } setYear(years[i]); }, 1600);
  });
})();
