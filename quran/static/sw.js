const CACHE_NAME = "zehnyar-shell-v135";
// The PWA is served at /, while the Android wrapper serves the same files at
// /assets/. Deriving paths from the registration scope keeps one worker valid
// in both hosts.
const APP_ROOT = new URL(self.registration.scope).pathname.replace(/\/$/, "");
const appPath = (path = "/") => `${APP_ROOT}${path}` || "/";
const CORE_ASSETS = [
  appPath("/"),
  appPath("/manifest.webmanifest"),
  appPath("/static/styles.css"),
  appPath("/static/app.js"),
  appPath("/static/community-report.js"),
  appPath("/static/quran-root-search.js"),
  appPath("/static/quranic-corpus-morphology-0.4.txt"),
  appPath("/static/mobile-release.js"),
  appPath("/static/privacy.html"),
  appPath("/static/licenses/CC-BY-SA-4.0.txt"),
  appPath("/static/offline-corpus.json"),
  appPath("/static/offline-framework.json"),
  appPath("/static/offline-topics.json"),
  appPath("/static/concept-lexicon.json"),
  appPath("/static/topic-catalog.json"),
  appPath("/static/research-topic-bank.json"),
  appPath("/static/tafsir-sources.json"),
  appPath("/static/tafsir-catalog.json"),
  appPath("/static/verse-study-annotations.json"),
  appPath("/static/verse-dossiers.json"),
  appPath("/static/scholar-application.json"),
  appPath("/static/story-index.json"),
  appPath("/static/story-dossiers.json"),
  appPath("/static/surah-dossiers.json"),
  appPath("/static/icons/zehnyar-192.png"),
  appPath("/static/icons/zehnyar-512.png")
];

// The verse-study layer is sharded per surah; the manifest lists the shard files.
async function precacheStudyShards(cache) {
  const manifestResponse = await cache.match(appPath("/static/verse-study-annotations.json"));
  const manifest = manifestResponse ? await manifestResponse.json() : {};
  const shards = (manifest.shards || []).map((path) => appPath(`/${path}`));
  if (shards.length) await cache.addAll(shards);
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(CORE_ASSETS).then(() => precacheStudyShards(cache)))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const request = event.request;
  const url = new URL(request.url);
  if (request.method !== "GET" || url.origin !== self.location.origin) return;
  if (url.pathname.startsWith("/api/")) return;

  event.respondWith(
    caches.match(request).then((cached) => {
      if (cached) return cached;
      return fetch(request)
        .then((response) => {
          const copy = response.clone();
          if (response.ok && (url.pathname.startsWith(`${APP_ROOT}/static/`) || request.mode === "navigate")) {
            caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
          }
          return response;
        })
        .catch(() => caches.match(appPath("/")));
    })
  );
});
