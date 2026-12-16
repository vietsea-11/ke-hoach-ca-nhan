// Lưu sẵn các tệp của app để mở được cả khi không có mạng.
const CACHE = 'ke-hoach-v3';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'cover.jpg', 'cover-light.jpg', 'logo.jpg', 'logo-light.jpg', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'mark.png', 'mark-light.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin === location.origin) {
    // Trang chính: lấy bản mới khi có mạng, không có mạng thì dùng bản đã lưu
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return r; }).catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
  } else if (url.hostname.endsWith('fonts.googleapis.com') || url.hostname.endsWith('fonts.gstatic.com')) {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return res; })));
  }
});
