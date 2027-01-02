// Nimbo offline support: keeps the app opening without internet.
// The app page is fetched fresh when online and served from the saved copy when offline.
// Sync calls (/api/...) are never cached.
const CACHE = 'nimbo-v48';
const SHELL = ['/', '/next', '/manifest.json', '/icon-192.png', '/icon-512.png', '/privacy.html'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.pathname.startsWith('/api/') || url.pathname.startsWith('/gift') || url.pathname === '/version.json') return;
  if (url.origin === location.origin) {
    // network first, saved copy when offline
    e.respondWith(fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req).then(r => r || caches.match('/'))));
  } else if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    // fonts: saved copy first
    e.respondWith(caches.match(req).then(r => r || fetch(req).then(res => {
      const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res;
    })));
  }
});

// alerts from a quit buddy, even with Nimbo closed
self.addEventListener('push', e => {
  let d = {}; try { d = e.data.json(); } catch (x) { /* an empty alert still has to show something */ }
  e.waitUntil(self.registration.showNotification(d.t || 'Nimbo', { body: d.b || '', icon: '/icon-192.png', badge: '/icon-192.png', tag: d.tag || 'nimbo', renotify: true, data: { go: d.go || '' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const go = (e.notification.data || {}).go || '';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(L => {
    const c = L.find(x => new URL(x.url).origin === location.origin);
    if (c) { c.postMessage({ go }); return c.focus(); }
    return self.clients.openWindow('/?go=' + encodeURIComponent(go));
  }));
});
