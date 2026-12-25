// Is Nimbo on the App Store yet? The page asks here, and shows Apple's real badge as soon as the answer is yes.
const ID = '6851439852';
export async function onRequestGet() {
  let live = false, url = '', seen = 0;
  for (const c of ['us', 'fr']) {
    try {
      const r = await fetch(`https://itunes.apple.com/lookup?id=${ID}&country=${c}`, { headers: { 'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15', Accept: 'application/json' }, cf: { cacheTtl: 300, cacheEverything: true } });
      seen = r.status;
      const j = await r.json();
      if (j.resultCount > 0) { live = true; url = `https://apps.apple.com/app/id${ID}`; break; }
    } catch (e) {}
  }
  return new Response(JSON.stringify({ live, url, seen }), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'public, max-age=300' } });
}
