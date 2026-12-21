// The app moved from clear-air.pages.dev to getnimbo.pages.dev.
// Pages on the old address forward to the new one and carry the private sync key along.
const NEW = 'https://getnimbo.pages.dev';
export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (url.hostname !== 'clear-air.pages.dev' || url.pathname.startsWith('/api/') || request.method !== 'GET') return next();
  if (!/\.(png|svg|json|js|webp|ico)$/.test(url.pathname) && url.pathname !== '/privacy.html') {
    return new Response(`<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nimbo has moved</title><meta name="theme-color" content="#0B1F1C"></head>
<body style="margin:0;background:#0B1F1C;color:#EAF4F1;font:16px system-ui;display:grid;place-items:center;height:100vh;text-align:center">
<div><img src="/icon-192.png?v=2" width="96" height="96" style="border-radius:22px" alt=""><p>Nimbo has a new home. Taking you there…</p><p><a id="go" style="color:#3DDC97" href="${NEW}/">Open Nimbo</a></p></div>
<script>(function(){var h=location.hash,k='';try{k=localStorage.getItem('clearair_key')||''}catch(e){}
if(!/k=/.test(h)&&k)h='#k='+encodeURIComponent(k);var u='${NEW}/'+h;document.getElementById('go').href=u;
try{navigator.serviceWorker&&navigator.serviceWorker.getRegistrations().then(function(r){r.forEach(function(x){x.unregister()})})}catch(e){}
setTimeout(function(){location.replace(u)},600)})()</script></body></html>`, { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } });
  }
  if (url.pathname === '/privacy.html') return Response.redirect(NEW + '/privacy.html', 301);
  return next();
}
