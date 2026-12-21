// Anonymous trends (opt-in only). One row per person per day, with coarse fields only:
// no names, photos, brands, logs or exact age. The row id is a hash, never the private key.
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
const json = (body, status = 200) =>
  new Response(body, { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
const pick = (v, list) => (list.includes(v) ? v : null);
const num = (v, max) => (typeof v === 'number' && isFinite(v) && v >= 0 && v <= max ? Math.round(v * 10) / 10 : null);

export async function onRequestPost({ request, env }) {
  const key = request.headers.get('x-key') || '';
  if (!/^[\w-]{16,128}$/.test(key)) return json('{"error":"missing key"}', 401);
  let id = hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(key)));
  const al = await env.DB.prepare('SELECT target FROM alias WHERE id = ?1').bind(id).first();
  if (al) id = al.target;
  let b;
  try { b = await request.json(); } catch { return json('{"error":"bad json"}', 400); }
  const day = new Date().toISOString().slice(0, 10);
  const row = {
    country: typeof b.country === 'string' ? b.country.slice(0, 40) : null,
    age: pick(b.age, ['18-24', '25-34', '35-44', '45-54', '55+']),
    type: pick(b.type, ['disp', 'pod', 'refill', 'mod']),
    nic: pick(b.nic, ['salt', 'free', 'syn', 'zero', 'unsure']),
    mg: num(b.mg, 100),
    sessions: num(b.sessions, 500),
    puffs: num(b.puffs, 5000),
    goal: typeof b.goal === 'string' ? b.goal.slice(0, 20) : null,
  };
  await env.DB.prepare('INSERT OR REPLACE INTO anon (uid, day, country, age, type, nic, mg, sessions, puffs, goal) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10)')
    .bind(id, day, row.country, row.age, row.type, row.nic, row.mg, row.sessions, row.puffs, row.goal).run();
  return json('{"ok":true}');
}
