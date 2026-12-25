/* sw.js - Offline-Speicher (Service Worker) fuer die installierbare App.
	Muss neben index.html liegen: Ein Service Worker wirkt nur auf seinen eigenen Ordner und alles darunter.
	Beim ersten Besuch (nur ueber https) legt er index.html, data/css/style.css, data/css/manifest.webmanifest,
	die vier Dateien aus data/js, die Symbole und die zwei PDFs aus data/pdf (bei "Time Rule" verlinkt) im Browser ab.
	Die Regelbuecher (REGELBUECHER, zusammen fast 8 MB) fehlen hier absichtlich: Sie werden erst beim Antippen geladen
	und dabei in einem eigenen Speicher (PDFCACHE) abgelegt, der Updates ueberdauert. Ein Regelbuch, das einmal mit Internet
	geoeffnet wurde, oeffnet sich danach auch offline; fuer ein noch nie geoeffnetes zeigt nurOnline() (unten) einen Hinweis.
	Neue PDF in data/pdf: in FILES (immer offline) oder in REGELBUECHER (offline nach dem ersten Oeffnen) eintragen;
	tests/seite.test.mjs prueft, dass jede PDF aus data/pdf in genau einer der beiden Listen steht.
	Danach startet die Seite aus diesem Speicher, auch ohne Internet.
	Updates: VERSION berechnet die GitHub Action "Seite aktualisieren" (tools/seite_aktualisieren.py) nach jedem
	Hochladen aus dem Inhalt aller Dateien in FILES. Aendert sich eine Datei, aendert sich diese Datei, der Browser
	laedt beim naechsten Oeffnen die neue Fassung im Hintergrund und zeigt sie ab dem naechsten Start (index.html
	blendet dann "Neue Version geladen" mit einem Knopf zum Neuladen ein). Von Hand: VERSION nicht aendern.
	Beim Oeffnen per Doppelklick (file://) wird er nicht benutzt. */
<<<<<<< HEAD
<<<<<<< HEAD
const VERSION = "70c5a205c04a";
=======
const VERSION = "cedce8ab8e05";
>>>>>>> parent of d94d6b1 (Neue Fassung für Besucher (sw.js, Stand))
=======
const VERSION = "5b1e03fe5bba";
>>>>>>> parent of 1072d4e (Neue Fassung für Besucher (sw.js, Stand))
const CACHE = "edison-" + VERSION;
const PDFCACHE = "edison-pdf"; // beim Antippen gemerkte Regelbuecher, bleibt bei neuen Fassungen erhalten
const REGELBUECHER = [
	"data/pdf/RULEBOOK7-0_DE.pdf",
	"data/pdf/RULEBOOK7-0_EN.pdf",
	"data/pdf/RULEBOOK7-1_DE.pdf",
	"data/pdf/RULEBOOK7-1_EN.pdf",
];
const pfad = (f) => new URL(f, location.href).pathname;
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
	// alte Fassungen loeschen; von den gemerkten PDFs bleiben nur die, die noch in REGELBUECHER stehen
	// (ein umbenanntes oder entferntes Regelbuch belegte sonst fuer immer Platz)
	const rb = new Set(REGELBUECHER.map(pfad));
	const pdfAufraeumen = () =>
		caches
			.open(PDFCACHE)
			.then((c) =>
				c.keys().then((rs) => Promise.all(rs.filter((r) => !rb.has(new URL(r.url).pathname)).map((r) => c.delete(r)))),
			);
	event.waitUntil(
		caches
			.keys()
			.then((keys) =>
				Promise.all([
					...keys.filter((k) => k.startsWith("edison-") && k !== CACHE && k !== PDFCACHE).map((k) => caches.delete(k)),
					keys.includes(PDFCACHE) ? pdfAufraeumen() : null,
				]),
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
		// (dort antwortet 404.html), ohne Internet die gespeicherte Datei, sonst Weiterleitung zur Startseite
		// (unter einer anderen Adresse fände sie ihre Dateien nicht); die eigenen PDFs (FILES, REGELBUECHER) eigener Zweig
		if (url.pathname === scope || url.pathname === scope + "index.html") {
			event.respondWith(caches.match("./", { cacheName: CACHE }).then((r) => r || fetch(req)));
		} else if (
			REGELBUECHER.some((f) => pfad(f) === url.pathname) ||
			FILES.some((f) => f.endsWith(".pdf") && pfad(f) === url.pathname)
		) {
			// eigene PDF: frisch laden, ein Regelbuch dabei fuer spaeter merken (die PDFs aus FILES liegen schon in
			// CACHE); ohne Internet die gespeicherte Fassung, sonst der Hinweis. Andere Adressen in data/pdf (Tippfehler)
			// behandelt der naechste Zweig wie jede unbekannte Adresse.
			const vorab = FILES.some((f) => pfad(f) === url.pathname);
			event.respondWith(
				fetch(req)
					.then((r) => {
						if (r.status === 200 && !vorab) {
							const kopie = r.clone();
							event.waitUntil(caches.open(PDFCACHE).then((c) => c.put(url.pathname, kopie)));
						}
						return r;
					})
					.catch(() =>
						caches.match(url.pathname, { cacheName: vorab ? CACHE : PDFCACHE }).then((r) => r || nurOnline()),
					),
			);
		} else {
			// ohne Internet: ein geteilter Kartenlink (Vorschauseite k/<name>/) zur Karte auf der Startseite ("#k/<name>",
			// index.html sucht die Karte dazu), jede andere Adresse zur Startseite
			const k = /^k\/([a-z0-9-]+)\/?(?:index\.html)?$/.exec(
				url.pathname.startsWith(scope) ? url.pathname.slice(scope.length) : "",
			);
			const ziel = new URL(k ? "./#k/" + k[1] : "./", location.href).href;
			event.respondWith(
				fetch(req).catch(() =>
					caches.match(req, { cacheName: CACHE, ignoreSearch: true }).then((r) => r || Response.redirect(ziel)),
				),
			);
		}
		return;
	}
	// alle anderen Dateien zuerst aus dem Speicher; ohne Internet notfalls ein gemerktes Regelbuch
	// (falls ein PDF-Anzeiger die Datei noch einmal nachlädt)
	event.respondWith(
		caches
			.match(req, { cacheName: CACHE, ignoreSearch: true })
			.then(
				(r) =>
					r ||
					fetch(req).catch(() =>
						caches.match(req, { cacheName: PDFCACHE, ignoreSearch: true }).then((p) => p || Response.error()),
					),
			),
	);
});

// Hinweisseite, wenn ohne Internet eine PDF (ein Regelbuch) geoeffnet wird, die noch nie mit Internet geoeffnet wurde.
// Zweisprachig wie 404.html; der Service Worker kennt die gewaehlte Sprache der Seite nicht.
function nurOnline() {
	const home = new URL("./", location.href).href;
	const html =
		'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
		'<meta name="color-scheme" content="light dark"><title>Nur mit Internet · Only online – Edison-Format</title>' +
		// Hell/Dunkel wie auf der Seite gewählt (Schalter im Kopf, localStorage "edTheme"), sonst wie das Gerät
		'<script>try{var t=localStorage.getItem("edTheme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t}catch(e){}</script><style>' +
		":root{--bg:#f6f5f2;--fg:#1d1d1f;--mut:#6b6b70;--card:#fff;--line:#e2e0da;--acc:#8a5a00;color-scheme:light}" +
		"@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#141416;--fg:#ececef;--mut:#9a9aa2;--card:#1e1e22;--line:#33333a;--acc:#f0b54a;color-scheme:dark}}" +
		":root[data-theme=dark]{--bg:#141416;--fg:#ececef;--mut:#9a9aa2;--card:#1e1e22;--line:#33333a;--acc:#f0b54a;color-scheme:dark}" +
		"body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px;box-sizing:border-box;" +
		"background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}" +
		"main{max-width:460px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px 26px;text-align:center}" +
		"h1{font-size:20px;margin:0 0 4px}p{margin:8px 0}.en{color:var(--mut)}" +
		"a,button{display:inline-block;margin:10px 4px 0;padding:8px 16px;border-radius:999px;border:1px solid var(--acc);" +
		"background:none;color:var(--acc);font:inherit;font-weight:600;text-decoration:none;cursor:pointer}" +
		'</style></head><body><main><h1>Nur mit Internet verfügbar</h1><p class="en" lang="en">Only available online</p>' +
		"<p>Dieses Regelbuch ist noch nicht offline gespeichert. Öffne es einmal mit Internet, " +
		"danach ist es auch ohne Internet verfügbar.<br>" +
		'<span class="en" lang="en">This rulebook is not saved for offline use yet. Open it once while online, ' +
		"after that it is available offline too.</span></p>" +
		'<button type="button" onclick="location.reload()">Erneut versuchen · Try again</button>' +
		'<a href="' +
		home +
		'">Zur Startseite · Start page</a></main></body></html>';
	return new Response(html, { status: 503, headers: { "Content-Type": "text/html; charset=utf-8" } });
}
