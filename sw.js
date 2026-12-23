/* sw.js - Offline-Speicher (Service Worker) fuer die installierbare App.
	Muss neben index.html liegen: Ein Service Worker wirkt nur auf seinen eigenen Ordner und alles darunter.
	Beim ersten Besuch (nur ueber https) legt er index.html, data/css/style.css, data/css/manifest.webmanifest,
	die vier Dateien aus data/js, die Symbole und die zwei PDFs aus data/pdf (bei "Time Rule" verlinkt) im Browser ab.
	Die Regelbuecher (data/pdf/RULEBOOK…, zusammen fast 8 MB) fehlen hier absichtlich: Sie werden erst beim Antippen geladen.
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
		// sonst Weiterleitung zur Startseite (unter einer anderen Adresse fände sie ihre Dateien nicht)
		if (url.pathname === scope || url.pathname === scope + "index.html") {
			event.respondWith(caches.match("./", { cacheName: CACHE }).then((r) => r || fetch(req)));
		} else {
			event.respondWith(
				fetch(req).catch(() =>
					caches
						.match(req, { cacheName: CACHE, ignoreSearch: true })
						.then((r) => r || Response.redirect(new URL("./", location.href).href)),
				),
			);
		}
		return;
	}
	event.respondWith(caches.match(req, { cacheName: CACHE, ignoreSearch: true }).then((r) => r || fetch(req)));
});
