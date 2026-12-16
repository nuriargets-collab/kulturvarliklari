/* kulturvarliklari.com.tr — çevrimdışı destek
   Önbellekler:
   kv-<sürüm>      çekirdek dosyalar (her sürümde yenilenir)
   kv-assets-…     görsel, yazı tipi, betik (önce önbellek, arkada yenile)
   kv-pages        ziyaretçinin "Çevrimdışı kaydet" ile BİLEREK kaydettiği sayfa/ses — otomatik temizlenmez
   kv-oto          gezinirken kendiliğinden saklanan sayfa ve JSON — en fazla OTO_ADET kayıt, OTO_GUN günden eski kayıt silinir */
const V = 'kv-20261216g';
const A = 'kv-assets-20261216a';
const P = 'kv-pages', O = 'kv-oto';
const OTO_ADET = 60, OTO_GUN = 21, OTO_MAX_BAYT = 2 * 1024 * 1024;
const CORE = ['./', 'index.html', 'site.css', 'app.js', 'data.json', 'fonts/fonts.css', 'favicon.svg', 'offline.html', 'acil.html', 'manifest.webmanifest'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const ks = await caches.keys();
    await Promise.all(ks.filter(k => k.startsWith('kv-') && k !== V && k !== P && k !== O && k !== A).map(k => caches.delete(k)));
    // Eski sürümler kv-pages'e kendiliğinden JSON da yazıyordu (metinler.json ~7 MB). Kullanıcı JSON kaydetmez; bunları temizle.
    try { const c = await caches.open(P); for (const q of await c.keys()) if (new URL(q.url).pathname.endsWith('.json')) await c.delete(q); } catch (x) {}
    await otoBudama();
    await self.clients.claim();
  })());
});

async function otoBudama() {
  try {
    const c = await caches.open(O), ks = await c.keys(), sinir = Date.now() - OTO_GUN * 864e5;
    for (const q of ks) { const m = await c.match(q); const t = +(m && m.headers.get('x-kv-t')) || 0; if (t < sinir) await c.delete(q); }
    const kalan = await c.keys();
    for (let i = 0; i < kalan.length - OTO_ADET; i++) await c.delete(kalan[i]);   // en eskiler başta
  } catch (x) {}
}
async function otoKaydet(r, res) {
  try {
    const len = +res.headers.get('content-length') || 0;
    if (len > OTO_MAX_BAYT) return;
    const kayitli = await caches.open(P).then(c => c.match(r));
    if (kayitli) { await caches.open(P).then(c => c.put(r, res)); return; }   // kullanıcının kaydettiği sayfayı güncel tut
    const b = await res.blob();
    if (b.size > OTO_MAX_BAYT) return;
    const h = new Headers(res.headers); h.set('x-kv-t', String(Date.now()));
    const c = await caches.open(O);
    await c.delete(r);   // sıralamada sona geçsin
    await c.put(r, new Response(b, { status: res.status, statusText: res.statusText, headers: h }));
    if (Math.random() < 0.1) otoBudama();
  } catch (x) {}
}

self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  // Çevrimdışı kaydedilen sesli anlatım: önbellekte varsa oradan (parçalı istek destekli)
  if (r.method === 'GET' && u.origin === location.origin && /\.mp3$/.test(u.pathname)) {
    e.respondWith(caches.open(P).then(c => c.match(r.url)).then(m => {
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
  const isJson = u.pathname.endsWith('.json');
  const isPage = !isJson && (r.mode === 'navigate' || (r.headers.get('accept') || '').includes('text/html'));
  if (isPage || isJson) {
    // Önce ağ; olmazsa önbellek. Sayfa için son çare çevrimdışı sayfası; JSON için açık bir JSON hatası (HTML değil).
    e.respondWith(fetch(r).then(res => {
      if (res.ok) e.waitUntil(otoKaydet(r, res.clone()));
      return res;
    }).catch(() => caches.match(r, { ignoreSearch: true }).then(m => m || (isJson
      ? new Response(JSON.stringify({ hata: 'cevrimdisi', mesaj: 'İnternet bağlantısı yok ve bu veri önbellekte bulunmuyor.' }), { status: 503, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } })
      : caches.match('offline.html')))));
    return;
  }
  // Görseller, yazı tipleri, betikler: önbellekten hızlı, arka planda yenile
  e.respondWith(caches.match(r).then(m => {
    const net = fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(A).then(c => c.put(r, cp)); } return res; }).catch(() => m || caches.match(r, { ignoreSearch: true }));
    return m || net;
  }));
});
