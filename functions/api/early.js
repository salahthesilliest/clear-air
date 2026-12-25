// People who asked on the website to be told first when Nimbo is on the App Store.
//   POST { email, lang, web }   from the website (no key needed). "web" is a hidden field only robots fill in
//   GET                (owner)  -> the list
//   POST { act:'del', email }  (owner) -> take someone off the list
const OWNER = 'ab80633fcaa911667a50b41df316ef89c283d5fa3f748687ae9960fc1601b4dc';
const SITES = ['https://trynimbo.pages.dev', 'https://nimboapp.pages.dev'];
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const sha = async s => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const TABLE = 'CREATE TABLE IF NOT EXISTS early (email TEXT PRIMARY KEY, lang TEXT, t INTEGER NOT NULL)';

export async function onRequest({ request, env }) {
  const from = request.headers.get('origin') || '', H = { 'content-type': 'application/json', 'cache-control': 'no-store', vary: 'Origin' };
  if (SITES.includes(from)) { H['access-control-allow-origin'] = from; H['access-control-allow-headers'] = 'content-type'; H['access-control-allow-methods'] = 'POST'; }
  const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: H });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: H });
  const DB = env.DB, now = Date.now();
  const owner = async () => {
    const key = request.headers.get('x-key') || '';
    if (!/^[\w-]{16,128}$/.test(key)) return false;
    const id = await sha(key), al = await DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(id).first();
    return (al ? al.target : id) === OWNER;
  };
  if (request.method === 'GET') {
    if (!(await owner())) return json({ error: 'not allowed' }, 403);
    await DB.prepare(TABLE).run();
    return json({ list: (await DB.prepare('SELECT email, lang, t FROM early ORDER BY t').all()).results || [] });
  }
  if (request.method !== 'POST') return json({ error: 'method' }, 405);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad json' }, 400); }
  const email = String(b.email || '').trim().toLowerCase();
  if (b.act === 'del') {
    if (!(await owner())) return json({ error: 'not allowed' }, 403);
    await DB.prepare('DELETE FROM early WHERE email = ?1').bind(email).run();
    return json({ ok: true });
  }
  if (b.web) return json({ ok: true });
  if (email.length > 120 || !/^[^\s@<>"',;:()\[\]\\]+@[^\s@<>"',;:()\[\]\\]+\.[a-z\u00a1-\uffff]{2,}$/i.test(email)) return json({ error: 'email' }, 400);
  // a few tries per hour from one place, kept as a scrambled address
  const ip = 'early:' + (await sha('early' + (request.headers.get('cf-connecting-ip') || ''))).slice(0, 24);
  const tries = await DB.prepare('SELECT COUNT(*) AS n FROM bud_try WHERE uid = ?1 AND t > ?2').bind(ip, now - 36e5).first();
  if (tries && tries.n >= 10) return json({ error: 'slow' }, 429);
  await DB.prepare('INSERT INTO bud_try (uid, t) VALUES (?1, ?2)').bind(ip, now).run();
  await DB.prepare(TABLE).run();
  await DB.prepare('INSERT INTO early (email, lang, t) VALUES (?1, ?2, ?3) ON CONFLICT(email) DO NOTHING').bind(email, ['en', 'fr', 'es', 'ar'].includes(b.lang) ? b.lang : 'en', now).run();
  return json({ ok: true });
}
