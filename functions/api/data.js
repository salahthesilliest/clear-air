// Clear Air sync API (Cloudflare Pages Function). Data is stored under a hash of the
// private key kept on the phone, so only someone with that key can read or change it.
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const json = (body, status = 200) =>
  new Response(body, { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });

/* ---------- limits: how much one connection may do in an hour ----------
   A save costs 1 point, 1 more for every 100 KB sent, and 1 more for every 4 KB it adds to what is stored.
   A new log costs 1 point, and 1 more for every 20 KB.
   Many phones can share one address (an office, a mobile network), so this is far above normal use. A phone that
   is told to wait loses nothing: its log stays on the phone and is sent again within a minute. */
const NEW_MAX = 200, SAVE_MAX = 6000, KEEP_DAYS = 60;
// an IPv6 connection owns a whole /64, so that part counts as one address
const net = ip => (ip.includes(':') ? [...ip.split('::')[0].split(':'), 0, 0, 0, 0].slice(0, 4).join(':') : ip);
async function count(DB, k, now, by = 1) {
  const up = () => DB.prepare('INSERT INTO hits (k, n, t) VALUES (?1, ?2, ?3) ON CONFLICT(k) DO UPDATE SET n = n + ?2 RETURNING n').bind(k, by, now).first();
  try {
    try { return (await up()).n; } catch { await DB.prepare('CREATE TABLE IF NOT EXISTS hits (k TEXT PRIMARY KEY, n INTEGER NOT NULL, t INTEGER NOT NULL)').run(); return (await up()).n; }
  } catch { return 0; } // counting must never stop someone from saving
}
async function tooMuch(request, DB, kind, by, max, now) {
  const ip = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(kind + net(request.headers.get('cf-connecting-ip') || '')))).slice(0, 24);
  return await count(DB, `${kind}:${ip}:${Math.floor(now / 36e5)}`, now, by) - by >= max;
}
// once a day: daily safety copies older than 60 days go. Only rows named by a plain date: 'before-...' (kept before a big
// change), 'pending-restore' (still on its way to a phone) and 'restored-...' are never touched
async function tidy(DB, now) {
  try {
    if (await count(DB, 'tidy:' + new Date(now).toISOString().slice(0, 10), now) !== 1) return;
    await DB.batch([
      DB.prepare("DELETE FROM backups WHERE (id, day) IN (SELECT id, day FROM backups WHERE day GLOB '20[0-9][0-9]-[0-9][0-9]-[0-9][0-9]' AND day < ?1 LIMIT 1000)").bind(new Date(now - KEEP_DAYS * 864e5).toISOString().slice(0, 10)),
      DB.prepare('DELETE FROM hits WHERE t < ?1').bind(now - 2 * 864e5),
    ]);
  } catch { /* tomorrow again */ }
}

/* ---------- a log that was deleted for good ----------
   leaves one small row behind, {"deleted":<when>}, so another phone with an old copy does not send it again. */
const IS_GONE = `substr(doc, 1, 11) = '{"deleted":'`;
const goneAt = row => { const m = row && /^\{"deleted":(\d{13})\}$/.exec(row.doc); return m ? m[1] : null; };
// the phone erases itself only on this answer, signed with its own private key
async function gone(key, t) {
  const te = new TextEncoder(), k = await crypto.subtle.importKey('raw', te.encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return json(`{"deleted":${t},"sig":"${hex(await crypto.subtle.sign('HMAC', k, te.encode('nimbo-deleted:' + t)))}"}`, 410);
}

export async function onRequest(ctx) {
  const { request, env } = ctx;
  const key = request.headers.get('x-key') || '';
  if (!/^[\w-]{16,128}$/.test(key)) return json('{"error":"missing key"}', 401);
  const raw = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(key)));
  let id = raw;
  // a device that started with its own key can be linked to the main log
  const al = await env.DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(id).first();
  if (al) id = al.target;

  if (request.method === 'GET') {
    const qs = new URL(request.url).searchParams;
    if (qs.get('backups')) {
      const r = await env.DB.prepare("SELECT day, length(doc) AS size, json_array_length(json_extract(doc,'$.logs')) AS logs FROM backups WHERE id = ?1 AND day NOT LIKE 'pending%' ORDER BY day DESC LIMIT 60").bind(id).all();
      return json(JSON.stringify(r.results || []));
    }
    if (qs.get('day')) {
      const r = await env.DB.prepare('SELECT doc FROM backups WHERE id = ?1 AND day = ?2').bind(id, qs.get('day')).first();
      return json(r ? r.doc : 'null');
    }
    // a copy put aside to be merged by the app itself, so a restore always reaches the phone
    if (qs.get('pending') === 'ack') {
      await env.DB.prepare("UPDATE OR REPLACE backups SET day = 'restored-' || ?2 WHERE id = ?1 AND day = 'pending-restore'").bind(id, new Date().toISOString().slice(0, 16)).run();
      return json('{"ok":true}');
    }
    if (qs.get('pending')) {
      const r = await env.DB.prepare("SELECT doc FROM backups WHERE id = ?1 AND day = 'pending-restore'").bind(id).first();
      return json('{"pending":' + (r ? r.doc : 'null') + '}');
    }
    const row = await env.DB.prepare('SELECT doc FROM docs WHERE id = ?1').bind(id).first();
    if (goneAt(row)) return gone(key, goneAt(row));
    return json(row ? row.doc : 'null');
  }
  if (request.method === 'PUT') {
    const body = await request.text();
    if (body.length > 2_000_000) return json('{"error":"too large"}', 413);
    let doc;
    try { doc = JSON.parse(body); } catch { return json('{"error":"bad json"}', 400); }
    if (!doc || typeof doc !== 'object' || !Array.isArray(doc.logs)) return json('{"error":"bad data"}', 400);
    const now = Date.now(), day = new Date(now).toISOString().slice(0, 10);
    // safety net: if this save removes many sessions or starts over, keep a copy of what was there
    const old = await env.DB.prepare("SELECT json_array_length(json_extract(doc,'$.logs')) AS n, json_extract(doc,'$.cut') AS cut, doc FROM docs WHERE id = ?1").bind(id).first();
    if (goneAt(old)) return gone(key, goneAt(old));
    const keep = !!old && ((old.n || 0) - doc.logs.length >= 3 || (Number(doc.cut) || 0) > (Number(old.cut) || 0)), was = old ? old.doc.length : 0;
    const points = old ? 1 + Math.floor(body.length / 1e5) + Math.floor((Math.max(0, body.length - was) + (keep ? was : 0)) / 4e3) : 1 + Math.floor(body.length / 2e4);
    if (await tooMuch(request, env.DB, old ? 'save' : 'new', points, old ? SAVE_MAX : NEW_MAX, now)) return json('{"error":"slow"}', 429);
    if (keep)
      await env.DB.prepare('INSERT OR IGNORE INTO backups (id, day, doc) VALUES (?1, ?2, ?3)').bind(id, 'before-' + new Date(now).toISOString().slice(0, 16), old.doc).run();
    // (a log deleted by another phone in this very moment stays deleted)
    const done = await env.DB.batch([
      env.DB.prepare(`INSERT INTO docs (id, doc, u, updated_at) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(id) DO UPDATE SET doc = ?2, u = ?3, updated_at = ?4 WHERE NOT (${IS_GONE.replace('doc', 'docs.doc')})`)
        .bind(id, body, Number(doc.u) || 0, now),
      // daily safety copy: the first save of each day is kept as that day's backup
      env.DB.prepare(`INSERT OR IGNORE INTO backups (id, day, doc) SELECT ?1, ?2, ?3 WHERE NOT EXISTS (SELECT 1 FROM docs WHERE id = ?1 AND ${IS_GONE})`).bind(id, day, body),
    ]);
    if (done[1].meta.changes) ctx.waitUntil(tidy(env.DB, now));
    return json('{"ok":true}');
  }
  if (request.method === 'DELETE') {
    // the user asked to remove everything: the log, every daily backup, linked devices and trends.
    // A phone that signed in to this account keeps the log it had before under its own id: those ids go as well
    const linked = ((await env.DB.prepare('SELECT id FROM alias WHERE target = ?1').bind(id).all()).results || []).map(x => x.id);
    const had = linked.length || await env.DB.prepare('SELECT 1 AS x FROM docs WHERE id = ?1').bind(id).first();
    const ids = JSON.stringify([...new Set([id, raw, ...linked])]), now = Date.now(), del = (sql, ...a) => env.DB.prepare(sql.replaceAll('@', '(SELECT value FROM json_each(?1))')).bind(ids, ...a);
    await env.DB.batch([
      del('DELETE FROM docs WHERE id IN @'),
      // what is left of each of them: one line that says it was deleted (nothing to remember for a key that never had a log)
      ...(had ? [del('INSERT INTO docs (id, doc, u, updated_at) SELECT value, ?2, 0, ?3 FROM json_each(?1)', `{"deleted":${now}}`, now)] : []),
      del('DELETE FROM backups WHERE id IN @'),
      del('DELETE FROM alias WHERE target IN @ OR id IN @'),
      del('DELETE FROM anon WHERE uid IN @'),
      del('DELETE FROM accounts WHERE uid IN @'),
      // quit buddies: everything shared goes too
      ...['bud_days', 'bud_wit', 'bud_msg'].map(t => del(`DELETE FROM ${t} WHERE pair IN (SELECT id FROM buds WHERE a IN @ OR b IN @)`)),
      del('DELETE FROM buds WHERE a IN @ OR b IN @'),
      del('DELETE FROM bud_msg WHERE uid IN @ OR frm IN @'),
      del('DELETE FROM bud_sos WHERE uid IN @ OR who IN @'),
      del("DELETE FROM bud_block WHERE uid <> '*' AND (uid IN @ OR who IN @)"),
      // messages to the team and votes. Safety reports stay
      del("DELETE FROM fb WHERE uid IN @ AND kind <> 'report'"),
      del('DELETE FROM votes WHERE uid IN @'),
      del("UPDATE gift SET uid = 'gone' WHERE uid IN @"),
      ...['bud_state', 'bud_code', 'bud_try', 'push'].map(t => del(`DELETE FROM ${t} WHERE uid IN @`)),
    ]);
    return json('{"ok":true}');
  }
  return json('{"error":"method"}', 405);
}
