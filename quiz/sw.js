/* 德文 B2 題庫 service worker：讓 app 第一次載入後可以離線使用。
   策略：同網域的檔案一律「先用快取、背景更新」（stale-while-revalidate），
   所以更新題庫或 index.html 後，下次開啟 app 就會看到新版。 */
const CACHE = "b2quiz-v1";
const SHELL = ["./", "index.html", "manifest.webmanifest", "icons/icon-192.png", "icons/icon-512.png",
  "icons/icon-maskable-512.png", "icons/apple-touch-icon.png", "icons/favicon-32.png", "tools/legacy-map.json"];

async function warm(fresh) {
  const c = await caches.open(CACHE);
  const opt = fresh ? { cache: "no-cache" } : undefined;
  const put = async u => { try { const r = await fetch(u, opt); if (r.ok) await c.put(u, r); } catch (e) {} };
  await Promise.all(SHELL.map(put));
  try {
    const r = await fetch("data/topics.json", { cache: "no-cache" });
    if (r.ok) { await c.put("data/topics.json", r.clone()); const reg = await r.json(); await Promise.all(reg.topics.map(t => put("data/" + t.id + ".json"))); }
  } catch (e) {}
}

self.addEventListener("install", e => { e.waitUntil(warm(false).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k.startsWith("b2quiz-")).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("message", e => {
  if (e.data && e.data.type === "warm") e.waitUntil(warm(true).then(() => e.source && e.source.postMessage({ type: "warmed" })));
});
self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    const hit = await c.match(req, { ignoreSearch: true });
    const net = fetch(req).then(r => { if (r.ok) c.put(req, r.clone()); return r; }).catch(() => null);
    if (hit) { e.waitUntil(net); return hit; }
    const r = await net;
    if (r) return r;
    if (req.mode === "navigate") { const i = await c.match("index.html"); if (i) return i; }
    return new Response("離線中，這個檔案尚未快取", { status: 503, headers: { "Content-Type": "text/plain; charset=utf-8" } });
  })());
});
