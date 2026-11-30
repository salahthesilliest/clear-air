// Clear Air: serves the app and saves each person's data in Cloudflare D1.
// Data is stored under a hash of the private key kept on the phone, so only someone
// with that key (your private link) can read or change it. A copy is kept every day.

const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
const json = (body, status = 200) =>
  new Response(body, { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname !== '/api/data') return env.ASSETS.fetch(req);

    const key = req.headers.get('x-key') || '';
    if (!/^[\w-]{16,128}$/.test(key)) return json('{"error":"missing key"}', 401);
    const id = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(key)));

    if (req.method === 'GET') {
      const row = await env.DB.prepare('SELECT doc FROM docs WHERE id = ?1').bind(id).first();
      return json(row ? row.doc : 'null');
    }

    if (req.method === 'PUT') {
      const body = await req.text();
      if (body.length > 2_000_000) return json('{"error":"too large"}', 413);
      let doc;
      try { doc = JSON.parse(body); } catch { return json('{"error":"bad json"}', 400); }
      if (!doc || typeof doc !== 'object' || !Array.isArray(doc.logs)) return json('{"error":"bad data"}', 400);
      const now = Date.now(), day = new Date(now).toISOString().slice(0, 10);
      await env.DB.batch([
        env.DB.prepare(
          'INSERT INTO docs (id, doc, u, updated_at) VALUES (?1, ?2, ?3, ?4) ' +
          'ON CONFLICT(id) DO UPDATE SET doc = ?2, u = ?3, updated_at = ?4'
        ).bind(id, body, Number(doc.u) || 0, now),
        // daily safety copy: the first save of each day is kept as that day's backup
        env.DB.prepare('INSERT OR IGNORE INTO backups (id, day, doc) VALUES (?1, ?2, ?3)').bind(id, day, body),
      ]);
      return json('{"ok":true}');
    }

    return json('{"error":"method"}', 405);
  },
};
