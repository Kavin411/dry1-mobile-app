// Dry1 CRM - service worker (caches only the small app shell; the CRM itself always loads live)
const CACHE = "dry1-shell-v1";
const SHELL = ["./", "index.html", "offline.html", "manifest.json",
               "icons/icon-192.png", "icons/icon-512.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;          // never touch the Streamlit app / Supabase calls

  if (req.mode === "navigate") {                        // open app: network first, offline page if no internet
    e.respondWith(fetch(req).catch(() => caches.match("offline.html")));
    return;
  }
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req)));   // icons etc: cache first
});
