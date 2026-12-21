// Fetches a picture from another website so the app can cut out the background.
// Images only, 4 MB max, http(s) only, no private addresses.
const MAX = 4 * 1024 * 1024;
export async function onRequestGet({ request }) {
  const u = new URL(request.url).searchParams.get('u') || '';
  let target;
  try { target = new URL(u); } catch { return new Response('Bad link', { status: 400 }); }
  if (!/^https?:$/.test(target.protocol)) return new Response('Bad link', { status: 400 });
  const h = target.hostname;
  if (/^(localhost|127\.|10\.|192\.168\.|169\.254\.|0\.|\[)/.test(h) || /^172\.(1[6-9]|2\d|3[01])\./.test(h) || h.endsWith('.local') || h.endsWith('.internal'))
    return new Response('Not allowed', { status: 400 });
  let r;
  try { r = await fetch(target.toString(), { headers: { 'User-Agent': 'Mozilla/5.0 Nimbo', Accept: 'image/*' }, redirect: 'follow', cf: { cacheTtl: 86400 } }); }
  catch { return new Response('Could not load', { status: 502 }); }
  const type = (r.headers.get('content-type') || '').split(';')[0].trim();
  if (!r.ok || !/^image\/(png|jpe?g|webp|gif|avif)$/.test(type)) return new Response('Not an image', { status: 415 });
  const len = +r.headers.get('content-length') || 0;
  if (len > MAX) return new Response('Too big', { status: 413 });
  const buf = await r.arrayBuffer();
  if (buf.byteLength > MAX) return new Response('Too big', { status: 413 });
  return new Response(buf, { headers: { 'Content-Type': type, 'Cache-Control': 'public, max-age=86400', 'X-Content-Type-Options': 'nosniff' } });
}
