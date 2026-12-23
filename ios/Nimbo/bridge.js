/* Runs inside Nimbo on iPhone, before the page. Connects it to the phone. */
(() => {
  const post = (k, v) => webkit.messageHandlers.nimbo.postMessage({ k, ...v }).catch(() => null);

  try { Object.defineProperty(navigator, 'standalone', { value: true, configurable: true }); } catch (e) {}
  navigator.vibrate = p => { post('haptic', { n: Array.isArray(p) ? p.length : 1 }); return true; };

  /* Reminders: the phone sends them, so the page's own are switched off */
  let perm = 'default';
  window.Notification = class {
    static get permission() { return perm; }
    static async requestPermission() { perm = (await post('permission', { ask: true })) || 'denied'; setTimeout(plan, 300); return perm; }
  };
  post('permission', { ask: false }).then(p => { perm = p || 'default'; });

  const H = 36e5, at = (day, h, m = 0) => { const d = new Date(); d.setDate(d.getDate() + day); d.setHours(h, m, 0, 0); return +d; };
  const span = ms => { const m = Math.max(0, Math.floor(ms / 6e4)), h = Math.floor(m / 60), d = Math.floor(h / 24); return d ? `${d}d${h % 24 ? ' ' + h % 24 + 'h' : ''}` : h ? `${h}h${m % 60 ? ' ' + m % 60 + 'm' : ''}` : `${m}m`; };
  let last = '', theme = null;

  function plan() {
    if (!window.NB) return;
    const S = NB.S, r = S.rem || {}, now = Date.now(), L = [];
    const look = (S.look && S.look.theme) || 'auto';
    if (look !== theme) { theme = look; post('theme', { v: look }); }
    if (r.on && perm === 'granted') {
      const c = NB.calc(), add = (id, t, title, body) => t > now + 5e3 && L.push({ id, t, title: NB.LX(title), body: NB.LX(body) });
      if (r.win !== false && c.last) add('window', c.next, 'Your window is open', `You waited ${span(c.next - c.last.t)}. Wait longer and earn more.`);
      const d = new Date(), key = `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
      for (let i = 0; i < 3; i++) {
        if (r.mis !== false && !(i === 0 && (S.mis || {})[key])) add('mission' + i, at(i, 14), 'Today’s mission', 'One small thing a day adds up.');
        const wake = ((S.prof || {}).wake ?? 8) + .5, am = r.amH ?? wake, eve = r.eveH ?? 21.5, late = eve < 12 ? 1 : 0; // a check-in after midnight belongs to the night before
        if (r.am === true) add('morning' + i, at(i, Math.floor(am), (am % 1) * 60), 'Good morning', `Today’s limit: ${c.P.limit}. Hold the button each time you vape.`);
        if (r.eve !== false) add('evening' + i, at(i + late, Math.floor(eve), (eve % 1) * 60), 'Evening check-in', 'Log anything you missed today.');
      }
      if (r.risk !== false && c.todayN === 0 && c.streak > 0) add('streak', at(0, 22), 'Keep your streak', `Log today, or mark it vape-free, to keep ${c.streak} ${c.streak === 1 ? 'day' : 'days'}.`);
      if (r.rep !== false) { let n = (7 - d.getDay()) % 7; if (n === 0 && at(0, 19) < now) n = 7; add('week', at(n, 19), 'Your week is ready', 'See how it went.'); }
    }
    const s = JSON.stringify(L);
    if (s !== last) { last = s; post('reminders', { list: L }); }
  }
  addEventListener('load', () => setTimeout(plan, 2500));
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) post('permission', { ask: false }).then(p => { perm = p || perm; plan(); }); else plan();
  });
  setInterval(plan, 10e3);
})();
