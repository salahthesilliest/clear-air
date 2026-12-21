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
    ]);
    return json('{"ok":true}');
  }
  return json('{"error":"method"}', 405);
}
