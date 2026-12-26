// Quit buddies: pairs of people who cut down together. A pair shares only what the app lists before
// you say yes: name, "checked in today", how much less in %, a craving when you call, and the promise line.
// Alerts use the standard web push of the phone; the signing key is made once and stays in the database.
const DAY = 864e5, MAXB = 5, ABC = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', SITE = 'https://getnimbo.pages.dev';
const MSG = ['proud', 'hold', 'same', 'coffee', 'wave', 'thanks', 'night', 'over', 'again'], TREAT = ['dinner', 'cinema', 'trip', 'match', 'coffee'];
const te = new TextEncoder(), hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb = s => Uint8Array.from(atob(String(s).replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const rid = () => Math.random().toString(36).slice(2, 10) + Date.now().toString(36);
const cat = (...a) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
/* ---------- keeping people safe ---------- */
// words nobody should have to read. The list is packed so this file stays clean. Hits become dots, the rest of the message stays
const BAD = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob('eyJ3IjogWyJuaWdnZXIiLCAibmlnZ2EiLCAiZmFnZ290IiwgImZhZyIsICJ0cmFubnkiLCAicmV0YXJkIiwgImtpa2UiLCAiY2hpbmsiLCAic3BpYyIsICJwYWtpIiwgImN1bnQiLCAid2hvcmUiLCAic2x1dCIsICJmdWNrIiwgImZ1Y2tlciIsICJmdWNraW5nIiwgIm1vdGhlcmZ1Y2tlciIsICJiaXRjaCIsICJyYXBpc3QiLCAiY29ja3N1Y2tlciIsICJkaWNrIiwgInB1c3N5IiwgImt5cyIsICJzYWxvcGUiLCAicHV0ZSIsICJwdXRhaW4iLCAiZW5jdWxlIiwgImNvbm5hcmQiLCAiY29ubmFzc2UiLCAidGFwZXR0ZSIsICJwZCIsICJuZWdyZSIsICJib3Vnbm91bGUiLCAieW91cGluIiwgImJhdGFyZCIsICJudG0iLCAicHV0YSIsICJwdXRvIiwgIm1hcmljb24iLCAiem9ycmEiLCAic3VkYWNhIiwgImNhYnJvbiIsICJnaWxpcG9sbGFzIiwgInBlbmRlam8iLCAidmVyZ2EiLCAi2LTYsdmF2YjYt9ipIiwgIti02LHZhdmI2LciLCAi2YLYrdio2KkiLCAi2LLYp9mF2YQiLCAi2YXZhtmK2YjZgyIsICLYudin2YfYsdipIiwgItmG2YrZgyJdLCAicCI6IFsia2lsbCB5b3Vyc2VsZiIsICJnbyBkaWUiLCAiaGFuZyB5b3Vyc2VsZiIsICJzZW5kIG51ZGVzIiwgInJhcGUgeW91IiwgIm5pcXVlIHRhIG1lcmUiLCAiZmlscyBkZSBwdXRlIiwgInR1ZSB0b2kiLCAic3VpY2lkZSB0b2kiLCAidmEgbW91cmlyIiwgImhpam8gZGUgcHV0YSIsICJtYXRhdGUiLCAiY2hpbmdhIHR1IG1hZHJlIiwgItin2YLYqtmEINmG2YHYs9mDIiwgItmD2LMg2KfZhdmDIiwgItin2KjZhiDYp9mE2YPZhNioIl19'), c => c.charCodeAt(0))));
const plain = s => Array.from({ length: s.length }, (_, i) => { const c = s[i], n = c.normalize('NFD')[0].toLowerCase(); return ({ 0: 'o', 1: 'i', 3: 'e', 4: 'a', 5: 's', '@': 'a', $: 's', أ: 'ا', إ: 'ا', آ: 'ا', '-': ' ' })[n] || (n.length === 1 ? n : c); }).join('');
const BADRE = new RegExp('(?<![\\p{L}\\p{N}])(?:' + [...BAD.p, ...BAD.w].map(w => plain(w).replace(/ /g, '\\s+')).join('|') + ')(?:e?s)?(?![\\p{L}\\p{N}])', 'gu');
export const clean = t => { const p = plain(t); let o = '', i = 0; for (const m of p.matchAll(BADRE)) { o += t.slice(i, m.index) + '•••'; i = m.index + m[0].length; } return o + t.slice(i); };
const WHY = ['mean', 'sexual', 'selling', 'other'], OWNER = 'ab80633fcaa911667a50b41df316ef89c283d5fa3f748687ae9960fc1601b4dc';
// a block works both ways and stays after you stop being buddies. uid '*' = removed from quit buddies by the team
const blocked = async (DB, a, b) => !!await DB.prepare("SELECT 1 AS x FROM bud_block WHERE (uid = ?1 AND who = ?2) OR (uid = ?2 AND who = ?1) LIMIT 1").bind(a, b).first();
const nameOf = s => String(s || '').replace(/[<>\n\r]/g, '').trim().slice(0, 24).replace(/[\s\S]+/, clean) || 'Nimbo';
const sigOk = s => typeof s === 'string' && s.length > 20 && s.length < 12000 && /^[ML\d\s-]+$/.test(s);
const dayT = d => Date.parse(d.replace(/-(\d)(?=-|$)/g, '-0$1'));

/* ---------- phone alerts ---------- */
const TXT = {
  en: { sos: ['@ is having a craving', 'Breathe together for 3 minutes?'], join: ['@ is here', 'Breathe together now.'], new: ['@ is your buddy now', 'Your bridge starts today.'], both: ['You both checked in', 'You and @ added a plank to your bridge.'], signed: ['@ signed your promise', 'You have a witness now.'], proud: ['@', 'Proud of you'], hold: ['@', 'Hold on'], same: ['@', 'Same here'], coffee: ['@', 'Coffee?'], wave: ['@ waved at you', 'Say hi back.'], thanks: ['@', 'Thank you'], night: ['@', 'Good night'], over: ['@ had a hard day', 'They went over their limit and wanted you to know.'], again: ['@', 'Tomorrow we go again'], gift: ['@ sent you a gift', 'Open Nimbo to see it.'] },
  fr: { sos: ['@ a une envie de vapoter', 'Respirer ensemble pendant 3 minutes ?'], join: ['@ est là', 'Respirez ensemble maintenant.'], new: ['@ est maintenant ton binôme', 'Votre pont commence aujourd’hui.'], both: ['Vous avez noté tous les deux', 'Avec @, tu as ajouté une planche à votre pont.'], signed: ['@ a signé ta promesse', 'Tu as maintenant un témoin.'], proud: ['@', 'Bravo à toi'], hold: ['@', 'Tiens bon'], same: ['@', 'Moi aussi'], coffee: ['@', 'Un café ?'], wave: ['@ te fait signe', 'Réponds-lui.'], thanks: ['@', 'Merci'], night: ['@', 'Bonne nuit'], over: ['@ a eu une journée difficile', 'La limite est dépassée, et @ voulait te le dire.'], again: ['@', 'Demain on repart'], gift: ['@ t’a envoyé un cadeau', 'Ouvre Nimbo pour le voir.'] },
  es: { sos: ['@ tiene ganas de vapear', '¿Respirar juntos 3 minutos?'], join: ['@ está aquí', 'Ahora toca respirar juntos.'], new: ['@ ya es tu compañía', 'El puente empieza hoy.'], both: ['Hoy habéis apuntado los dos', 'Con @ has añadido una tabla al puente.'], signed: ['@ ha firmado tu promesa', 'Ya tienes testigo.'], proud: ['@', 'Muy bien hecho'], hold: ['@', 'Aguanta'], same: ['@', 'Yo igual'], coffee: ['@', '¿Un café?'], wave: ['@ te saluda', 'Devuélvele el saludo.'], thanks: ['@', 'Gracias'], night: ['@', 'Buenas noches'], over: ['@ ha tenido un día difícil', 'Se pasó del límite y quería que lo supieras.'], again: ['@', 'Mañana seguimos'], gift: ['@ te ha enviado un regalo', 'Abre Nimbo para verlo.'] },
  ar: { sos: ['@ يشعر برغبة في التدخين', 'هل تتنفسان معاً لمدة 3 دقائق؟'], join: ['@ معك الآن', 'تنفسا معاً.'], new: ['@ أصبح صديقك في نيمبو', 'يبدأ جسركما اليوم.'], both: ['سجلتما اليوم معاً', 'أضفت مع @ لوحاً جديداً إلى الجسر.'], signed: ['@ وقّع على وعدك', 'أصبح لديك شاهد.'], proud: ['@', 'أحسنت'], hold: ['@', 'اصبر قليلاً'], same: ['@', 'وأنا أيضاً'], coffee: ['@', 'قهوة؟'], wave: ['@ يلقي عليك التحية', 'رد عليه التحية.'], thanks: ['@', 'شكراً'], night: ['@', 'تصبح على خير'], over: ['@ مر بيوم صعب', 'تجاوز حده اليوم وأراد أن تعرف.'], again: ['@', 'غداً نبدأ من جديد'], gift: ['هدية من @', 'افتح نيمبو لتراها.'] },
};
const HOSTS = /^(fcm\.googleapis\.com|[\w.-]+\.push\.apple\.com|[\w.-]+\.push\.services\.mozilla\.com|[\w.-]+\.notify\.windows\.com)$/;
async function vapid(DB) {
  let r = await DB.prepare("SELECT v FROM conf WHERE k = 'vapid'").first();
  if (!r) {
    const kp = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
    const v = JSON.stringify({ pub: b64(await crypto.subtle.exportKey('raw', kp.publicKey)), jwk: await crypto.subtle.exportKey('jwk', kp.privateKey) });
    await DB.prepare("INSERT OR IGNORE INTO conf (k, v) VALUES ('vapid', ?1)").bind(v).run();
    r = await DB.prepare("SELECT v FROM conf WHERE k = 'vapid'").first();
  }
  return JSON.parse(r.v);
}
const hkdf = async (salt, ikm, info, n) => new Uint8Array(await crypto.subtle.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt, info }, await crypto.subtle.importKey('raw', ikm, 'HKDF', false, ['deriveBits']), n * 8));
// message encryption for web push (RFC 8291, aes128gcm)
export async function seal(sub, text) {
  const ua = unb(sub.p), auth = unb(sub.a), kp = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
  const as = new Uint8Array(await crypto.subtle.exportKey('raw', kp.publicKey)), pub = await crypto.subtle.importKey('raw', ua, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const sh = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: pub }, kp.privateKey, 256));
  const ikm = await hkdf(auth, sh, cat(te.encode('WebPush: info\0'), ua, as), 32), salt = crypto.getRandomValues(new Uint8Array(16));
  const cek = await hkdf(salt, ikm, te.encode('Content-Encoding: aes128gcm\0'), 16), nonce = await hkdf(salt, ikm, te.encode('Content-Encoding: nonce\0'), 12);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: nonce }, await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']), cat(te.encode(text), new Uint8Array([2]))));
  return cat(salt, new Uint8Array([0, 0, 16, 0, 65]), as, ct);
}
// Apple's own way to reach the iPhone app. env.APNS = {"kid","team","p8"}, kept as a secret at Cloudflare
const APP = 'com.salahbougrine.nimbo';
const apple = env => { try { const k = JSON.parse(env.APNS || ''); return k.kid && k.team && k.p8 ? k : null; } catch { return null; } };
let ENV = {}, AJ = null; // Apple wants the same signature for 20 to 60 minutes
async function appleKey(env) {
  const k = apple(env); if (!k) return null;
  const now = Math.floor(Date.now() / 1000);
  if (AJ && now - AJ.t < 2400) return AJ.j;
  const key = await crypto.subtle.importKey('pkcs8', Uint8Array.from(atob(k.p8.replace(/-----[^-]+-----|\s/g, '')), c => c.charCodeAt(0)), { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const h = b64(te.encode(JSON.stringify({ alg: 'ES256', kid: k.kid }))) + '.' + b64(te.encode(JSON.stringify({ iss: k.team, iat: now })));
  AJ = { t: now, j: h + '.' + b64(await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key, te.encode(h))) };
  return AJ.j;
}
async function toApple(env, DB, s, kind, t, b, go, ttl) {
  if (!s.p.split(',').includes(kind === 'sos' || kind === 'join' ? 'sos' : 'chat')) return;
  const jwt = await appleKey(env); if (!jwt) return;
  const r = await fetch(s.url, { method: 'POST', headers: { authorization: 'bearer ' + jwt, 'apns-topic': APP, 'apns-push-type': 'alert', 'apns-priority': '10', 'apns-expiration': String(Math.floor(Date.now() / 1000) + ttl), 'apns-collapse-id': (go || kind).slice(0, 60) },
    body: JSON.stringify({ aps: { alert: { title: t, body: b }, sound: 'default', 'thread-id': 'friends' }, go: go || '' }) });
  if (r.status === 410 || (r.status === 400 && /BadDeviceToken|DeviceTokenNotForTopic/.test(await r.text()))) await DB.prepare('DELETE FROM push WHERE url = ?1').bind(s.url).run();
}
async function alert(DB, uid, kind, name, go, ttl = 43200, text = '') {
  const subs = (await DB.prepare('SELECT url, p, a, lang FROM push WHERE uid = ?1 ORDER BY t DESC LIMIT 5').bind(uid).all()).results || [];
  if (!subs.length) return;
  const V = await vapid(DB), key = await crypto.subtle.importKey('jwk', V.jwk, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  await Promise.all(subs.map(async s => {
    try {
      const [t, b] = text ? ['@', text] : (TXT[s.lang] || TXT.en)[kind], u = new URL(s.url);
      if (s.a === 'apn') return await toApple(ENV, DB, s, kind, t.replace('@', () => name), text ? b.slice(0, 180) : b.replace('@', () => name), go, ttl);
      const h = b64(te.encode('{"typ":"JWT","alg":"ES256"}')) + '.' + b64(te.encode(JSON.stringify({ aud: u.origin, exp: Math.floor(Date.now() / 1000) + 43200, sub: SITE })));
      const jwt = h + '.' + b64(await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key, te.encode(h)));
      const r = await fetch(s.url, { method: 'POST', headers: { authorization: `vapid t=${jwt}, k=${V.pub}`, 'content-encoding': 'aes128gcm', 'content-type': 'application/octet-stream', ttl: String(ttl), urgency: 'high' }, body: await seal(s, JSON.stringify({ t: t.replace('@', () => name), b: text ? b.slice(0, 180) : b.replace('@', () => name), go: go || '', tag: text ? go : kind })) });
      if (r.status === 404 || r.status === 410) await DB.prepare('DELETE FROM push WHERE url = ?1').bind(s.url).run();
    } catch (e) { /* one phone that fails must not stop the others */ }
  }));
}

/* ---------- what one person may see ---------- */
// shared only after a clear yes: longest wait and cravings beaten this week, best streak, level
const num = (v, max) => Math.max(0, Math.min(max, Math.round(+v) || 0));
const extra = x => (x && typeof x === 'object' ? JSON.stringify({ g: num(x.g, 20160), w: num(x.w, 999), b: num(x.b, 9999), l: num(x.l, 7) }) : null);
// what their cloud is wearing: only short plain words
const SLOTS = ['skin', 'hat', 'eyes', 'neck', 'hand', 'feet', 'wrist', 'charm', 'pet', 'place'];
const fitOf = f => { const o = {}; if (f && typeof f === 'object') for (const s of SLOTS) if (typeof f[s] === 'string' && /^[a-z]{2,12}$/.test(f[s])) o[s] = f[s]; return Object.keys(o).length ? JSON.stringify(o) : null; };
const pairsOf = async (DB, uid) => (await DB.prepare('SELECT * FROM buds WHERE a = ?1 OR b = ?1 ORDER BY t').bind(uid).all()).results || [];
async function view(DB, uid, day) {
  const P = await pairsOf(DB, uid), out = [];
  for (const p of P) {
    const A = p.a === uid, o = A ? p.b : p.a;
    const st = await DB.prepare('SELECT * FROM bud_state WHERE uid = ?1').bind(o).first() || {};
    const n = await DB.prepare('SELECT COUNT(*) AS n FROM bud_days WHERE pair = ?1 AND a = 1 AND b = 1').bind(p.id).first();
    const d = day ? await DB.prepare('SELECT a, b FROM bud_days WHERE pair = ?1 AND day = ?2').bind(p.id, day).first() : null;
    const w = (await DB.prepare('SELECT whose, d, w, h, t FROM bud_wit WHERE pair = ?1').bind(p.id).all()).results || [];
    const mineW = w.find(x => x.whose === uid);
    let x = null; try { x = JSON.parse(st.x || 'null'); } catch { /* not shared */ }
    const wk = ((await DB.prepare('SELECT day, a, b FROM bud_days WHERE pair = ?1 ORDER BY rowid DESC LIMIT 14').bind(p.id).all()).results || []).map(r => [r.day, A ? r.a : r.b, A ? r.b : r.a]);
    let fit = null; try { fit = JSON.parse(st.fit || 'null'); } catch { /* plain cloud */ }
    let g = []; try { g = JSON.parse(st.g || '[]'); } catch { /* none yet */ }
    out.push({ id: p.id, n: st.name || 'Nimbo', days: n.n, me: !!(d && (A ? d.a : d.b)), he: !!(d && (A ? d.b : d.a)), g, x, fit, wk, day: p.day || '', brk: !!st.brk, tr: p.treat || '', t: p.t, pr: st.prom || '', wm: mineW ? { d: mineW.d, w: mineW.w, h: mineW.h, t: mineW.t } : null, wh: w.some(x => x.whose === o) });
  }
  const ms = (await DB.prepare('SELECT id, frm, k, t, pair, x FROM bud_msg WHERE uid = ?1 AND seen = 0 ORDER BY t LIMIT 12').bind(uid).all()).results || [];
  for (const m of ms) { const s = await DB.prepare('SELECT name FROM bud_state WHERE uid = ?1').bind(m.frm).first(); m.n = s ? s.name : 'Nimbo'; delete m.frm; }
  let sos = null;
  for (const p of P) {
    const s = await DB.prepare('SELECT id, t FROM bud_sos WHERE uid = ?1 AND t > ?2 AND done = 0 AND who IS NULL ORDER BY t DESC LIMIT 1').bind(p.a === uid ? p.b : p.a, Date.now() - 180e3).first();
    if (s && (!sos || s.t > sos.t)) sos = { id: s.id, t: s.t, n: out.find(x => x.id === p.id).n };
  }
  const me = await DB.prepare('SELECT brk FROM bud_state WHERE uid = ?1').bind(uid).first();
  return { on: true, now: Date.now(), buds: out, msgs: ms, sos: me && me.brk ? null : sos, brk: !!(me && me.brk) };
}

export async function onRequest(ctx) {
  const { request, env } = ctx, DB = env.DB, key = request.headers.get('x-key') || '';
  ENV = env;
  if (!/^[\w-]{16,128}$/.test(key)) return json({ error: 'missing key' }, 401);
  let uid = hex(await crypto.subtle.digest('SHA-256', te.encode(key)));
  const al = await DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(uid).first();
  if (al) uid = al.target;
  // buddies need a signed-in account, so codes can't be guessed by throwaway visitors
  if (!await DB.prepare('SELECT 1 AS x FROM accounts WHERE uid = ?1').bind(uid).first()) return json({ on: false });
  if (await DB.prepare("SELECT 1 AS x FROM bud_block WHERE uid = '*' AND who = ?1").bind(uid).first()) return json({ on: false, out: true });
  const q = new URL(request.url).searchParams, later = p => (ctx.waitUntil ? ctx.waitUntil(p) : p);

  if (request.method === 'GET') {
    if (q.get('vapid')) return json({ pub: (await vapid(DB)).pub, apn: !!apple(env) });
    if (q.get('sos')) {
      const s = await DB.prepare('SELECT * FROM bud_sos WHERE id = ?1').bind(q.get('sos')).first();
      if (!s || (s.uid !== uid && s.who !== uid)) return json({ gone: true });
      const other = s.uid === uid ? s.who : s.uid, n = other ? await DB.prepare('SELECT name FROM bud_state WHERE uid = ?1').bind(other).first() : null;
      return json({ now: Date.now(), by: other ? (n ? n.name : 'Nimbo') : null, t0: s.t0, done: s.done });
    }
    if (q.get('chat')) {
      const p = await DB.prepare('SELECT id FROM buds WHERE id = ?1 AND (a = ?2 OR b = ?2)').bind(q.get('chat'), uid).first();
      if (!p) return json({ error: 'gone' }, 404);
      const m = (await DB.prepare("SELECT id, frm, k, x, t FROM bud_msg WHERE pair = ?1 AND k NOT IN ('new', 'signed', 'left') ORDER BY t DESC LIMIT 80").bind(p.id).all()).results || [];
      await DB.prepare('UPDATE bud_msg SET seen = 1 WHERE pair = ?1 AND uid = ?2 AND seen = 0').bind(p.id, uid).run();
      return json({ m: m.reverse().map(y => ({ id: y.id, me: y.frm === uid, k: y.k, x: y.x || '', t: y.t })) });
    }
    return json(await view(DB, uid, q.get('day')));
  }
  if (request.method !== 'POST') return json({ error: 'method' }, 405);
  let b; try { b = await request.json(); } catch { return json({ error: 'bad json' }, 400); }
  const now = Date.now(), act = b.act;
  const st = await DB.prepare('SELECT * FROM bud_state WHERE uid = ?1').bind(uid).first(), myName = nameOf(b.name || (st && st.name));
  const tell = (to, k, pair) => DB.prepare('INSERT INTO bud_msg (id, uid, frm, k, t, pair, seen) VALUES (?1,?2,?3,?4,?5,?6,0)').bind(rid(), to, uid, k, now, pair).run();
  const keepName = () => DB.prepare("INSERT INTO bud_state (uid, name, g, prom, brk, t) VALUES (?1,?2,'[]','',0,?3) ON CONFLICT(uid) DO UPDATE SET name = ?2").bind(uid, myName, now);

  if (act === 'sync') {
    const g = Array.isArray(b.g) ? b.g.slice(-10).map(x => Math.max(0, Math.min(200, Math.round(+x) || 0))) : [];
    await DB.prepare('INSERT INTO bud_state (uid, name, g, prom, brk, t, x, fit) VALUES (?1,?2,?3,?4,0,?5,?6,?7) ON CONFLICT(uid) DO UPDATE SET name = ?2, g = ?3, prom = ?4, t = ?5, x = ?6, fit = ?7').bind(uid, myName, JSON.stringify(g), String(b.prom || '').slice(0, 300), now, extra(b.x), fitOf(b.fit)).run();
    const days = Object.keys(b.days || {}).filter(d => /^\d{4}-\d{1,2}-\d{1,2}$/.test(d) && b.days[d] && Math.abs(dayT(d) - now) < 3 * DAY).slice(0, 3);
    if (days.length && !(st && st.brk)) for (const p of await pairsOf(DB, uid)) for (const d of days) {
      if (dayT(d) < dayT(p.day || '2026-01-01')) continue; // before you were buddies
      const A = p.a === uid, was = await DB.prepare('SELECT a, b FROM bud_days WHERE pair = ?1 AND day = ?2').bind(p.id, d).first();
      if (was && (A ? was.a : was.b)) continue;
      await DB.prepare(`INSERT INTO bud_days (pair, day, a, b) VALUES (?1,?2,?3,?4) ON CONFLICT(pair, day) DO UPDATE SET ${A ? 'a' : 'b'} = 1`).bind(p.id, d, A ? 1 : 0, A ? 0 : 1).run();
      if (was) later(alert(DB, A ? p.b : p.a, 'both', myName, 'buddy:' + p.id));
    }
    return json(await view(DB, uid, b.day));
  }
  if (act === 'push') {
    const s = b.sub || {}; let u, ok = false;
    try { u = new URL(s.endpoint); ok = u.protocol === 'https:' && HOSTS.test(u.hostname) && unb(s.keys.p256dh).length === 65 && unb(s.keys.auth).length === 16; } catch { ok = false; }
    if (!ok) return json({ error: 'bad' }, 400);
    await DB.prepare('INSERT INTO push (url, uid, p, a, lang, t) VALUES (?1,?2,?3,?4,?5,?6) ON CONFLICT(url) DO UPDATE SET uid = ?2, p = ?3, a = ?4, lang = ?5, t = ?6').bind(u.href, uid, s.keys.p256dh, s.keys.auth, TXT[b.lang] ? b.lang : 'en', now).run();
    return json({ ok: true });
  }
  if (act === 'apn') { // the iPhone app: where to send, and which alerts are wanted
    const tk = String(b.token || ''), want = (Array.isArray(b.want) ? b.want : []).filter(x => x === 'chat' || x === 'sos');
    if (!/^[0-9a-f]{64,200}$/.test(tk)) return json({ error: 'bad' }, 400);
    const url = `https://api.${b.real ? '' : 'sandbox.'}push.apple.com/3/device/${tk}`;
    if (!want.length) await DB.prepare('DELETE FROM push WHERE url = ?1').bind(url).run();
    else await DB.prepare("INSERT INTO push (url, uid, p, a, lang, t) VALUES (?1,?2,?3,'apn',?4,?5) ON CONFLICT(url) DO UPDATE SET uid = ?2, p = ?3, a = 'apn', lang = ?4, t = ?5").bind(url, uid, want.join(','), TXT[b.lang] ? b.lang : 'en', now).run();
    return json({ ok: true });
  }
  if (act === 'unpush') { await DB.prepare('DELETE FROM push WHERE uid = ?1 AND url = ?2').bind(uid, String(b.url || '')).run(); return json({ ok: true }); }
  if (act === 'code') {
    if ((await pairsOf(DB, uid)).length >= MAXB) return json({ error: 'full' }, 409);
    await keepName().run();
    const c = await DB.prepare('SELECT code FROM bud_code WHERE uid = ?1 AND used = 0 AND exp > ?2 ORDER BY exp DESC LIMIT 1').bind(uid, now + 2 * 36e5).first();
    if (c) return json({ code: c.code });
    let code = ''; while (code.length < 6) { const x = crypto.getRandomValues(new Uint8Array(1))[0]; if (x < 248) code += ABC[x % ABC.length]; }
    await DB.prepare('INSERT INTO bud_code (code, uid, exp, used) VALUES (?1,?2,?3,0)').bind(code, uid, now + DAY).run();
    return json({ code });
  }
  if (act === 'peek' || act === 'accept') {
    const tries = await DB.prepare('SELECT COUNT(*) AS n FROM bud_try WHERE uid = ?1 AND t > ?2').bind(uid, now - 36e5).first();
    if (tries.n >= 20) return json({ error: 'slow' }, 429);
    const c = await DB.prepare('SELECT * FROM bud_code WHERE code = ?1').bind(String(b.code || '').toUpperCase()).first();
    if (!c || c.used || c.exp < now) { await DB.prepare('INSERT INTO bud_try (uid, t) VALUES (?1, ?2)').bind(uid, now).run(); return json({ error: 'code' }, 404); }
    if (c.uid === uid) return json({ error: 'self' }, 409);
    if (await blocked(DB, uid, c.uid)) return json({ error: 'code' }, 404);
    const P = await pairsOf(DB, uid);
    if (P.some(p => p.a === c.uid || p.b === c.uid)) return json({ error: 'already' }, 409);
    const s = await DB.prepare('SELECT name FROM bud_state WHERE uid = ?1').bind(c.uid).first();
    if (act === 'peek') return json({ n: s ? s.name : 'Nimbo' });
    if (P.length >= MAXB || (await pairsOf(DB, c.uid)).length >= MAXB) return json({ error: 'full' }, 409);
    // a code works once: whoever uses it first gets it
    if (!await DB.prepare('UPDATE bud_code SET used = 1 WHERE code = ?1 AND used = 0 RETURNING code').bind(c.code).first()) return json({ error: 'code' }, 404);
    const id = rid();
    await DB.batch([DB.prepare("INSERT INTO buds (id, a, b, t, treat, day) VALUES (?1,?2,?3,?4,'dinner',?5)").bind(id, c.uid, uid, now, /^\d{4}-\d{1,2}-\d{1,2}$/.test(b.day || '') ? b.day : null), keepName()]);
    await tell(c.uid, 'new', id); later(alert(DB, c.uid, 'new', myName, 'buddy:' + id));
    return json({ id, ...(await view(DB, uid, b.day)) });
  }
  if (act === 'seen') { for (const i of (Array.isArray(b.ids) ? b.ids : []).slice(0, 20)) await DB.prepare('UPDATE bud_msg SET seen = 1 WHERE id = ?1 AND uid = ?2').bind(String(i), uid).run(); return json({ ok: true }); }
  if (act === 'brk') { await DB.prepare('UPDATE bud_state SET brk = ?2 WHERE uid = ?1').bind(uid, b.on ? 1 : 0).run(); return json({ ok: true }); }
  if (act === 'sos') {
    const P = await pairsOf(DB, uid), r = await DB.prepare('SELECT COUNT(*) AS n FROM bud_sos WHERE uid = ?1 AND t > ?2').bind(uid, now - 36e5).first();
    if (!P.length || r.n >= 12) return json({ error: 'slow' }, 429);
    const id = rid(); await DB.prepare('INSERT INTO bud_sos (id, uid, t, done) VALUES (?1,?2,?3,0)').bind(id, uid, now).run();
    for (const p of P) { const o = p.a === uid ? p.b : p.a, x = await DB.prepare('SELECT brk FROM bud_state WHERE uid = ?1').bind(o).first(); if (!(x && x.brk)) later(alert(DB, o, 'sos', myName, 'sos:' + id, 180)); }
    return json({ id, now });
  }
  if (act === 'join') {
    const s = await DB.prepare('SELECT * FROM bud_sos WHERE id = ?1').bind(String(b.id || '')).first();
    if (!s || !(await pairsOf(DB, uid)).some(p => p.a === s.uid || p.b === s.uid)) return json({ error: 'gone' }, 404);
    const n = await DB.prepare('SELECT name FROM bud_state WHERE uid = ?1').bind(s.uid).first(), nm = n ? n.name : 'Nimbo';
    if (s.done || s.t < now - 240e3) return json({ late: true, n: nm });
    const f = await DB.prepare('UPDATE bud_sos SET who = ?2, t0 = ?3 WHERE id = ?1 AND who IS NULL RETURNING id').bind(s.id, uid, now + 1500).first();
    if (!f && s.who !== uid) return json({ taken: true, n: nm });
    if (f) later(alert(DB, s.uid, 'join', myName, '', 120));
    return json({ now, t0: f ? now + 1500 : s.t0, n: nm });
  }
  if (act === 'end') { await DB.prepare('UPDATE bud_sos SET done = ?3 WHERE id = ?1 AND (uid = ?2 OR who = ?2) AND done = 0').bind(String(b.id || ''), uid, b.ok === true ? 1 : b.ok === false ? 2 : 3).run(); return json({ ok: true }); }

  const p = await DB.prepare('SELECT * FROM buds WHERE id = ?1 AND (a = ?2 OR b = ?2)').bind(String(b.id || ''), uid).first();
  if (!p) return json({ error: 'gone' }, 404);
  const o = p.a === uid ? p.b : p.a;
  if (act === 'msg') {
    if (!MSG.includes(b.k)) return json({ error: 'bad' }, 400);
    const r = await DB.prepare('SELECT COUNT(*) AS n FROM bud_msg WHERE frm = ?1 AND t > ?2 AND k <> \'txt\'').bind(uid, now - 36e5).first();
    if (r.n >= 30) return json({ error: 'slow' }, 429);
    await tell(o, b.k, p.id); later(alert(DB, o, b.k, myName, 'buddy:' + p.id)); return json({ ok: true });
  }
  if (act === 'text') {
    const x = String(b.x || '').replace(/[\u0000-\u0009\u000b-\u001f\u007f]/g, '').trim().slice(0, 500).replace(/[\s\S]+/, clean);
    if (!x) return json({ error: 'bad' }, 400);
    const r = await DB.prepare("SELECT COUNT(*) AS n FROM bud_msg WHERE frm = ?1 AND t > ?2 AND k = 'txt'").bind(uid, now - 36e5).first();
    if (r.n >= 120) return json({ error: 'slow' }, 429);
    await DB.prepare("INSERT INTO bud_msg (id, uid, frm, k, t, pair, seen, x) VALUES (?1,?2,?3,'txt',?4,?5,0,?6)").bind(rid(), o, uid, now, p.id, x).run();
    later(alert(DB, o, 'txt', myName, 'chat:' + p.id, 43200, x)); return json({ ok: true });
  }
  if (act === 'gift') { // something from the shop, paid for with points on the sender's side
    const x = String(b.k || ''), [s, i] = x.split(':');
    if (!SLOTS.includes(s) || !/^[a-z]{2,12}$/.test(i || '')) return json({ error: 'bad' }, 400);
    const r = await DB.prepare("SELECT COUNT(*) AS n FROM bud_msg WHERE frm = ?1 AND t > ?2 AND k = 'gift'").bind(uid, now - DAY).first();
    if (r.n >= 10) return json({ error: 'slow' }, 429);
    const gid = rid();
    await DB.prepare("INSERT INTO bud_msg (id, uid, frm, k, t, pair, seen, x) VALUES (?1,?2,?3,'gift',?4,?5,0,?6)").bind(gid, o, uid, now, p.id, s + ':' + i).run();
    later(alert(DB, o, 'gift', myName, 'buddy:' + p.id)); return json({ ok: true, gid });
  }
  if (act === 'treat') { if (!TREAT.includes(b.v)) return json({ error: 'bad' }, 400); await DB.prepare('UPDATE buds SET treat = ?2 WHERE id = ?1').bind(p.id, b.v).run(); return json({ ok: true }); }
  if (act === 'sign') {
    if (!sigOk(b.d)) return json({ error: 'bad' }, 400);
    await DB.prepare('INSERT INTO bud_wit (pair, whose, d, w, h, t) VALUES (?1,?2,?3,?4,?5,?6) ON CONFLICT(pair, whose) DO UPDATE SET d = ?3, w = ?4, h = ?5, t = ?6').bind(p.id, o, b.d, Math.min(800, +b.w || 300), Math.min(400, +b.h || 150), now).run();
    await tell(o, 'signed', p.id); later(alert(DB, o, 'signed', myName, 'pledge')); return json({ ok: true });
  }
  if (act === 'report') { // the team gets the reason and the last messages this person sent you
    const r = await DB.prepare("SELECT COUNT(*) AS n FROM fb WHERE uid = ?1 AND kind = 'report' AND t > ?2").bind(uid, now - DAY).first();
    if (r.n >= 10) return json({ error: 'slow' }, 429);
    const ms = (await DB.prepare("SELECT x, t FROM bud_msg WHERE pair = ?1 AND frm = ?2 AND k = 'txt' ORDER BY t DESC LIMIT 20").bind(p.id, o).all()).results || [];
    const him = await DB.prepare('SELECT name FROM bud_state WHERE uid = ?1').bind(o).first(), why = WHY.includes(b.why) ? b.why : 'other', note = String(b.note || '').trim().slice(0, 500);
    const text = [`About: ${him ? him.name : 'Nimbo'}`, note && `Note: ${note}`, ms.length ? 'Last messages:\n' + ms.reverse().map(m => `${new Date(m.t).toISOString().slice(0, 16).replace('T', ' ')}  ${m.x}`).join('\n') : 'No messages'].filter(Boolean).join('\n').slice(0, 4000);
    await DB.prepare("INSERT INTO fb (id, uid, t, kind, mood, chips, text, shot, info, status) VALUES (?1,?2,?3,'report',NULL,?4,?5,NULL,?6,'new')").bind(rid(), uid, now, JSON.stringify([why]), text, 'who: ' + o).run();
    later(alert(DB, OWNER, 'txt', 'Nimbo', 'inbox', DAY / 1000, 'Someone reported a quit buddy'));
    if (!b.block) return json({ ok: true });
  }
  if (act === 'block' || act === 'report') await DB.prepare('INSERT OR REPLACE INTO bud_block (uid, who, t) VALUES (?1,?2,?3)').bind(uid, o, now).run();
  if (act === 'leave' || act === 'block' || act === 'report') {
    await DB.batch(['buds WHERE id', 'bud_days WHERE pair', 'bud_wit WHERE pair', 'bud_msg WHERE pair'].map(x => DB.prepare(`DELETE FROM ${x} = ?1`).bind(p.id)));
    await tell(o, 'left', ''); return json({ ok: true });
  }
  return json({ error: 'bad act' }, 400);
}
