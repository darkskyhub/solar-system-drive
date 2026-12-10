const CACHE = "solar-system-drive-v20261210a";
const CACHE_PREFIX = "solar-system-drive-"; // only ever touch this app's own caches

async function matchOwn(request, options) {
  const cache = await caches.open(CACHE);
  return cache.match(request, options);
}

const SHELL = [
  "",
  "index.html",
  "scenic",
  "journey",
  "journey/pluto",
  "journey/neptune",
  "journey/uranus",
  "journey/saturn",
  "journey/jupiter",
  "journey/mars",
  "journey/earth",
  "journey/venus",
  "journey/mercury",
  "journey/sun",
  "objects",
  "objects/saturn-binnaway-road",
  "objects/saturn-newell-north",
  "objects/saturn-newell-south",
  "objects/jupiter-timor-road",
  "objects/mars-timor-road",
  "objects/earth-observatory-road",
  "objects/venus-observatory-road",
  "objects/mercury-observatory-road",
  "objects/sun-siding-spring",
  "objects/pluto-merriwa",
  "objects/pluto-bellata",
  "objects/pluto-dubbo",
  "objects/pluto-birriwa-gulgong",
  "objects/pluto-tamworth-westdale",
  "objects/neptune-dunedoo",
  "objects/neptune-gunnedah",
  "objects/neptune-bellata",
  "objects/neptune-gilgandra",
  "objects/neptune-gulgong",
  "objects/uranus-coolah",
  "objects/uranus-nombi",
  "objects/uranus-wee-waa",
  "objects/uranus-tooraweenah",
  "objects/uranus-ulan",
  "objects/photos/thumbs/pluto-dubbo.svg",
  "objects/photos/thumbs/neptune-gunnedah.svg",
  "objects/photos/thumbs/saturn-newell-north.svg",
  "objects/photos/thumbs/jupiter-timor-road.svg",
  "objects/photos/thumbs/mars-timor-road.svg",
  "objects/photos/thumbs/earth-observatory-road.svg",
  "objects/photos/thumbs/venus-observatory-road.svg",
  "objects/photos/thumbs/mercury-observatory-road.svg",
  "objects/photos/thumbs/sun-siding-spring.svg",
  "objects/photos/thumbs/uranus-coolah.svg",
  "park",
  "country",
  "tips",
];

const STATIC_FILES = [
  "manifest.webmanifest",
  "install-app.js",
  "favicon.svg",
  "favicon-32.png",
  "apple-touch-icon.png",
  "icon-192.png",
  "icon-512.png",
  "icon-maskable-512.png",
  "offline.html",
  "solar-system-drive-guide.pdf",
  "fonts/JTUSjIg69CK48gW7PXoo9Wlhyw.woff2",
  "fonts/JTUSjIg69CK48gW7PXoo9Wdhyzbi.woff2",
  "fonts/_Xms-HUzqDCFdgfMm4S9DQ.woff2",
  "fonts/_Xms-HUzqDCFdgfMm4q9DbZs.woff2",
  "fonts/_Xm9-HUzqDCFdgfMm4GnA4aZFrUvtOK3A7Yd-EI85A.woff2",
  "fonts/_Xm9-HUzqDCFdgfMm4GnA4aZFrUvtOK3A7Yd-Ew85FTy.woff2",
  "images/dsh-coin.jpg",
  "images/landscape.jpg",
  "images/cover.jpg",
  "images/aat-sunrise.png",
  "images/aat-day.jpg",
  "images/aat-night.png",
  "images/aat-guests.png",
  "objects/photos/pluto-dubbo.svg",
  "objects/photos/neptune-gunnedah.svg",
  "objects/photos/uranus-coolah.svg",
  "objects/photos/saturn-newell-north.svg",
  "objects/photos/jupiter-timor-road.svg",
  "objects/photos/mars-timor-road.svg",
  "objects/photos/earth-observatory-road.svg",
  "objects/photos/venus-observatory-road.svg",
  "objects/photos/mercury-observatory-road.svg",
  "objects/photos/sun-siding-spring.svg",
];

function scopeUrl() {
  return new URL(self.registration.scope);
}

function scopePath() {
  const path = scopeUrl().pathname;
  return path.endsWith("/") ? path : `${path}/`;
}

function abs(path) {
  return new URL(path, scopeUrl()).href;
}

function resolveRef(raw, baseHref) {
  if (raw.startsWith("http://") || raw.startsWith("https://") || raw.startsWith("/")) {
    return new URL(raw, self.location.origin);
  }
  if (raw.startsWith("assets/")) return new URL(raw, scopeUrl());
  return new URL(raw, baseHref);
}

function inScope(url) {
  return url.origin === self.location.origin && url.pathname.startsWith(scopePath());
}

function logMiss(url, detail) {
  console.warn("[solar-system-drive] cache miss", url, detail ?? "");
}

async function harvest(cache, text, baseHref) {
  const found = new Set();
  const attr = /(?:src|href)=["']([^"']+)["']/g;
  const cssUrl = /url\(\s*(['"]?)([^'")]+)\1\s*\)/g;
  const quoted = /["'`]([^"'`]+\.(?:js|css|woff2))["'`]/g;
  let match;
  while ((match = attr.exec(text))) found.add(match[1]);
  while ((match = cssUrl.exec(text))) found.add(match[2]);
  while ((match = quoted.exec(text))) found.add(match[1]);
  const urls = [];
  for (const raw of found) {
    if (!raw || raw.startsWith("data:") || raw.startsWith("blob:") || raw.startsWith("#")) continue;
    if (raw.includes("node_modules") || raw.includes("${")) continue;
    try {
      const url = resolveRef(raw, baseHref);
      if (!inScope(url)) continue;
      if (url.pathname.endsWith("/sw.js")) continue;
      urls.push(url.href);
    } catch {
      /* ignore bad urls */
    }
  }
  await Promise.all(urls.map((url) => putSafe(cache, url, true)));
}

const seen = new Set();

async function putSafe(cache, requestUrl, follow) {
  if (seen.has(requestUrl)) return false;
  seen.add(requestUrl);
  try {
    const res = await fetch(requestUrl, { cache: "no-cache", redirect: "follow" });
    const type = res.headers.get("content-type") || "";
    if (res.ok) {
      try {
        await cache.put(requestUrl, res.clone());
      } catch (err) {
        console.warn("[solar-system-drive] cache put skipped", requestUrl, err);
      }
      if (
        follow &&
        (type.includes("text/html") ||
          type.includes("text/css") ||
          type.includes("javascript") ||
          requestUrl.endsWith(".js") ||
          requestUrl.endsWith(".css"))
      ) {
        await harvest(cache, await res.text(), requestUrl);
      }
      return true;
    }
    logMiss(requestUrl, res.status);
  } catch (error) {
    logMiss(requestUrl, error);
  }
  return false;
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(CACHE);
      const paths = [];
      for (const path of SHELL) {
        paths.push(abs(path));
        if (path && !path.endsWith("/")) {
          paths.push(abs(`${path}/`));
          paths.push(abs(`${path}/index.html`));
        }
      }
      await Promise.all(paths.map((url) => putSafe(cache, url, true)));
      await Promise.all(STATIC_FILES.map((path) => putSafe(cache, abs(path), true)));
    })(),
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(keys.filter((key) => key.startsWith(CACHE_PREFIX) && key !== CACHE).map((key) => caches.delete(key)));
      await self.clients.claim();
    })(),
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (!inScope(url)) return;
  if (url.pathname.includes("/api/") || url.pathname.includes("/_serverFn")) return;

  // Do not intercept page navigations. Let the browser handle redirects
  // (GitHub Pages trailing-slash 301s) so the installed app does not fail.
  const isNavigate = req.mode === "navigate" || req.destination === "document";
  if (isNavigate) {
    // Network first so redirects and fresh pages work as before; fall back to the cached page when offline.
    event.respondWith(navigateWithFallback(req));
    return;
  }

  event.respondWith(cacheFirst(req));
});

async function navigateWithFallback(req) {
  try {
    return await fetch(req);
  } catch (error) {
    const path = new URL(req.url).pathname;
    const withSlash = path.endsWith("/") ? path : `${path}/`;
    const cached =
      (await matchOwn(req, { ignoreSearch: true })) ||
      (await matchOwn(new URL(withSlash, self.location.origin).href, { ignoreSearch: true })) ||
      (await matchOwn(abs("offline.html")));
    return cached || Response.error();
  }
}

async function cacheFirst(req) {
  const cached = await matchOwn(req, { ignoreSearch: true });
  if (cached) return cached;
  try {
    const res = await fetch(req);
    if (res.ok) {
      try {
        const cache = await caches.open(CACHE);
        await cache.put(req, res.clone());
      } catch (err) {
        console.warn("[solar-system-drive] cache put skipped", req.url, err);
      }
    }
    return res;
  } catch (error) {
    logMiss(req.url, error);
    return new Response("", { status: 503, statusText: "Offline" });
  }
}
