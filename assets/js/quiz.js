// Raad de show: een volgspot onthult langzaam een foto; hoe eerder je goed raadt, hoe meer punten.
(() => {
  const root = document.querySelector('.qz');
  if (!root) return;
  const DATA = JSON.parse(root.dataset.quiz);
  const LANG = document.documentElement.lang || 'nl';
  const L = (nl, en, de) => (LANG === 'en' ? en : LANG === 'de' ? de : nl);
  const $ = s => root.querySelector(s);
  const img = $('.qz-img'), spot = $('.qz-spot'), opts = $('.qz-opts'), res = $('.qz-result');
  const start = $('.qz-start'), end = $('.qz-end');
  const ROUNDS = Math.min(10, DATA.length * 3), REVEAL = 9000;
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let round = 0, score = 0, t0 = 0, raf = 0, live = false, deck = [];

  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const pts = () => Math.max(20, Math.round(100 - 80 * Math.min(1, (performance.now() - t0) / REVEAL)));

  // volgspot: een cirkel die groeit en ronddwaalt
  const tick = now => {
    const k = Math.min(1, (now - t0) / REVEAL);
    const r = still ? 30 + 70 * k : 8 + 92 * k * k;
    const x = 50 + Math.sin(now / 900) * 22 * (1 - k), y = 50 + Math.cos(now / 1300) * 16 * (1 - k);
    spot.style.setProperty('--r', (r * spot.offsetWidth / 100).toFixed(1) + 'px'); spot.style.setProperty('--x', x + '%'); spot.style.setProperty('--y', y + '%');
    $('.qz-pts b').textContent = pts();
    if (live && k < 1) raf = requestAnimationFrame(tick);
    else if (live) $('.qz-pts b').textContent = 20;
  };

  const next = () => {
    if (round >= ROUNDS) return finish();
    const q = deck[round];
    round++;
    $('.qz-round b').textContent = round; res.textContent = ''; res.className = 'qz-result';
    root.classList.remove('done');
    img.onload = () => {
      t0 = performance.now(); live = true; cancelAnimationFrame(raf); raf = requestAnimationFrame(tick);
    };
    img.src = q.ph;
    const names = shuffle([q.t, ...shuffle(DATA.filter(d => d.t !== q.t)).slice(0, 3).map(d => d.t)]);
    opts.innerHTML = names.map(n => `<button type="button" class="qz-o">${n}</button>`).join('');
    opts.querySelectorAll('.qz-o').forEach(b => b.addEventListener('click', () => answer(b, q)));
  };

  const answer = (b, q) => {
    if (!live) return;
    live = false; cancelAnimationFrame(raf);
    const ok = b.textContent === q.t, p = ok ? pts() : 0;
    score += p; $('.qz-score b').textContent = score;
    root.classList.add('done');
    opts.querySelectorAll('.qz-o').forEach(x => { x.disabled = true; if (x.textContent === q.t) x.classList.add('right'); });
    if (!ok) b.classList.add('wrong');
    res.className = 'qz-result ' + (ok ? 'ok' : 'no');
    res.innerHTML = (ok ? `<b>+${p}</b> ${L('Goed!', 'Correct!', 'Richtig!')}` : `<b>${L('Mis.', 'Wrong.', 'Falsch.')}</b> ${L('Het was', 'It was', 'Es war')} ${q.t}.`) +
      ` <span>${q.role}</span> <a href="${q.href}">${L('Bekijk project', 'View project', 'Projekt ansehen')} →</a>`;
    setTimeout(next, ok ? 2200 : 3200);
  };

  const RANKS = [[0, L('Stagehand', 'Stagehand', 'Stagehand'), L('Iedereen begint met kabels rollen.', 'Everyone starts by coiling cables.', 'Jeder fängt mit Kabelrollen an.')],
    [300, L('Volgspotter', 'Followspot operator', 'Verfolgerfahrer:in'), L('Je hebt het oog. Nu nog de snelheid.', 'You have the eye. Now the speed.', 'Du hast das Auge. Jetzt noch das Tempo.')],
    [550, 'Operator', L('Jij herkent een show aan zijn licht.', 'You recognise a show by its light.', 'Du erkennst eine Show an ihrem Licht.')],
    [800, L('Lichtontwerper', 'Lighting designer', 'Lichtdesigner:in'), L('Kom je bij ons werken?', 'Want to work with us?', 'Willst du bei uns arbeiten?')]];
  const finish = () => {
    live = false; spot.style.setProperty('--r', spot.offsetWidth * 1.5 + 'px');
    const max = ROUNDS * 100, rank = RANKS.filter(r => score >= r[0]).pop();
    $('.qz-rank').textContent = rank[1];
    $('.qz-final').innerHTML = `${score} <small>/ ${max}</small>`;
    $('.qz-line').innerHTML = rank[0] >= 800 ? `${rank[2]} <a href="operators.html">${L('Lees hoe', 'Read how', 'So geht’s')} →</a>` : rank[2];
    end.hidden = false; opts.innerHTML = ''; res.textContent = ''; res.className = 'qz-result';
  };
  const begin = () => {
    // per ronde een andere show waar het kan, met een willekeurige foto
    const shows = shuffle(DATA.slice());
    deck = Array.from({ length: ROUNDS }, (_, i) => { const d = shows[i % shows.length]; return { ...d, ph: d.ph[Math.floor(Math.random() * d.ph.length)] }; });
    round = 0; score = 0; $('.qz-score b').textContent = 0;
    start.hidden = true; end.hidden = true; next();
  };
  $('.qz-go').addEventListener('click', begin);
  $('.qz-again').addEventListener('click', begin);
  $('.qz-share').addEventListener('click', async () => {
    const txt = L(`Ik scoorde ${score} punten bij Raad de show van MATRIX E.I.L. Kun jij beter?`, `I scored ${score} points on MATRIX E.I.L.'s Guess the show. Can you beat it?`, `Ich habe ${score} Punkte bei Errate die Show von MATRIX E.I.L. Schaffst du mehr?`);
    try { if (navigator.share) await navigator.share({ text: txt, url: location.href }); else { await navigator.clipboard.writeText(txt + ' ' + location.href); $('.qz-share').textContent = L('Gekopieerd', 'Copied', 'Kopiert'); } } catch (e) { /* geannuleerd */ }
  });
})();
