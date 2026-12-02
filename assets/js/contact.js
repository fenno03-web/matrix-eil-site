// Contactformulier: post als JSON naar de Supabase-functie site-contact.
// Antwoord {ok:true} -> bedankt; {ok:false, code} -> melding. Valt bij een fout terug op mail.
(() => {
  const ENDPOINT = 'https://nxlozepwjjfxxxmcadnq.supabase.co/functions/v1/site-contact';
  const KEY = 'sb_publishable_ZWzmO6NzE8zTTEnlgp1-lQ_LhdUFKpY'; // publieke sleutel, hoort in de site
  document.querySelectorAll('form.cf').forEach((form) => {
    const lang = ['en', 'de'].includes(form.dataset.lang) ? form.dataset.lang : 'nl';
    const L = (nl, en, de) => ({ en, de }[lang] || nl);
    const MSG = {
      invalid: L('Vul je naam, een geldig e-mailadres en een bericht in.', 'Please enter your name, a valid email address and a message.', 'Bitte Name, eine gültige E-Mail-Adresse und eine Nachricht eingeben.'),
      rate: L('Te veel berichten, probeer het later of stuur een WhatsApp.', 'Too many messages, try again later or send a WhatsApp.', 'Zu viele Nachrichten, versuch es später oder schick eine WhatsApp.'),
      server: L('Er ging iets mis. Stuur je bericht via mail: info@matrixeventsupport.nl', 'Something went wrong. Please email info@matrixeventsupport.nl', 'Etwas ist schiefgelaufen. Bitte schreib an info@matrixeventsupport.nl'),
    };
    const btn = form.querySelector('button[type="submit"]');
    const msg = form.querySelector('.cf-msg');
    const thanks = form.parentElement.querySelector('.cf-thanks');
    const btnText = btn.textContent;
    const val = (n) => (form.elements[n] && form.elements[n].value || '').trim();
    let busy = false;
    const fail = (code) => {
      msg.className = 'cf-msg er';
      msg.textContent = MSG[code] || MSG.server;
      if (code === 'invalid') {
        const el = val('name').length < 2 ? form.elements.name : !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val('email')) ? form.elements.email : form.elements.message;
        el.focus();
      }
    };
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (busy) return;
      if (val('name').length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val('email')) || val('message').length < 5) return fail('invalid');
      busy = true;
      btn.disabled = true;
      btn.textContent = L('Versturen…', 'Sending…', 'Senden…');
      msg.className = 'cf-msg';
      msg.textContent = '';
      const body = {
        name: val('name'), email: val('email'), phone: val('phone'), organisation: val('organisation'),
        event_type: val('event_type'), event_date: val('event_date'), message: val('message').slice(0, 4000),
        page: location.pathname, lang, website: form.elements.website.value,
      };
      try {
        const res = await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: KEY }, body: JSON.stringify(body) });
        const json = await res.json().catch(() => ({}));
        if (json.ok === true) {
          form.hidden = true;
          thanks.hidden = false;
          thanks.focus({ preventScroll: true });
          return;
        }
        fail(json.code || 'server');
      } catch (err) {
        fail('server');
      }
      busy = false;
      btn.disabled = false;
      btn.textContent = btnText;
    });
  });
})();
