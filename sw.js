/* kulturvarliklari.com.tr — çevrimdışı destek */
const V = 'kv-acil-20261213';
const A = 'kv-assets-acil-20261213';
const CORE = ['./', 'index.html', 'site.css', 'app.js', 'data.json', 'fonts/fonts.css', 'favicon.svg', 'offline.html', 'acil.html', 'manifest.webmanifest'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('kv-') && k !== V && k !== 'kv-pages' && k !== A).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  // Çevrimdışı kaydedilen sesli anlatım: önbellekte varsa oradan (parçalı istek destekli)
  if (r.method === 'GET' && u.origin === location.origin && /\.mp3$/.test(u.pathname)) {
    e.respondWith(caches.open('kv-pages').then(c => c.match(r.url)).then(m => {
      if (!m) return fetch(r);
      const range = r.headers.get('range');
      if (!range) return m;
      return m.arrayBuffer().then(buf => {
        const g = /bytes=(\d*)-(\d*)/.exec(range) || [], n = buf.byteLength;
        const s = g[1] ? +g[1] : 0, en = g[2] ? Math.min(+g[2], n - 1) : n - 1;
        return new Response(buf.slice(s, en + 1), { status: 206, headers: { 'Content-Range': `bytes ${s}-${en}/${n}`, 'Content-Length': String(en - s + 1), 'Content-Type': 'audio/mpeg', 'Accept-Ranges': 'bytes' } });
      });
    }));
    return;
  }
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.includes('/api/') || /\.(mp4|webm|mp3)$/.test(u.pathname) || r.headers.has('range')) return;
  const isPage = r.mode === 'navigate' || (r.headers.get('accept') || '').includes('text/html') || u.pathname.endsWith('.json');
  if (isPage) {
    // Önce ağ; olmazsa önbellek; o da yoksa çevrimdışı sayfası
    e.respondWith(fetch(r).then(res => {
      if (res.ok) { const cp = res.clone(); caches.open('kv-pages').then(c => c.put(r, cp)); }
      return res;
    }).catch(() => caches.match(r, { ignoreSearch: true }).then(m => m || caches.match('offline.html'))));
    return;
  }
  // Görseller, yazı tipleri, betikler: önbellekten hızlı, arka planda yenile
  e.respondWith(caches.match(r).then(m => {
    const net = fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(A).then(c => c.put(r, cp)); } return res; }).catch(() => m || caches.match(r, { ignoreSearch: true }));
    return m || net;
  }));
});
