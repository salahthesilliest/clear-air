// Clear Air sync API (Cloudflare Pages Function). Data is stored under a hash of the
// private key kept on the phone, so only someone with that key can read or change it.
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const json = (body, status = 200) =>
  new Response(body, { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });

export async function onRequest({ request, env }) {
  const key = request.headers.get('x-key') || '';
  if (!/^[\w-]{16,128}$/.test(key)) return json('{"error":"missing key"}', 401);
  let id = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(key)));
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
    if (old && ((old.n || 0) - doc.logs.length >= 3 || (Number(doc.cut) || 0) > (Number(old.cut) || 0)))
      await env.DB.prepare('INSERT OR IGNORE INTO backups (id, day, doc) VALUES (?1, ?2, ?3)').bind(id, 'before-' + new Date(now).toISOString().slice(0, 16), old.doc).run();
    await env.DB.batch([
      env.DB.prepare('INSERT INTO docs (id, doc, u, updated_at) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(id) DO UPDATE SET doc = ?2, u = ?3, updated_at = ?4')
        .bind(id, body, Number(doc.u) || 0, now),
      // daily safety copy: the first save of each day is kept as that day's backup
      env.DB.prepare('INSERT OR IGNORE INTO backups (id, day, doc) VALUES (?1, ?2, ?3)').bind(id, day, body),
    ]);
    return json('{"ok":true}');
  }
  if (request.method === 'DELETE') {
    // the user asked to remove everything: the log, every daily backup, linked devices and trends
    await env.DB.batch([
      env.DB.prepare('DELETE FROM docs WHERE id = ?1').bind(id),
      env.DB.prepare('DELETE FROM backups WHERE id = ?1').bind(id),
      env.DB.prepare('DELETE FROM alias WHERE target = ?1 OR id = ?1').bind(id),
      env.DB.prepare('DELETE FROM anon WHERE uid = ?1').bind(id),
      env.DB.prepare('DELETE FROM accounts WHERE uid = ?1').bind(id),
      // quit buddies: everything shared goes too
      ...['bud_days', 'bud_wit', 'bud_msg'].map(t => env.DB.prepare(`DELETE FROM ${t} WHERE pair IN (SELECT id FROM buds WHERE a = ?1 OR b = ?1)`).bind(id)),
      env.DB.prepare('DELETE FROM buds WHERE a = ?1 OR b = ?1').bind(id),
      env.DB.prepare('DELETE FROM bud_msg WHERE uid = ?1 OR frm = ?1').bind(id),
      env.DB.prepare('DELETE FROM bud_sos WHERE uid = ?1 OR who = ?1').bind(id),
      env.DB.prepare("DELETE FROM bud_block WHERE uid <> '*' AND (uid = ?1 OR who = ?1)").bind(id),
      // messages to the team and votes. Safety reports stay
      env.DB.prepare("DELETE FROM fb WHERE uid = ?1 AND kind <> 'report'").bind(id),
      env.DB.prepare('DELETE FROM votes WHERE uid = ?1').bind(id),
      env.DB.prepare("UPDATE gift SET uid = 'gone' WHERE uid = ?1").bind(id),
      ...['bud_state', 'bud_code', 'bud_try', 'push'].map(t => env.DB.prepare(`DELETE FROM ${t} WHERE uid = ?1`).bind(id)),
    ]);
    return json('{"ok":true}');
  }
  return json('{"error":"method"}', 405);
}
