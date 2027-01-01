// Sign in with Google or Apple. They hand the phone a signed note (id_token); this checks the signature and links
// that account to the log the phone is using. Only a hash of the account number and a shortened
// email ("se…@gmail.com") are kept. No secret is needed: the client id is public.
//   GET                                  -> { on, id, mail, via }
//   POST { token, rnd, via?, merge? }    -> { state: new | same | back | pick, n }
const WHO = {
  google: { keys: 'https://www.googleapis.com/oauth2/v3/certs', iss: ['https://accounts.google.com', 'accounts.google.com'], aud: env => env.GOOGLE_ID },
  apple: { keys: 'https://appleid.apple.com/auth/keys', iss: ['https://appleid.apple.com'], aud: env => env.APPLE_ID || 'com.salahbougrine.nimbo' } // the iPhone app itself
};
const KEYS = {};
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const sha = async s => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const unb = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const part = s => JSON.parse(new TextDecoder().decode(unb(s)));

async function signKey(via, kid) {
  let K = KEYS[via];
  if (!K || Date.now() - K.t > 3600e3 || !K.keys.some(k => k.kid === kid)) {
    const r = await fetch(WHO[via].keys);
    if (!r.ok) throw new Error('keys');
    K = KEYS[via] = { keys: (await r.json()).keys, t: Date.now() };
  }
  const k = K.keys.find(x => x.kid === kid);
  if (!k) throw new Error('key');
  return crypto.subtle.importKey('jwk', { kty: k.kty, n: k.n, e: k.e, alg: 'RS256', ext: true }, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
}
async function check(token, via, clientId, nonce) {
  const p = String(token || '').split('.');
  if (p.length !== 3) throw new Error('shape');
  const head = part(p[0]), c = part(p[1]), now = Date.now() / 1000;
  if (head.alg !== 'RS256') throw new Error('alg');
  if (!await crypto.subtle.verify('RSASSA-PKCS1-v1_5', await signKey(via, head.kid), unb(p[2]), new TextEncoder().encode(p[0] + '.' + p[1]))) throw new Error('signature');
  if (c.aud !== clientId || !WHO[via].iss.includes(c.iss)) throw new Error('audience');
  if (!(c.exp > now - 30) || c.iat > now + 300) throw new Error('time');
  if (c.nonce !== nonce || !c.sub) throw new Error('nonce');
  return c;
}
const short = m => { const [a, b] = String(m || '').split('@'); return b && b !== 'privaterelay.appleid.com' ? a.slice(0, 2) + '…@' + b : ''; };
const label = (via, c) => (via === 'apple' ? 'apple|' : '') + short(c.email); // which button they used is kept with it

export async function onRequest({ request, env }) {
  const ID = env.GOOGLE_ID || '', DB = env.DB, key = request.headers.get('x-key') || '';
  if (!/^[\w-]{16,128}$/.test(key)) return json({ error: 'missing key' }, 401);
  if (!ID) return json({ on: false });
  const raw = await sha(key), al = await DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(raw).first(), cur = al ? al.target : raw;

  if (request.method === 'GET') {
    const a = await DB.prepare('SELECT mail FROM accounts WHERE uid = ?1 ORDER BY t LIMIT 1').bind(cur).first();
    const ap = !!a && String(a.mail || '').startsWith('apple|'), m = a ? String(a.mail || '').replace('apple|', '') : '';
    return json({ on: true, id: ID, mail: a ? m || (ap ? 'Apple' : 'Google') : null, via: a ? (ap ? 'apple' : 'google') : null });
  }
  if (request.method !== 'POST') return json({ error: 'method' }, 405);
  // a log that was deleted can't be signed in to again: the phone starts a new one first
  if (await DB.prepare(`SELECT 1 AS x FROM docs WHERE id = ?1 AND substr(doc, 1, 11) = '{"deleted":'`).bind(cur).first()) return json({ error: 'deleted' }, 410);
  let b, c;
  try { b = await request.json(); } catch { return json({ error: 'bad json' }, 400); }
  if (!/^[\w-]{16,64}$/.test(b.rnd || '')) return json({ error: 'bad request' }, 400);
  const via = b.via === 'apple' ? 'apple' : 'google';
  // the note must have been asked for by this very phone
  try { c = await check(b.token, via, WHO[via].aud(env), await sha(key + ':' + b.rnd)); } catch (e) { return json({ error: 'not verified' }, 401); }

  const sub = await sha(via + ':' + c.sub), acc = await DB.prepare('SELECT uid FROM accounts WHERE sub = ?1').bind(sub).first();
  if (!acc) {
    await DB.prepare('INSERT INTO accounts (sub, uid, mail, t) VALUES (?1, ?2, ?3, ?4)').bind(sub, cur, label(via, c), Date.now()).run();
    return json({ state: 'new' });
  }
  if (acc.uid === cur) return json({ state: 'same' });
  const count = id => DB.prepare("SELECT json_array_length(json_extract(doc,'$.logs')) AS n, doc FROM docs WHERE id = ?1").bind(id).first();
  const there = await count(acc.uid), here = await count(cur);
  if (!there || (!(there.n > 0) && here && here.n > 0)) { // that account's log was deleted, or is empty: this phone's log takes its place
    await DB.prepare('UPDATE accounts SET uid = ?2, mail = ?3 WHERE sub = ?1').bind(sub, cur, label(via, c)).run();
    await DB.prepare('UPDATE gift SET uid = ?2 WHERE uid = ?1').bind(acc.uid, cur).run();
    return json({ state: 'new' });
  }
  if (here && here.n > 0 && b.merge !== true) return json({ state: 'pick', n: there.n || 0, here: here.n });
  const L = [];
  if (here && here.n > 0) {
    // this phone's own log is put aside for the app to add in, and kept as a backup too
    const day = 'before-' + new Date().toISOString().slice(0, 16);
    L.push(DB.prepare("INSERT OR REPLACE INTO backups (id, day, doc) VALUES (?1, 'pending-restore', ?2)").bind(acc.uid, here.doc),
      DB.prepare('INSERT OR REPLACE INTO backups (id, day, doc) VALUES (?1, ?2, ?3)').bind(acc.uid, day, here.doc));
  }
  L.push(DB.prepare('UPDATE alias SET target = ?2 WHERE target = ?1').bind(cur, acc.uid),
    DB.prepare('UPDATE accounts SET uid = ?2 WHERE uid = ?1').bind(cur, acc.uid),
    // buddies made on this phone come along
    DB.prepare('UPDATE buds SET a = ?2 WHERE a = ?1').bind(cur, acc.uid), DB.prepare('UPDATE buds SET b = ?2 WHERE b = ?1').bind(cur, acc.uid), DB.prepare('DELETE FROM buds WHERE a = b'),
    DB.prepare('UPDATE push SET uid = ?2 WHERE uid = ?1').bind(cur, acc.uid), DB.prepare('UPDATE gift SET uid = ?2 WHERE uid = ?1').bind(cur, acc.uid), DB.prepare('UPDATE bud_wit SET whose = ?2 WHERE whose = ?1').bind(cur, acc.uid),
    DB.prepare('UPDATE bud_msg SET uid = ?2 WHERE uid = ?1').bind(cur, acc.uid), DB.prepare('UPDATE bud_msg SET frm = ?2 WHERE frm = ?1').bind(cur, acc.uid),
    DB.prepare('INSERT INTO alias (id, target) VALUES (?1, ?2) ON CONFLICT(id) DO UPDATE SET target = ?2').bind(raw, acc.uid));
  await DB.batch(L);
  return json({ state: 'back', n: there.n || 0 });
}
