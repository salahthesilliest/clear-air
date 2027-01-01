// Nimbo feedback: notes (bugs, ideas, ratings, kind words), the ideas board with votes,
// and replies from the owner. People are identified only by a hash of their private key.
const OWNER = 'ab80633fcaa911667a50b41df316ef89c283d5fa3f748687ae9960fc1601b4dc';
const KINDS = ['bug', 'idea', 'rate', 'nice'];
const MAX_VOTES = 3;
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const json = (body, status = 200) =>
  new Response(typeof body === 'string' ? body : JSON.stringify(body), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
// a picture, or a copied screen {v:1, html, css, ink}. The owner's inbox shows it in a frame where no script can run
const okShot = s => { if (typeof s !== 'string' || s.length > 1200000) return false; if (/^data:image\/(jpeg|png|webp);base64,[\w+/=]+$/.test(s)) return true; if (!s.startsWith('{"v":1')) return false; try { const x = JSON.parse(s); return typeof x.html === 'string' && typeof x.css === 'string'; } catch { return false; } };
// tags: up to 12 short words. Each one is cut by itself, so what is saved can always be read again
const tags = a => JSON.stringify((Array.isArray(a) ? a : []).filter(x => typeof x === 'string' && x.trim()).slice(0, 12).map(x => x.trim().slice(0, 40)));
const rid = () => Math.random().toString(36).slice(2, 10) + Date.now().toString(36);

async function who(request, env) {
  const key = request.headers.get('x-key') || '';
  if (!/^[\w-]{16,128}$/.test(key)) return null;
  let id = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(key)));
  const al = await env.DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(id).first();
  return al ? al.target : id;
}
async function ideas(env, uid) {
  const r = await env.DB.prepare('SELECT i.id, i.title, i.sub, i.tag, i.t, (SELECT COUNT(*) FROM votes v WHERE v.idea = i.id) AS n FROM ideas i ORDER BY n DESC, i.t').all();
  const mine = await env.DB.prepare('SELECT idea FROM votes WHERE uid = ?1').bind(uid).all();
  return { ideas: r.results || [], mine: (mine.results || []).map(x => x.idea), max: MAX_VOTES };
}

export async function onRequest({ request, env }) {
  const uid = await who(request, env);
  if (!uid) return json({ error: 'missing key' }, 401);
  const owner = uid === OWNER, url = new URL(request.url), q = url.searchParams;

  if (request.method === 'GET') {
    if (q.get('ideas')) return json(await ideas(env, uid));
    if (q.get('all')) {
      if (!owner) return json({ error: 'not allowed' }, 403);
      const r = await env.DB.prepare('SELECT id, uid, t, kind, mood, chips, text, info, reply, reply_t, status, length(shot) AS shotLen FROM fb ORDER BY t DESC LIMIT 200').all();
      return json(r.results || []);
    }
    if (q.get('shot')) {
      if (!owner) return json({ error: 'not allowed' }, 403);
      const r = await env.DB.prepare('SELECT shot FROM fb WHERE id = ?1').bind(q.get('shot')).first();
      return json({ shot: r ? r.shot : null });
    }
    // the person's own notes and any replies
    const r = await env.DB.prepare('SELECT id, t, kind, mood, text, reply, reply_t, status FROM fb WHERE uid = ?1 ORDER BY t DESC LIMIT 50').bind(uid).all();
    return json({ notes: r.results || [], owner });
  }

  if (request.method === 'POST') {
    let b;
    try { b = await request.json(); } catch { return json({ error: 'bad json' }, 400); }
    const act = b.act || 'note';
    if (act === 'note') {
      if (!KINDS.includes(b.kind)) return json({ error: 'bad kind' }, 400);
      const text = String(b.text || '').slice(0, 2000), shot = okShot(b.shot) ? b.shot : null;
      const recent = await env.DB.prepare('SELECT COUNT(*) AS n FROM fb WHERE uid = ?1 AND t > ?2').bind(uid, Date.now() - 3600e3).first();
      if (recent && recent.n >= 20) return json({ error: 'slow down' }, 429);
      const id = rid();
      await env.DB.prepare('INSERT INTO fb (id, uid, t, kind, mood, chips, text, shot, info, status) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10)')
        .bind(id, uid, Date.now(), b.kind, Number.isInteger(b.mood) ? b.mood : null, tags(b.chips), text, shot, String(b.info || '').slice(0, 500), 'new').run();
      return json({ ok: true, id });
    }
    if (act === 'vote') {
      const idea = String(b.idea || '');
      const ex = await env.DB.prepare('SELECT id FROM ideas WHERE id = ?1').bind(idea).first();
      if (!ex) return json({ error: 'no idea' }, 404);
      if (b.on) {
        const c = await env.DB.prepare('SELECT COUNT(*) AS n FROM votes WHERE uid = ?1').bind(uid).first();
        if (c.n >= MAX_VOTES) return json({ error: 'no votes left' }, 409);
        await env.DB.prepare('INSERT OR IGNORE INTO votes (uid, idea, t) VALUES (?1, ?2, ?3)').bind(uid, idea, Date.now()).run();
      } else await env.DB.prepare('DELETE FROM votes WHERE uid = ?1 AND idea = ?2').bind(uid, idea).run();
      return json(await ideas(env, uid));
    }
    if (!owner) return json({ error: 'not allowed' }, 403);
    if (act === 'reply') {
      await env.DB.prepare('UPDATE fb SET reply = ?2, reply_t = ?3, status = ?4 WHERE id = ?1')
        .bind(String(b.id), String(b.reply || '').slice(0, 1000), Date.now(), String(b.status || 'replied')).run();
      return json({ ok: true });
    }
    if (act === 'status') {
      await env.DB.prepare('UPDATE fb SET status = ?2 WHERE id = ?1').bind(String(b.id), ['new', 'seen', 'replied', 'done'].includes(b.status) ? b.status : 'done').run();
      return json({ ok: true });
    }
    if (act === 'del') {
      await env.DB.prepare('DELETE FROM fb WHERE id = ?1').bind(String(b.id)).run();
      return json({ ok: true });
    }
    if (act === 'idea') {
      const id = String(b.id || rid()).slice(0, 40);
      await env.DB.prepare('INSERT INTO ideas (id, title, sub, tag, t) VALUES (?1,?2,?3,?4,?5) ON CONFLICT(id) DO UPDATE SET title = ?2, sub = ?3, tag = ?4')
        .bind(id, String(b.title || '').slice(0, 80), String(b.sub || '').slice(0, 140), String(b.tag || ''), Date.now()).run();
      return json(await ideas(env, uid));
    }
    return json({ error: 'bad act' }, 400);
  }
  return json({ error: 'method' }, 405);
}
