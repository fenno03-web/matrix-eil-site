// AXIS-productpagina: schermen doorklikken en het demo-formulier.
{
  // Schermen: links de lijst, rechts het beeld. Pijltjes omhoog/omlaag lopen door de lijst.
  const tabs = [...document.querySelectorAll('.ax-tabs [role="tab"]')];
  const view = document.getElementById('ax-tour-view');
  if (tabs.length && view) {
    const pic = view.querySelector('img');
    const link = view.querySelector('a');
    const name = view.querySelector('.ax-tour-name');
    const line = view.querySelector('.ax-tour-line');
    const show = (tab, focus) => {
      tabs.forEach(t => {
        const on = t === tab;
        t.setAttribute('aria-selected', on);
        t.tabIndex = on ? 0 : -1;
      });
      view.setAttribute('aria-labelledby', tab.id);
      const src = tab.dataset.href;
      const label = tab.querySelector('span').textContent;
      const next = new Image();
      next.onload = () => { pic.src = src; pic.alt = label; view.classList.remove('loading'); };
      view.classList.add('loading');
      next.src = src;
      link.href = src;
      name.textContent = label;
      line.textContent = tab.dataset.line;
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => show(tab));
      tab.addEventListener('keydown', e => {
        const step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (step) { e.preventDefault(); show(tabs[(i + step + tabs.length) % tabs.length], true); }
        if (e.key === 'Home') { e.preventDefault(); show(tabs[0], true); }
        if (e.key === 'End') { e.preventDefault(); show(tabs[tabs.length - 1], true); }
      });
    });
  }

  // Demo-aanvraag: naar AXIS zelf (functie demo-request), zoals de Metron-bèta. De aanvraag staat dan in de License
  // Manager; goedkeuren mailt de aanvrager een code. Lukt dat niet, dan via FormSubmit naar info@, en anders een
  // ingevulde mail als terugval.
  const DEMO_URL = 'https://zklomcsovodveasqsysj.supabase.co/functions/v1/demo-request';
  const form = document.querySelector('.ax-form');
  if (form) {
    const msg = form.querySelector('.bf-msg');
    const btn = form.querySelector('button[type="submit"]');
    const d = form.dataset;
    const mailto = data => {
      const lines = [...data.entries()].filter(([k]) => !k.startsWith('_')).map(([k, v]) => `${k}: ${v}`);
      const to = form.action.split('/').pop();
      return `mailto:${to}?subject=${encodeURIComponent(d.subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
    };
    const toAxis = async data => {
      const v = k => String(data.get(k) || '').trim();
      const res = await fetch(DEMO_URL, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          lang: document.documentElement.lang || 'nl', source: location.href.slice(0, 200),
          payload: { name: v('Naam'), company: v('Bedrijf'), email: v('email'), phone: v('Telefoon'), current_tool: v('Werkt nu met'),
            team_size: v('Grootte'), wants: v('Wil zien'), consent: data.get('Akkoord') ? 'ja' : '', website: v('_honey') },
        }),
      });
      const json = await res.json().catch(() => ({}));
      // a wrong field is the visitor's to fix: no second route for that
      if (res.status === 422) { const e = new Error('invalid'); e.field = json.field; throw e; }
      if (!res.ok || json.status !== 'ok') throw new Error(json.status || res.status);
    };
    const toFormSubmit = async data => {
      const res = await fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
        method: 'POST', headers: { Accept: 'application/json' }, body: data,
      });
      const json = await res.json().catch(() => ({}));
      if (!res.ok || String(json.success) === 'false') throw new Error(json.message || res.status);
    };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const data = new FormData(form);
      if (data.get('_honey')) return;
      btn.disabled = true;
      form.classList.add('sending');
      msg.className = 'bf-msg';
      msg.textContent = d.sending;
      try {
        try {
          await toAxis(data);
        } catch (err) {
          if (err.message === 'invalid') throw err;
          await toFormSubmit(data);
        }
        form.classList.add('sent');
        msg.classList.add('ok');
        msg.innerHTML = d.done;
        form.reset();
      } catch (err) {
        msg.classList.add('er');
        msg.textContent = d.fail + ' ';
        const a = document.createElement('a');
        a.href = mailto(data);
        a.textContent = d.failLink;
        msg.append(a, d.failTail);
      } finally {
        form.classList.remove('sending');
        btn.disabled = false;
      }
    });
  }
}
