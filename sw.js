/* sw.js - Offline-Speicher (Service Worker) fuer die installierbare App.
	Muss neben index.html liegen: Ein Service Worker wirkt nur auf seinen eigenen Ordner und alles darunter.
	Beim ersten Besuch (nur ueber https) legt er index.html, data/css/style.css, data/css/manifest.webmanifest,
	die vier Dateien aus data/js, die Symbole und die zwei PDFs aus data/pdf (bei "Time Rule" verlinkt) im Browser ab.
	Die Regelbuecher (data/pdf/RULEBOOK…, zusammen fast 8 MB) fehlen hier absichtlich: Sie werden erst beim Antippen geladen,
	ohne Internet zeigt nurOnline() (unten) dann einen Hinweis statt der PDF.
	Danach startet die Seite aus diesem Speicher, auch ohne Internet.
	Updates: VERSION berechnet die GitHub Action "Seite aktualisieren" (tools/seite_aktualisieren.py) nach jedem
	Hochladen aus dem Inhalt aller Dateien in FILES. Aendert sich eine Datei, aendert sich diese Datei, der Browser
	laedt beim naechsten Oeffnen die neue Fassung im Hintergrund und zeigt sie ab dem naechsten Start (index.html
	blendet dann "Neue Version geladen" mit einem Knopf zum Neuladen ein). Von Hand: VERSION nicht aendern.
	Beim Oeffnen per Doppelklick (file://) wird er nicht benutzt. */
const VERSION = "5fc233524ebd";
const CACHE = "edison-" + VERSION;
const FILES = [
	"./",
	"data/css/style.css",
	"data/js/cards-en.js",
	"data/js/cards-de.js",
	"data/js/faq-en.js",
	"data/js/faq-de.js",
	"data/css/manifest.webmanifest",
	"data/img/favicon.svg",
	"data/img/favicon-32.png",
	"data/img/apple-touch-icon.png",
	"data/img/icon-192.png",
	"data/pdf/KDE_YuGiOh_Policy1-0_EN.pdf",
	"data/pdf/KDE_YuGiOh_Policy1-0_DE.pdf",
];

self.addEventListener("install", (event) => {
	// "no-cache": beim Server nachfragen, unveraenderte Dateien kommen trotzdem aus dem Browser-Cache (kein doppelter Download)
	event.waitUntil(
		caches
			.open(CACHE)
			.then((cache) => cache.addAll(FILES.map((f) => new Request(f, { cache: "no-cache" }))))
			.then(() => self.skipWaiting()),
	);
});

self.addEventListener("activate", (event) => {
	// alte Fassungen loeschen
	event.waitUntil(
		caches
			.keys()
			.then((keys) =>
				Promise.all(keys.filter((k) => k.startsWith("edison-") && k !== CACHE).map((k) => caches.delete(k))),
			)
			.then(() => self.clients.claim()),
	);
});

self.addEventListener("fetch", (event) => {
	const req = event.request;
	if (req.method !== "GET") return;
	const url = new URL(req.url);
	if (url.origin !== location.origin) return; // fremde Seiten (Links zu Quellen) nicht anfassen
	const scope = new URL("./", location.href).pathname;
	if (req.mode === "navigate") {
		// Startseite (auch index.html, ?… und #…) immer aus dem Speicher; andere Adressen online laden
		// (dort antwortet 404.html), ohne Internet die gespeicherte Datei (z. B. eine PDF aus data/pdf),
		// eine nicht gespeicherte PDF (Regelbuecher) mit Hinweis "nur mit Internet",
		// sonst Weiterleitung zur Startseite (unter einer anderen Adresse fände sie ihre Dateien nicht)
		if (url.pathname === scope || url.pathname === scope + "index.html") {
			event.respondWith(caches.match("./", { cacheName: CACHE }).then((r) => r || fetch(req)));
		} else {
			event.respondWith(
				fetch(req).catch(() =>
					caches
						.match(req, { cacheName: CACHE, ignoreSearch: true })
						.then(
							(r) =>
								r ||
								(/\.pdf$/i.test(url.pathname) ? nurOnline() : Response.redirect(new URL("./", location.href).href)),
						),
				),
			);
		}
		return;
	}
	event.respondWith(caches.match(req, { cacheName: CACHE, ignoreSearch: true }).then((r) => r || fetch(req)));
});

// Hinweisseite, wenn ohne Internet eine PDF geoeffnet wird, die nicht im Offline-Speicher liegt (die Regelbuecher).
// Zweisprachig wie 404.html; der Service Worker kennt die gewaehlte Sprache der Seite nicht.
function nurOnline() {
	const home = new URL("./", location.href).href;
	const html =
		'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
		'<meta name="color-scheme" content="light dark"><title>Nur mit Internet · Only online – Edison-Format</title><style>' +
		":root{--bg:#f6f5f2;--fg:#1d1d1f;--mut:#6b6b70;--card:#fff;--line:#e2e0da;--acc:#8a5a00}" +
		"@media (prefers-color-scheme:dark){:root{--bg:#141416;--fg:#ececef;--mut:#9a9aa2;--card:#1e1e22;--line:#33333a;--acc:#f0b54a}}" +
		"body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;box-sizing:border-box;" +
		"background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}" +
		"main{max-width:460px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px 26px;text-align:center}" +
		"h1{font-size:20px;margin:0 0 4px}p{margin:8px 0}.en{color:var(--mut)}" +
		"a,button{display:inline-block;margin:10px 4px 0;padding:8px 16px;border-radius:999px;border:1px solid var(--acc);" +
		"background:none;color:var(--acc);font:inherit;font-weight:600;text-decoration:none;cursor:pointer}" +
		'</style></head><body><main><h1>Nur mit Internet verfügbar</h1><p class="en" lang="en">Only available online</p>' +
		"<p>Diese PDF liegt nicht im Offline-Speicher der App, weil die Regelbücher dafür zu groß sind. " +
		"Mit Internet öffnet sie sich hier ganz normal.<br>" +
		'<span class="en" lang="en">This PDF is not stored for offline use because the rulebooks are too large. ' +
		"It opens here as usual once you are online.</span></p>" +
		'<button type="button" onclick="location.reload()">Erneut versuchen · Try again</button>' +
		'<a href="' +
		home +
		'">Zur Startseite · Start page</a></main></body></html>';
	return new Response(html, { status: 503, headers: { "Content-Type": "text/html; charset=utf-8" } });
}
