// Nimbo Plus: when selling starts, and the free codes for friends.
//   GET                          -> { live, gift, n, early }   n = "Your Nimbo number", used to receive a gift
//   GET ?v=4                     -> the same for the iPhone app from version 4 on: selling can start there first (conf 'plus_app')
//   GET ?codes=1        (owner)  -> every code
//   POST { act:'use', code, n }  -> gives Plus for life to that number. Used by the /gift page, no key needed
//   POST { act:'make' | 'name' | 'del' | 'live' }  (owner)
const OWNER = 'ab80633fcaa911667a50b41df316ef89c283d5fa3f748687ae9960fc1601b4dc';
const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const sha = async s => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const numOf = uid => uid.slice(0, 5).toUpperCase() + '-' + uid.slice(5, 10).toUpperCase();
const newCode = () => [...crypto.getRandomValues(new Uint8Array(10))].map(x => ABC[x % 32]).join('');

async function who(request, env) {
  const key = request.headers.get('x-key') || '';
  if (!/^[\w-]{16,128}$/.test(key)) return null;
  const id = await sha(key), al = await env.DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(id).first();
  return al ? al.target : id;
}

export async function onRequest({ request, env }) {
  const DB = env.DB, now = Date.now();
  const list = async () => json({ codes: (await DB.prepare('SELECT g.code, g.note, g.t, g.used, b.name FROM gift g LEFT JOIN bud_state b ON b.uid = g.uid ORDER BY g.t, g.code').all()).results || [] });

  if (request.method === 'GET') {
    const uid = await who(request, env);
    if (!uid) return json({ error: 'missing key' }, 401);
    if (new URL(request.url).searchParams.get('codes')) return uid === OWNER ? list() : json({ error: 'not allowed' }, 403);
    const conf = Object.fromEntries(((await DB.prepare("SELECT k, v FROM conf WHERE k IN ('plus_live','plus_app')").all()).results || []).map(x => [x.k, Number(x.v) || 0]));
    const app = Number(new URL(request.url).searchParams.get('v')) >= 4 ? conf.plus_app || 0 : 0;
    const g = await DB.prepare('SELECT code FROM gift WHERE uid = ?1 LIMIT 1').bind(uid).first();
    const on = app || conf.plus_live || 0, a = await DB.prepare('SELECT MIN(t) AS t FROM accounts WHERE uid = ?1').bind(uid).first();
    // early: signed in before selling started, so Plus is free until 2028. The web date (plus_live) counts for the iPhone app too. null = no account yet
    return json({ live: on, gift: !!g, n: numOf(uid), early: a && a.t != null ? on > 0 && a.t < Math.max(on, conf.plus_live || 0) : null });
  }
  if (request.method !== 'POST') return json({ error: 'method' }, 405);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad json' }, 400); }

  if (b.act === 'use') {
    const code = String(b.code || '').toUpperCase().replace(/[^A-Z0-9]/g, ''), n = String(b.n || '').toLowerCase().replace(/[^a-z0-9]/g, '');
    const ip = 'gift:' + (await sha('gift' + (request.headers.get('cf-connecting-ip') || ''))).slice(0, 24);
    const tries = await DB.prepare('SELECT COUNT(*) AS n FROM bud_try WHERE uid = ?1 AND t > ?2').bind(ip, now - 36e5).first();
    if (tries && tries.n >= 12) return json({ error: 'slow' }, 429);
    const no = async (e, s) => { await DB.prepare('INSERT INTO bud_try (uid, t) VALUES (?1, ?2)').bind(ip, now).run(); return json({ error: e }, s); };
    const g = code.length === 10 ? await DB.prepare('SELECT code, uid FROM gift WHERE code = ?1').bind(code).first() : null;
    if (!g) return no('code', 404);
    if (!/^[0-9a-f]{10}$/.test(n)) return no('number', 404);
    const a = await DB.prepare('SELECT uid FROM accounts WHERE uid >= ?1 AND uid < ?2 LIMIT 1').bind(n, n + 'g').first();
    if (g.uid) return a && a.uid === g.uid ? json({ ok: true }) : no('used', 409);
    if (!a) return no('number', 404);
    await DB.prepare('UPDATE gift SET uid = ?2, used = ?3 WHERE code = ?1 AND uid IS NULL').bind(code, a.uid, now).run();
    const after = await DB.prepare('SELECT uid FROM gift WHERE code = ?1').bind(code).first();
    return after && after.uid === a.uid ? json({ ok: true }) : no('used', 409);
  }

  if (await who(request, env) !== OWNER) return json({ error: 'not allowed' }, 403);
  const code = String(b.code || '');
  if (b.act === 'make') {
    const c = await DB.prepare('SELECT COUNT(*) AS n FROM gift').first();
    if (c && c.n >= 300) return json({ error: 'many' }, 409);
    await DB.prepare('INSERT INTO gift (code, note, t) VALUES (?1, ?2, ?3)').bind(newCode(), String(b.note || '').slice(0, 40), now).run();
  } else if (b.act === 'name') await DB.prepare('UPDATE gift SET note = ?2 WHERE code = ?1').bind(code, String(b.note || '').slice(0, 40)).run();
  else if (b.act === 'del') await DB.prepare('DELETE FROM gift WHERE code = ?1').bind(code).run();
  else if (b.act === 'live') {
    await DB.prepare("INSERT INTO conf (k, v) VALUES ('plus_live', ?1) ON CONFLICT(k) DO UPDATE SET v = ?1").bind(String(b.on ? now : 0)).run();
    return json({ live: b.on ? now : 0 });
  } else return json({ error: 'bad act' }, 400);
  return list();
}
