// Kurztest der Seite im Browser (läuft in der GitHub Action "Seite testen", lokal siehe README, Abschnitt Entwicklung).
// Startet einen kleinen Webserver für den Hauptordner und prüft mit Chrome: Kartenliste und Suche, Kartendetails,
// FAQ und Regeln (werden nach der Liste geladen), Sprachwahl, GitHub-Knöpfe in der Fußzeile, keine Skriptfehler,
// und dass das Notfall-Ladefenster gewählte Dateien nur als Daten liest und nie als Code ausführt.
// Aufruf im Hauptordner:
//   npm install --no-save --prefix tests playwright-core@1.66.1
//   node --test tests/seite.test.mjs
// Browser: installiertes Google Chrome; anderer Pfad über die Umgebungsvariable CHROME_PATH.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:http";
import { readFile, access, readdir, mkdtemp, rm, mkdir, copyFile, writeFile } from "node:fs/promises";
import { spawnSync } from "node:child_process";
import { tmpdir } from "node:os";
import { join, normalize, extname, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright-core";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const TYP = {
	".html": "text/html; charset=utf-8",
	".js": "text/javascript; charset=utf-8",
	".css": "text/css; charset=utf-8",
	".json": "application/json",
	".webmanifest": "application/manifest+json",
	".svg": "image/svg+xml",
	".png": "image/png",
	".pdf": "application/pdf",
};
let server, browser, BASE;

before(async () => {
	server = createServer(async (req, res) => {
		const p = decodeURIComponent(new URL(req.url, "http://x").pathname);
		// Probe-"Duellseite" für den Test "Eingebettet": bettet die Adresse aus ?src= in einen Rahmen (iframe) ein
		if (p === "/__einbett.html") {
			const src = (new URL(req.url, "http://x").searchParams.get("src") || "").replace(
				/[&"<>]/g,
				(c) => "&#" + c.charCodeAt(0) + ";",
			);
			return res.writeHead(200, { "content-type": TYP[".html"] }).end(
				'<!doctype html><link rel="icon" href="data:,"><iframe id="f" style="width:380px;height:700px;border:0" src="' +
					src +
					// Nachrichten aus dem Rahmen sammeln (z. B. „schließen“ vom × bei ?close=1)
					'"></iframe><script>window.got = []; addEventListener("message", (e) => got.push(e.data));</script>',
			);
		}
		const f = normalize(join(ROOT, p.endsWith("/") ? p + "index.html" : p));
		if (!f.startsWith(ROOT)) return res.writeHead(403).end();
		try {
			const body = await readFile(f);
			res.writeHead(200, { "content-type": TYP[extname(f)] || "application/octet-stream" }).end(body);
		} catch {
			res.writeHead(404).end("nicht gefunden");
		}
	});
	await new Promise((ok) => server.listen(0, "127.0.0.1", ok));
	BASE = "http://127.0.0.1:" + server.address().port + "/";
	browser = await chromium.launch(
		process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : { channel: "chrome" },
	);
});

after(async () => {
	await browser?.close();
	server?.close();
});

// Neue Seite ohne Service Worker; sammelt Skriptfehler (404 nur, wenn erlaubt)
async function seite(t, { breite = 390, ohne = null } = {}) {
	const ctx = await browser.newContext({ viewport: { width: breite, height: 800 }, serviceWorkers: "block" });
	t.after(() => ctx.close());
	const pg = await ctx.newPage();
	const fehler = [];
	pg.on("pageerror", (e) => fehler.push(e.message));
	pg.on("console", (m) => {
		if (m.type() === "error" && !(ohne && /404|Failed to load/.test(m.text()))) fehler.push(m.text());
	});
	if (ohne) await pg.route(ohne, (r) => r.fulfill({ status: 404, body: "fehlt" }));
	return { pg, fehler };
}

const bereit = (pg) => pg.waitForFunction(() => window.edStarted && window.edFaqOk === true, null, { timeout: 30000 });

test("Kartenliste, Suche und Kartendetails", async (t) => {
	const { pg, fehler } = await seite(t);
	await pg.goto(BASE);
	await bereit(pg);
	const alle = Number((await pg.textContent("#count")).replace(/\D/g, ""));
	assert.ok(alle > 3000, "Kartenzahl: " + alle);
	await pg.fill("#q", "Spirit Reaper");
	await pg.waitForFunction(() => /^1 /.test(document.getElementById("count").textContent));
	await pg.click("#list details summary");
	await pg.waitForSelector("#list details[open] .meta .fset");
	assert.match(await pg.textContent("#list details[open] .meta .fset"), /PGD-076/);
	assert.equal(await pg.locator("#list details[open] details.pe").count(), 1, "Text vor der Errata fehlt");
	await pg.fill("#q", "Geister-Sensenmann");
	await pg.waitForFunction(() => /^1 /.test(document.getElementById("count").textContent));
	assert.deepEqual(fehler, []);
});

test("Kartennamen im Plural in Karten-Rulings verlinken", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE + "#3-Hump%20Lacooda");
	await bereit(pg);
	await pg.waitForSelector("#list details[open] .sec.com");
	const links = (lang) =>
		pg.$$eval(`#list details[open] .sec.com [lang="${lang}"] a.x`, (as) =>
			as.map((a) => a.dataset.n + "=" + a.textContent),
		);
	assert.ok((await links("en")).includes("3-Hump Lacooda=3-Hump Lacoodas"));
	assert.ok((await links("de")).includes("3-Hump Lacooda=3-Höcker-Lacoodas"));
	assert.deepEqual(fehler, []);
});

test("FAQ, Regeln und Legale Sets", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE + "#faq");
	await bereit(pg);
	await pg.waitForSelector("#flist .fitem");
	assert.ok((await pg.locator("#flist .fitem").count()) > 0);
	// Legale Sets sind seit 24.12.2026 ein Abschnitt von „Kartenkürzel & Sets“: 1 Kürzel-Tabelle + 5 Set-Tabellen
	await pg.goto(BASE + "#rules/legal-sets");
	await pg.waitForFunction(() => document.querySelectorAll("#rbody table").length >= 6);
	assert.equal(await pg.evaluate(() => location.hash), "#rules/card-abbreviations");
	assert.match(await pg.textContent("#rbody h2"), /Kartenkürzel & Sets|Card Abbreviations & Sets/);
	// alte Themen-Links auch beim ersten Öffnen der Seite (nicht nur innerhalb der Seite) ans neue Ziel
	for (const [alt, neu] of [
		["legal-sets", "#rules/card-abbreviations"],
		["0-atk-monsters", "#rules/battle-phase"],
		["ryko", "#" + encodeURIComponent("Ryko, Lightsworn Hunter")],
	]) {
		const { pg: p2, fehler: f2 } = await seite(t, { breite: 1280 });
		await p2.goto(BASE + "#rules/" + alt);
		await bereit(p2);
		await p2.waitForFunction((n) => location.hash === n, neu);
		if (alt === "ryko") await p2.waitForSelector("#list details[open] .meta");
		else assert.doesNotMatch(await p2.textContent("#rbody h2"), /Edison-Regeln|Edison Rules/, alt);
		assert.deepEqual(f2, [], alt);
	}
	assert.ok((await pg.locator("#rnav a").count()) > 20, "Regelmenü zu kurz");
	assert.deepEqual(fehler, []);
});

test("Sprachwahl DE, EN, DE+EN", async (t) => {
	const { pg, fehler } = await seite(t);
	await pg.goto(BASE);
	await bereit(pg);
	const tab = () => pg.textContent('#tabs button[data-v="cards"]');
	await pg.click('#glang button[data-g="en"]');
	assert.match(await tab(), /Search/);
	assert.doesNotMatch(await tab(), /Suche/);
	assert.match(await pg.textContent("#count"), /cards/);
	await pg.click('#glang button[data-g="de"]');
	assert.match(await tab(), /Suche/);
	assert.doesNotMatch(await tab(), /Search/);
	assert.match(await pg.textContent("#count"), /Karten/);
	await pg.click('#glang button[data-g="both"]');
	assert.match(await tab(), /Suche.*Search/);
	assert.deepEqual(fehler, []);
});

test("Direktlink, Tastatur-Fokus, Abschnitte-Gruppe, Prüf-Symbol", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	// Direktlink auf eine Karte ohne Rulings (nicht erlaubt): wird trotz Filter gezeigt und geöffnet, Filter bleibt an
	await pg.goto(BASE + "#Meteo%20the%20Matchless");
	await bereit(pg);
	await pg.waitForSelector("#list details[open]");
	assert.match(await pg.textContent("#list details[open] summary"), /Meteo the Matchless/);
	assert.equal(await pg.isChecked("#onlyR"), true);
	// "Abschnitte:" ist eine Gruppe: Klick auf das Wort ändert die Ansicht nicht
	await pg.click("#optT");
	await pg.click('#lay button[data-l="side"]');
	await pg.click("#layLbl");
	assert.equal(await pg.evaluate(() => document.body.classList.contains("side")), true);
	await pg.click('#lay button[data-l="stack"]');
	// Kartenlink in der FAQ per Tastatur: Fokus landet auf der geöffneten Karte, nicht in der Fußzeile
	await pg.click('#tabs button[data-v="faq"]');
	await pg.waitForSelector("#flist a.x");
	await pg.focus("#flist a.x");
	await pg.keyboard.press("Enter");
	await pg.waitForFunction(() => document.activeElement && document.activeElement.closest("#list details[open]"));
	// Prüf-Symbol antippen blendet die Erklärung ein
	await pg.click('#tabs button[data-v="faq"]');
	await pg.click("#flist .vb");
	assert.equal(await pg.getAttribute("#flist .vb", "aria-expanded"), "true");
	assert.ok((await pg.textContent("#flist .vbx")).length > 20);
	// Kartenfilter: Enter übernimmt den ersten Vorschlag
	await pg.fill("#fcq", "Sangan");
	await pg.press("#fcq", "Enter");
	assert.match(await pg.textContent("#fsel"), /Sangan/);
	assert.deepEqual(fehler, []);
});

test("Verbindungsabbruch: Erneut versuchen statt Dateiauswahl-Hinweis", async (t) => {
	const { pg, fehler } = await seite(t, { ohne: "**/data/js/cards-en.js" });
	await pg.goto(BASE);
	await pg.waitForSelector("#loadbox:not([hidden])");
	assert.equal(await pg.isVisible("#lbRe"), true);
	assert.equal(await pg.isVisible("#lbP"), false);
	assert.match(await pg.textContent("#lbH"), /nicht geladen|could not be loaded/);
	assert.deepEqual(fehler, []);
});

test("Fokus nicht unter dem Kopf, Ansagen für Bildschirmleser, Regel-Menü", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE);
	await bereit(pg);
	// Rückwärts mit Shift+Tab: die fokussierte Karte bleibt unter dem festen Kopf sichtbar
	await pg.evaluate(() => {
		const s = document.querySelectorAll("#list details > summary")[30];
		s.focus();
		window.scrollTo(0, s.getBoundingClientRect().top + scrollY - 400);
	});
	for (let i = 0; i < 15; i++) {
		await pg.keyboard.press("Shift+Tab");
		const r = await pg.evaluate(() => {
			const e = document.activeElement;
			if (!e.closest("#list")) return null;
			return [e.getBoundingClientRect().top, document.querySelector("header").getBoundingClientRect().bottom];
		});
		if (r) assert.ok(r[0] >= r[1] - 1, `Fokus unter dem Kopf: Karte oben bei ${r[0]} px, Kopf bis ${r[1]} px`);
	}
	// Trefferzahlen sind Statusmeldungen, der Sprachumschalter ist eine benannte Gruppe
	assert.equal(await pg.getAttribute("#count", "role"), "status");
	assert.equal(await pg.$eval("#fcount", (e) => e.closest("[role=status]") !== null), true);
	assert.equal(await pg.getAttribute("#glang", "role"), "group");
	assert.match(await pg.getAttribute("#glang", "aria-label"), /Sprache/);
	// Regel-Menü am Handy meldet, ob es offen ist
	await pg.setViewportSize({ width: 390, height: 800 });
	await pg.click('#tabs button[data-v="rules"]');
	const rnt = "#rnav .rnt";
	assert.equal(await pg.getAttribute(rnt, "aria-expanded"), "false");
	await pg.click(rnt);
	assert.equal(await pg.getAttribute(rnt, "aria-expanded"), "true");
	await pg.click('#rnav a[data-r="priority"]');
	assert.equal(await pg.getAttribute(rnt, "aria-expanded"), "false");
	assert.deepEqual(fehler, []);
});

test("Kartenlink trotz FAQ-Thema-Filter, Quell-Links älterer Regelthemen", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE);
	await bereit(pg);
	// FAQ-Thema "Damage Step" gefiltert, dann Kartenlink auf eine Karte aus der gefilterten Liste
	await pg.click("#optT");
	await pg.selectOption("#topic", "damage-step");
	await pg.click('#tabs button[data-v="faq"]');
	// Green Gadget steht in der gefilterten Liste, hat aber selbst keine Damage-Step-FAQ; bis dahin weiterblättern
	const link = '#flist a.x[data-n="Green Gadget"]';
	await pg.waitForSelector("#flist a.x");
	while (!(await pg.$(link)) && (await pg.isVisible("#fmore2"))) await pg.click("#fmore2");
	await pg.click(link);
	await pg.waitForSelector("#list details[open]");
	assert.match(await pg.textContent("#list details[open] summary"), /Green Gadget/);
	assert.equal(await pg.inputValue("#topic"), "");
	// Passt die Karte zum Thema, bleibt der Filter
	await pg.selectOption("#topic", "damage-step");
	await pg.click('#tabs button[data-v="faq"]');
	await pg.click('#flist a.x[data-n="Honest"]');
	await pg.waitForSelector("#list details[open]");
	assert.equal(await pg.inputValue("#topic"), "damage-step");
	// Priorität: der Hinweis im Abschnitt „Schritt für Schritt“ führt zur Quelle auf edisonformat.net, nicht auf das
	// Thema selbst; „Quelle“ oben zeigt auf edisonformat.com (Hauptteil)
	await pg.click('#tabs button[data-v="rules"]');
	await pg.click('#rnav a[data-r="priority"]');
	const ziele = await pg.$$eval("#rbody em a", (as) => as.map((a) => a.getAttribute("href")));
	assert.ok(ziele.length >= 1, "Quell-Link im Hinweis fehlt");
	for (const z of ziele) assert.equal(z, "https://edisonformat.net/rules/compendium/Priority");
	assert.equal(
		await pg.getAttribute('#rbody .rmeta a[href^="https:"]', "href"),
		"https://www.edisonformat.com/priority.html",
	);
	assert.deepEqual(fehler, []);
});

test("Quellenverweise [REF], Quell-Links, Anführungszeichen, Leerzeichen, Direktlink Allgemeine FAQ", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE + "#General%20FAQ%20(no%20specific%20card)");
	await bereit(pg);
	// Die Gruppe "Allgemeine FAQ" entsteht erst mit der FAQ, der Direktlink klappt sie trotzdem auf
	await pg.waitForSelector("#list details[open] .sec.faq");
	// Jeder Quellenverweis aus edisonformat.com ([REF], [REF1, REF2], HERE/HIER) ist ein Link (auch http- und /home/-Ziele
	// der Quelle); "[REF needed …]" steht so in der Quelle
	const nackt = await pg.evaluate(() => {
		const ohne = (s) => String(s || "").replace(/<a\b[^>]*>[\s\S]*?<\/a>/g, "");
		const re = /\bREF\d*(?=[\],])|\bHERE\b|\bHIER\b/;
		return window.EDCARDS.filter((e) => e.page && (re.test(ohne(e.page.r)) || re.test(ohne(e.page.rDe)))).map(
			(e) => e.name,
		);
	});
	assert.deepEqual(nackt, [], "Quellenverweis ohne Link");
	const karte = async (n) => {
		await pg.fill("#q", n);
		await pg.waitForFunction((n) => document.querySelector("#list summary .en")?.textContent === n, n);
		await pg.click("#list details summary");
		await pg.waitForSelector("#list details[open] .sec.com");
	};
	// Quelle der Karte = ihre Ruling-Seite(n) auf edisonformat.com, bei Errata auch deren Seite
	const R = "https://www.edisonformat.com/rulings/";
	for (const [n, ziel] of [
		["Tragoedia", [R + "individual-card-rulings-s-t"]],
		["Muko", [R + "individual-rulings-l-o"]], // steht dort unter dem alten Namen "Null and Void"
		["Darklord Nurse Reficule", [R + "individual-rulings-d-e", R + "individual-rulings-l-o"]],
		["Des Dendle", [R + "individual-rulings-d-e"]], // nur Kartentext
		["Sangan", [R + "individual-card-rulings-s-t", R + "relevant-errata"]],
		["Ancient Fairy Dragon", [R + "individual-rulings-a-c", "https://www.edisonformat.com/functional-errata.html"]],
	]) {
		await karte(n);
		assert.deepEqual(await pg.$$eval("#list details[open] .sec.com > .src a", (l) => l.map((a) => a.href)), ziel, n);
		await pg.click("#list details[open] summary");
	}
	await karte("Tragoedia");
	assert.ok(
		(await pg.$$("#list details[open] .sec.com .bx a[href*='duelistgroundz.com']")).length > 0,
		"REF-Link fehlt",
	);
	// PSCT und .net-Rulings: keine mehrfachen Leerzeichen mitten in der Zeile (beide mit white-space: pre-wrap)
	for (const n of ["Blackwing - Shura the Blue Flame", "Evil HERO Dark Gaia"]) {
		await pg.click("#list details[open] summary");
		await karte(n);
		const txt = await pg.$$eval("#list details[open] .sec.net :is(pre.ps, .nr)", (l) =>
			l.map((e) => e.textContent).join("\n"),
		);
		assert.doesNotMatch(txt, /\S {2,}\S/, n);
	}
	// Englisch: schließendes Anführungszeichen ”
	await pg.click('#glang button[data-g="en"]');
	await pg.click('#tabs button[data-v="rules"]');
	await pg.click('#rnav a[data-r="gemini-monsters"]');
	assert.match(await pg.textContent("#rbody .rmeta .rt"), /^FAQs on “Gemini” \(\d+\)$/);
	// Regelthemen aus edisonrulings.org: "Source" führt auf das Rule Compendium, nicht auf eine Rohdatei
	for (const id of ["atk-def-modifiers", "changing-control", "summon-negate", "does-this-card-target"]) {
		await pg.click(`#rnav a[data-r="${id}"]`);
		assert.equal(await pg.getAttribute("#rbody .rmeta > a", "href"), "https://edisonrulings.org/rules/compendium", id);
	}
	assert.deepEqual(fehler, []);
});

test("Direktlink, solange die FAQ noch lädt: mit Ruling-Text-Suche und nach einem neuen Kartenlink", async (t) => {
	// FAQ kommt verzögert: die Gruppe "Allgemeine FAQ" gibt es erst danach
	const langsam = async (pg) =>
		pg.route("**/data/js/faq-en.js", async (r) => {
			await new Promise((ok) => setTimeout(ok, 1500));
			await r.continue();
		});
	// 1. Haken "Auch im Ruling-Text suchen" vor dem Laden: die Gruppe klappt trotzdem auf
	{
		const { pg, fehler } = await seite(t, { breite: 1280 });
		await langsam(pg);
		await pg.goto(BASE + "#General%20FAQ%20(no%20specific%20card)", { waitUntil: "commit" });
		await pg.waitForFunction(() => window.edStarted);
		assert.equal(await pg.evaluate(() => window.edFaqOk), undefined, "FAQ war schon da");
		await pg.evaluate(() => {
			const f = document.getElementById("full");
			f.checked = true;
			f.dispatchEvent(new Event("change"));
		});
		await bereit(pg);
		await pg.waitForSelector("#list details[open] .sec.faq");
		assert.deepEqual(fehler, []);
	}
	// 2. vor dem Laden zu einer Karte gesprungen und sie zugeklappt: bleibt nach dem Laden zu
	{
		const { pg, fehler } = await seite(t, { breite: 1280 });
		await langsam(pg);
		await pg.goto(BASE + "#General%20FAQ%20(no%20specific%20card)", { waitUntil: "commit" });
		await pg.waitForFunction(() => window.edStarted);
		await pg.evaluate(() => (location.hash = "Sangan"));
		await pg.waitForSelector("#list details[open]");
		await pg.click("#list details[open] summary");
		await bereit(pg);
		await pg.waitForTimeout(300);
		assert.equal(await pg.$$eval("#list details[open]", (l) => l.length), 0, "Karte ging wieder auf");
		assert.deepEqual(fehler, []);
	}
});

test("Ohne Internet: Regelbuch nach dem ersten Öffnen offline, sonst ein Hinweis statt der Startseite", async (t) => {
	const ctx = await browser.newContext({ viewport: { width: 390, height: 800 }, acceptDownloads: true });
	t.after(() => ctx.close());
	// Skriptfehler aller Tabs (einziger Test mit Service Worker); fehlgeschlagene Ladevorgänge ohne Internet sind erwartet
	const fehler = [];
	ctx.on("weberror", (e) => fehler.push(e.error().message));
	ctx.on("console", (m) => {
		if (m.type() === "error" && !/Failed to load resource|net::ERR_/.test(m.text())) fehler.push(m.text());
	});
	const pg = await ctx.newPage();
	await pg.goto(BASE);
	await bereit(pg);
	await pg.waitForFunction(() => navigator.serviceWorker.controller, null, { timeout: 30000 });
	// Öffnet eine PDF in einem neuen Tab; ohne Bildschirm lädt Chrome sie herunter statt sie anzuzeigen
	const pdf = async (datei) => {
		const p = await ctx.newPage();
		try {
			const r = await p.goto(BASE + "data/pdf/" + datei);
			if (/application\/pdf/.test(r.headers()["content-type"] || "")) return "PDF";
			return "Seite: " + (await p.textContent("h1")) + " " + new URL(p.url()).pathname;
		} catch (e) {
			if (/Download is starting/.test(e.message)) return "PDF";
			throw e;
		} finally {
			await p.close();
		}
	};
	// einmal mit Internet öffnen: das Regelbuch wird für später gemerkt
	assert.equal(await pdf("RULEBOOK7-1_EN.pdf"), "PDF");
	let gemerkt = false;
	for (let i = 0; i < 50 && !gemerkt; i++) {
		gemerkt = await pg.evaluate(
			async () => !!(await caches.match("/data/pdf/RULEBOOK7-1_EN.pdf", { cacheName: "edison-pdf" })),
		);
		if (!gemerkt) await pg.waitForTimeout(200);
	}
	assert.ok(gemerkt, "Regelbuch wurde beim Öffnen nicht für offline gemerkt");
	await ctx.setOffline(true);
	assert.equal(await pdf("RULEBOOK7-1_EN.pdf"), "PDF");
	assert.equal(await pdf("KDE_YuGiOh_Policy1-0_DE.pdf"), "PDF");
	// nie geöffnetes Regelbuch: Hinweis, die Adresse bleibt
	assert.match(
		await pdf("RULEBOOK7-0_DE.pdf"),
		/^Seite: Nur mit Internet verfügbar .*\/data\/pdf\/RULEBOOK7-0_DE\.pdf$/,
	);
	// eine falsche Adresse führt ohne Internet weiter zur Startseite, auch ein Tippfehler in data/pdf
	for (const falsch of ["gibt/es/nicht", "data/pdf/RULEBOOK7-9_DE.pdf"]) {
		const p2 = await ctx.newPage();
		await p2.goto(BASE + falsch);
		await p2.waitForSelector("#tabs");
		assert.equal(new URL(p2.url()).pathname, "/", falsch);
		await p2.close();
	}
	assert.deepEqual(fehler, []);
});

test("Regelthema Time Rule: DE, EN, DE+EN, Menü A bis Z, Quellen, Kartenlinks, Tabellen am Handy", async (t) => {
	const { pg, fehler } = await seite(t);
	await pg.goto(BASE + "#rules/time-rules");
	await bereit(pg);
	await pg.waitForSelector("#rbody .kasten");
	const stand = () =>
		pg.evaluate(() => ({
			h2: document.querySelector("#rbody h2").textContent,
			sub: document.querySelector("#rbody .sub")?.textContent || "",
			text: document.querySelector("#rbody").textContent,
			tabellen: document.querySelectorAll("#rbody table").length,
			quellen: [...document.querySelectorAll('#rbody .rcol li a[target="_blank"]')].map((a) => a.href),
			karten: [...document.querySelectorAll("#rbody a.rc")].map((a) => a.dataset.n),
			// Kopfzeile der Tabelle einzeilig: kein Umbruch mitten im Wort („Spiele-r“)
			kopf: [...document.querySelectorAll("#rbody th")].every((th) => {
				const r = document.createRange();
				r.selectNodeContents(th);
				return r.getClientRects().length === 1;
			}),
			ueber: document.documentElement.scrollWidth - document.documentElement.clientWidth,
			menue: [...document.querySelectorAll("#rnav a")].map((a) => [
				a.dataset.r,
				a.firstChild.textContent,
				a.textContent,
			]),
		}));
	// Side Deck im Entscheidungsduell nie erlaubt (Konami 2010), auch in Beispiel 4; Ergänzungen aus der Kurzfassung
	const nurDe =
			/Eine Runde dauert 45.*in Swiss- und K\.-o\.-Runden\.Bei Zeitablauf: Merkt euch.*ruft einen Judge\..*sofern niemand vorher gewinnt.*egal wann die Zeit abgelaufen.*Beide spielen das Entscheidungsduell ohne Side Deck.*Quellen.*Konami Europe, 02\/2010 \(PDF, deutsche Übersetzung\) · englisches Original \(PDF\)Official Rulebook 7\.0 \(PDF, inoffizielle deutsche Übersetzung\) · englisches Original \(PDF\)Edison Rule/s,
		nurEn =
			/Rounds last 45.*in both Swiss and single-elimination rounds\.When time is called: Note whose turn.*call a judge\..*unless someone wins sooner.*no matter when time was called.*play the tiebreaker Duel without Side Decking.*Sources.*Konami Europe, 02\/2010 \(PDF\)Official Rulebook 7\.0 \(PDF\)Edison Rule/s;
	// Menü: Übersicht und Originaldokumente fest oben, danach alle anderen A bis Z, auch Time Rule
	const oben = {
		de: ["Übersicht", "Originaldokumente (April 2010)"],
		en: ["Overview", "Original Documents (April 2010)"],
		both: ["ÜbersichtOverview", "Originaldokumente (April 2010)Original Documents (April 2010)"],
	};
	// Konami-Policy und Regelbuch 7.0 als eigene PDFs: Deutsch = Übersetzung + englisches Original, Englisch = Original
	const PDF_DE = BASE + "data/pdf/KDE_YuGiOh_Policy1-0_DE.pdf",
		PDF_EN = BASE + "data/pdf/KDE_YuGiOh_Policy1-0_EN.pdf",
		RB70_DE = BASE + "data/pdf/RULEBOOK7-0_DE.pdf",
		RB70_EN = BASE + "data/pdf/RULEBOOK7-0_EN.pdf";
	for (const [g, ja, nein, n, pdfs] of [
		["de", nurDe, /Rounds last/, 1, [PDF_DE, PDF_EN, RB70_DE, RB70_EN]],
		["en", nurEn, /Eine Runde/, 1, [PDF_EN, RB70_EN]],
		["both", /Eine Runde dauert.*Rounds last/s, null, 2, [PDF_DE, PDF_EN, RB70_DE, RB70_EN, PDF_EN, RB70_EN]],
	]) {
		await pg.click(`#glang button[data-g="${g}"]`);
		// je Sprache eine Tabelle (Zugfolge)
		await pg.waitForFunction((n) => document.querySelectorAll("#rbody table").length === n, n);
		const s = await stand();
		assert.equal(s.h2, "Time Rule");
		// Gleicher Titel auf Deutsch und Englisch: keine doppelte Unterzeile
		assert.equal(s.sub, "");
		assert.deepEqual(
			s.menue.slice(0, 2).map(([r, , ganz]) => [r, ganz]),
			[
				["", oben[g][0]],
				["original-documents", oben[g][1]],
			],
		);
		const rest = s.menue.slice(2).map(([, titel]) => titel),
			abc = [...rest].sort((a, b) =>
				a.localeCompare(b, g === "en" ? "en" : "de", { numeric: true, sensitivity: "base" }),
			);
		assert.deepEqual(rest, abc, "Regelmenü nicht von A bis Z");
		assert.ok(rest.indexOf("Time Rule") > 0, "Time Rule nicht einsortiert");
		assert.match(s.text, ja);
		if (nein) assert.doesNotMatch(s.text, nein);
		// Upper Deck (2006) ist keine Quelle mehr
		assert.doesNotMatch(s.text, /Upper Deck/);
		assert.equal(s.tabellen, n);
		assert.deepEqual(s.karten, Array(n).fill(["Poison of the Old Man", "Secret Barrel"]).flat());
		// je Sprache ein Link nach draußen (Edison Rule Differences), der Rest sind die eigenen PDFs
		assert.equal(s.quellen.length, n + pdfs.length, "Quellen-Links je Sprache");
		for (const q of s.quellen) assert.match(q, /^https:\/\/|^http:\/\/127\.0\.0\.1:\d+\/data\/pdf\//);
		assert.deepEqual(
			s.quellen.filter((q) => q.startsWith(BASE + "data/pdf/")),
			pdfs,
			"Konami-Links (Policy, Regelbuch 7.0) auf die eigenen PDFs",
		);
		assert.equal(s.ueber, 0, "Seite breiter als das Handy");
		assert.ok(s.kopf, "Tabellenkopf bricht um");
	}
	// Beide PDFs liegen im Repo und sind echte PDFs
	for (const u of [PDF_DE, PDF_EN]) {
		const r = await pg.request.get(u);
		assert.equal(r.status(), 200, u);
		assert.equal((await r.body()).subarray(0, 5).toString(), "%PDF-", u);
	}
	// Originaldokumente: Regelbuch 7.0 und 7.1 als eigene PDFs, Deutsch = Übersetzung + Original, Englisch = Original
	const RB = (v, l) => `${BASE}data/pdf/RULEBOOK7-${v}_${l}.pdf`;
	const RB_DE = [RB(0, "DE"), RB(0, "EN"), RB(1, "DE"), RB(1, "EN")],
		RB_EN = [RB(0, "EN"), RB(1, "EN")];
	await pg.click("#rnav .rnt");
	await pg.click('#rnav a[data-r="original-documents"]');
	for (const [g, soll] of [
		["de", RB_DE],
		["en", RB_EN],
		["both", [...RB_DE, ...RB_EN]],
	]) {
		await pg.click(`#glang button[data-g="${g}"]`);
		await pg.waitForFunction(
			(n) => document.querySelectorAll('#rbody a[href*="data/pdf/RULEBOOK"]').length === n,
			soll.length,
		);
		const ist = await pg.$$eval('#rbody a[href*="data/pdf/RULEBOOK"]', (l) => l.map((a) => a.href));
		assert.deepEqual(ist, soll, "Regelbuch-Links " + g);
		// die eigenen PDFs ersetzen die alten Links (edisonformat.net/RULE.pdf, Webarchiv 7.1)
		assert.equal(
			await pg.locator('#rbody a[href$="/RULE.pdf"], #rbody a[href*="BegGuide"]').count(),
			0,
			"alte Regelbuch-Links " + g,
		);
	}
	for (const u of RB_DE) {
		const r = await pg.request.get(u);
		assert.equal(r.status(), 200, u);
		assert.equal((await r.body()).subarray(0, 5).toString(), "%PDF-", u);
	}
	// Auch bei Battle Phase & Damage Step (gleicher Titel) keine doppelte Unterzeile
	await pg.click("#rnav .rnt");
	await pg.click('#rnav a[data-r="battle-phase"]');
	assert.equal(await pg.locator("#rbody .sub").count(), 0);
	assert.equal(await pg.locator('#rnav a[data-r="battle-phase"] small').count(), 0);
	// Kartenlink im Beispiel öffnet die Karte in der Suche
	await pg.click("#rnav .rnt");
	await pg.click('#rnav a[data-r="time-rules"]');
	await pg.click('#rbody a.rc[data-n="Secret Barrel"]');
	await pg.waitForSelector("#list details[open]");
	assert.match(await pg.textContent("#list details[open] summary"), /Secret Barrel/);
	assert.deepEqual(fehler, []);
});

test("Jeder Link auf eine eigene PDF (data/pdf/) zeigt auf eine vorhandene Datei", async () => {
	// Daten, Seite, Offline-Speicher und README: ein Tippfehler im Dateinamen würde sonst erst beim Antippen auffallen
	const gefunden = new Set();
	for (const f of ["data/js/faq-en.js", "data/js/faq-de.js", "index.html", "sw.js", "README.md"]) {
		const text = await readFile(join(ROOT, f), "utf8");
		for (const m of text.matchAll(/(?<![\w.\/-])data\/pdf\/[\w.-]+\.pdf/g)) gefunden.add(f + ": " + m[0]);
	}
	assert.ok(gefunden.size >= 10, "zu wenige PDF-Links gefunden");
	for (const g of gefunden) {
		const datei = g.split(": ")[1];
		await assert.doesNotReject(access(join(ROOT, datei)), "fehlt: " + g);
	}
	// sw.js: jede PDF aus data/pdf steht in genau einer Liste (FILES = immer offline, REGELBUECHER = nach dem ersten Öffnen)
	const sw = await readFile(join(ROOT, "sw.js"), "utf8");
	const liste = (n) =>
		[...(sw.match(new RegExp("const " + n + " = \\[([^\\]]*)\\]")) || ["", ""])[1].matchAll(/"([^"]+)"/g)].map(
			(m) => m[1],
		);
	const pdfs = [...liste("FILES"), ...liste("REGELBUECHER")].filter((f) => f.endsWith(".pdf")).sort();
	const ordner = (await readdir(join(ROOT, "data/pdf")))
		.filter((f) => f.endsWith(".pdf"))
		.map((f) => "data/pdf/" + f)
		.sort();
	assert.deepEqual(pdfs, ordner, "sw.js: FILES + REGELBUECHER passen nicht zu data/pdf");
});

test("GitHub-Block unten: zugeklappt, Reihenfolge, Ziele, Sprachen", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 320 });
	await pg.goto(BASE);
	await bereit(pg);
	const knoepfe = () =>
		pg.$$eval("#ghBar .ghB > a", (as) =>
			as.map((a) => ({
				id: a.id,
				href: a.href,
				text: a.textContent.replace(/\s+/g, " ").trim(),
				neu: a.target === "_blank" && /noopener/.test(a.rel),
			})),
		);
	assert.equal(
		await pg.evaluate(() => document.querySelector("footer").lastElementChild.id),
		"ghBar",
		"Block „Mitmachen auf GitHub“ steht nicht ganz unten",
	);
	// Beim Öffnen zugeklappt, Klick auf die Überschrift klappt auf
	assert.equal(await pg.$eval("#ghBar", (d) => d.open), false, "GitHub-Block ist nicht zugeklappt");
	assert.equal(await pg.isVisible("#ghNew"), false);
	await pg.click("#ghBar > summary");
	assert.equal(await pg.$eval("#ghBar", (d) => d.open), true);
	assert.equal(await pg.isVisible("#ghSec"), true);
	let k = await knoepfe();
	assert.deepEqual(
		k.map((x) => x.id),
		["ghNew", "ghSec", "ghDisc", "ghPR"],
	);
	assert.match(k[1].href, /\/YGO-Edison-Ruling\/security\/advisories\/new$/);
	assert.match(k[3].href, /\/YGO-Edison-Ruling\/pulls$/);
	assert.ok(
		k.every((x) => x.neu),
		"Knöpfe öffnen nicht im neuen Tab mit noopener",
	);
	assert.equal(k[1].text, "Sicherheitslücke melden (nicht öffentlich) · Report a Vulnerability (private)");
	// Auch auf einem schmalen Handy (320 px) ragt nichts über den Rand
	assert.ok(
		await pg.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
		"Seite breiter als der Bildschirm",
	);
	// Bricht ein Knopftext um (DE+EN am Handy), sitzt der Knopf trotzdem eng um den Text: kein leerer Platz rechts
	const platzRechts = () =>
		pg.$$eval("#ghBar .ghB > a > span", (ss) =>
			ss.map((s) => {
				const tw = document.createTreeWalker(s, NodeFilter.SHOW_TEXT),
					r = document.createRange();
				let n,
					rechts = 0;
				while ((n = tw.nextNode())) {
					r.selectNodeContents(n);
					for (const x of r.getClientRects()) rechts = Math.max(rechts, x.right);
				}
				return Math.round(s.getBoundingClientRect().right - rechts);
			}),
		);
	for (const breite of [320, 390]) {
		await pg.setViewportSize({ width: breite, height: 800 });
		const p = await platzRechts();
		assert.ok(
			p.every((x) => x <= 2),
			breite + " px, Platz rechts in den Knöpfen: " + p.join(", "),
		);
	}
	await pg.click('#glang button[data-g="de"]');
	k = await knoepfe();
	assert.deepEqual(
		k.map((x) => x.text),
		["Fehler melden", "Sicherheitslücke melden (nicht öffentlich)", "Diskussionen", "Änderungsvorschläge"],
	);
	await pg.click('#glang button[data-g="en"]');
	k = await knoepfe();
	assert.deepEqual(
		k.map((x) => x.text),
		["Report an error", "Report a Vulnerability (private)", "Discussions", "Pull Requests"],
	);
	assert.match(await pg.getAttribute("#ghSec", "title"), /privately/);
	assert.deepEqual(fehler, []);
});

test("Notfall-Ladefenster liest Dateien nur als Daten", async (t) => {
	const { pg, fehler } = await seite(t, { ohne: "**/data/js/*.js" });
	await pg.goto(BASE);
	await pg.waitForSelector("#loadbox:not([hidden])");
	const datei = (name, text) => ({ name, mimeType: "text/javascript", buffer: Buffer.from(text) });
	// Code in einer Datendatei: darf nicht laufen
	await pg.setInputFiles("#lbFile", [
		datei("boese1.js", "window.EDCARDS=(function(){window.pwn=1;return []})();"),
		datei("boese2.js", "window.alert=function(){};window.EDCARDS=[];"),
		datei("boese3.js", 'document.title="pwn";'),
	]);
	await pg.waitForFunction(() => document.getElementById("lbMsg").textContent || window.pwn || window.edStarted, null, {
		timeout: 10000,
	});
	assert.equal(await pg.evaluate(() => window.pwn), undefined, "Code aus der Datei wurde ausgeführt");
	assert.notEqual(await pg.title(), "pwn");
	assert.equal(await pg.evaluate(() => window.EDCARDS), undefined);
	assert.equal(await pg.isVisible("#loadbox"), true);
	// Die echten Kartendateien: Seite startet (FAQ und Regeln fehlen absichtlich)
	await pg.setInputFiles("#lbFile", [join(ROOT, "data/js/cards-en.js"), join(ROOT, "data/js/cards-de.js")]);
	await pg.waitForFunction(() => window.edStarted && window.edFaqOk === false, null, { timeout: 30000 });
	assert.ok(Number((await pg.textContent("#count")).replace(/\D/g, "")) > 3000);
	assert.match(await pg.textContent("#mwarn"), /faq-en\.js/);
	assert.deepEqual(fehler, []);
});

test("Datenprüfung lehnt Code im Dateikopf und HTML mit Ereignissen ab, Volltext-Vorbereitung führt nichts aus", async (t) => {
	// tools/daten.py in einer Kopie mit präparierten Daten: jeder Fall muss mit Exit 1 und Fundort enden
	const echt = await readFile(join(ROOT, "data/js/cards-en.js"), "utf-8");
	const i = echt.indexOf('"r": "', echt.indexOf('"en": "Sangan"')) + 6;
	const rein = (h) => echt.slice(0, i) + h + echt.slice(i);
	const faelle = [
		["Code im Kopf", echt.replace("window.EDCARDS=[", 'fetch("//x");\nwindow.EDCARDS=['), /vor der ersten Zeile/],
		["onerror", rein('<b onclick=\\"x()\\">x</b>'), /Karte "Sangan": Attribut onclick=/],
		["img", rein("<img src=x>"), /Karte "Sangan": Tag <img>/],
		["javascript:", rein('<a href=\\"javascript:x()\\">x</a>'), /Karte "Sangan": Link href="javascript:/],
	];
	const tmp = await mkdtemp(join(tmpdir(), "daten-"));
	t.after(() => rm(tmp, { recursive: true, force: true }));
	await mkdir(join(tmp, "tools"));
	await mkdir(join(tmp, "data", "js"), { recursive: true });
	await copyFile(join(ROOT, "tools/daten.py"), join(tmp, "tools/daten.py"));
	for (const f of ["cards-de.js", "faq-en.js", "faq-de.js"])
		await copyFile(join(ROOT, "data/js", f), join(tmp, "data/js", f));
	for (const [name, text, muster] of faelle) {
		await writeFile(join(tmp, "data/js/cards-en.js"), text);
		const py = spawnSync(process.platform === "win32" ? "py" : "python3", ["-I", "-B", "tools/daten.py"], {
			cwd: tmp,
			encoding: "utf-8",
		});
		assert.equal(py.status, 1, name + ": nicht abgelehnt\n" + py.stdout + py.stderr);
		assert.match(py.stdout + py.stderr, muster, name);
	}
	// Seite: steht doch einmal ein Ereignis im Ruling-Text, löst die Vorbereitung der Volltextsuche (Klick auf
	// "Filter & Ansicht") es nicht aus; nur das bewusste Anzeigen der Karte zeigt den Text als HTML
	const { pg, fehler } = await seite(t);
	await pg.route("**/data/js/cards-en.js", (r) =>
		r.fulfill({
			contentType: "text/javascript",
			body: rein('<img src=\\"data:,x\\" onerror=\\"window.pwn=(window.pwn||0)+1\\">'),
		}),
	);
	await pg.goto(BASE);
	await bereit(pg);
	await pg.click("#optT");
	await pg.click("#full");
	await pg.fill("#q", "Sangan");
	await pg.waitForFunction(() => /^\d+ von /.test(document.getElementById("count").textContent), null, {
		timeout: 30000,
	});
	assert.equal(
		await pg.evaluate(() => window.pwn),
		undefined,
		"Volltext-Vorbereitung hat HTML aus den Daten ausgeführt",
	);
	assert.deepEqual(fehler, []);
});

test("Kürzel, Meinten Sie, Kartenwerte, zielt, Tab-Titel, Sprungknöpfe, FAQs in der Karte", async (t) => {
	const { pg, fehler } = await seite(t);
	await pg.emulateMedia({ reducedMotion: "reduce" });
	await pg.goto(BASE);
	await bereit(pg);
	const erste = () => pg.textContent("#list details summary .en");
	// Abkürzung: genauer Treffer ganz oben
	await pg.fill("#q", "MST");
	await pg.waitForFunction(() =>
		/Mystical Space Typhoon/.test(document.querySelector("#list summary .en")?.textContent),
	);
	await pg.fill("#q", "LADD");
	await pg.waitForFunction(() => /^1 /.test(document.getElementById("count").textContent));
	assert.match(await erste(), /Light and Darkness Dragon/);
	// Tippfehler: keine Karte, aber ein Vorschlag, der die Karte öffnet
	await pg.fill("#q", "Judgement Dragon");
	await pg.waitForSelector("#list .dym button");
	assert.equal(await pg.textContent("#list .dym button"), "Judgment Dragon");
	await pg.click("#list .dym button");
	await pg.waitForSelector("#list details[open] .meta");
	assert.match(await pg.title(), /^Judgment Dragon – Edison-Format Rulings$/);
	const meta = () => pg.textContent("#list details[open] .meta");
	assert.match(await meta(), /Effect Monster · LIGHT · Level 8 · Dragon · ATK 3000 \/ DEF 2600/);
	assert.match(await meta(), /JD/);
	// Schilder oben: zielt nicht, Bannliste (Langfassung als Tooltip), Quelle .com; nicht mehr in der Infozeile
	const sch = "#list details[open] > summary .tags";
	assert.equal(await pg.textContent(sch + " .tag.tg.t0"), "Zielt nicht");
	assert.match(
		await pg.getAttribute(sch + " .tag.b2", "title"),
		/^Edison-Bannliste: Semi-limitiert \(max\. 2 Exemplare\)$/,
	);
	assert.equal(await pg.textContent(sch + " .tag.r"), "edisonformat.com");
	assert.doesNotMatch(await meta(), /Zielt|Bannliste|banlist/i);
	// FAQs: am Handy je 10 (Zahl wie im Sprungknopf)
	const qa = () => pg.locator("#list details[open] .sec.faq .qa").count();
	assert.equal(await qa(), 10);
	const n = Number((await pg.textContent('#list details[open] .jmp button[data-j="faq"]')).replace(/\D/g, ""));
	assert.ok(n > 40, "FAQ-Zahl " + n);
	assert.equal(await pg.textContent("#list details[open] .fmore"), "Weitere FAQs anzeigen (" + (n - 10) + ")");
	await pg.click("#list details[open] .fmore");
	assert.equal(await qa(), 20);
	assert.equal(await pg.textContent("#list details[open] .fmore"), "Weitere FAQs anzeigen (" + (n - 20) + ")");
	// Sprungknopf: zugeklappter Abschnitt geht auf und steht oben
	await pg.click("#list details[open] .sec.net > .nt");
	assert.equal(await pg.locator("#list details[open] .sec.net.zu").count(), 1);
	await pg.click('#list details[open] .jmp button[data-j="net"]');
	assert.equal(await pg.locator("#list details[open] .sec.net.zu").count(), 0);
	const top = await pg.evaluate(
		() => document.querySelector("#list details[open] .sec.net").getBoundingClientRect().top,
	);
	assert.ok(top >= -2 && top < 150, "Abschnitt .net steht nicht oben: " + top);
	// Deutsch: Begriffe deutsch, Tab-Titel mit deutschem Namen
	await pg.click('#glang button[data-g="de"]');
	await pg.waitForFunction(() =>
		/LICHT · Stufe 8 · Drache/.test(document.querySelector("#list details[open] .meta")?.textContent),
	);
	assert.match(await pg.title(), /^Urteilsdrache – /);
	// Zauberkarte: Art statt "Zauberkarte", zielt mit Hinweis
	await pg.fill("#q", "Mystical Space Typhoon");
	await pg.waitForFunction(() => /Mystical Space Typhoon/.test(document.querySelector("#list summary")?.textContent));
	await pg.click("#list details summary");
	await pg.waitForSelector("#list details[open] > summary .tag.tg.t1");
	assert.match(await meta(), /Schnellzauberkarte/);
	assert.equal(await pg.textContent("#list details[open] > summary .tag.tg.t1"), "🎯 Zielt");
	// welcher Effekt zielt: steht am Schild nur bei geöffneter Karte
	await pg.fill("#q", "Black Rose Dragon");
	await pg.waitForFunction(() => /Black Rose Dragon/.test(document.querySelector("#list summary")?.textContent));
	const tgd = pg.locator("#list details > summary .tag.tg.t1 .tgd").first();
	assert.equal(await tgd.isVisible(), false);
	await pg.click("#list details summary");
	await tgd.waitFor({ state: "visible" });
	assert.equal(await pg.textContent("#list details[open] > summary .tag.tg.t1"), "🎯 Zielt: der zweite Effekt");
	// Sprungknopf ygoretroformat: zum lila Kasten, auch wenn der .net-Abschnitt mit dem Kasten zugeklappt ist
	assert.equal(await pg.textContent('#list details[open] .jmp button[data-j="yrf"]'), "ygoretroformat");
	// Sprungknöpfe in den Farben der Schilder (.com grün, .net gold, ygoretroformat lila, FAQ blau), am Handy in einer Zeile
	const jf = await pg.evaluate(() => {
		const d = document.querySelector("#list details[open]");
		const f = (q) => getComputedStyle(d.querySelector(q)).color;
		const bs = [...d.querySelectorAll(".jmp button")];
		return {
			paare: [
				["com", "r"],
				["net", "n"],
				["yrf", "y"],
				["faq", "f"],
			].map(([j, t]) => [f('.jmp button[data-j="' + j + '"]'), f("summary .tag." + t)]),
			zeilen: new Set(bs.map((x) => Math.round(x.getBoundingClientRect().top))).size,
		};
	});
	for (const [k, t] of jf.paare) assert.equal(k, t, "Sprungknopf hat nicht die Farbe des Schilds");
	assert.equal(new Set(jf.paare.map((x) => x[0])).size, 4, "Sprungknöpfe haben nicht vier verschiedene Farben");
	assert.equal(jf.zeilen, 1, "Sprungknöpfe am Handy nicht in einer Zeile");
	await pg.click("#list details[open] .sec.net > .nt");
	await pg.click('#list details[open] .jmp button[data-j="yrf"]');
	assert.equal(await pg.locator("#list details[open] .sec.net.zu").count(), 0);
	// steht oben, aber unter der klebenden Überschrift des .net-Abschnitts, nicht dahinter
	const yp = await pg.evaluate(() => {
		const d = document.querySelector("#list details[open]");
		return {
			y: d.querySelector(".yrf:not(.arc)").getBoundingClientRect().top,
			nt: d.querySelector(".sec.net > .nt").getBoundingClientRect().bottom,
		};
	});
	assert.ok(
		yp.y >= yp.nt && yp.y < 150,
		"ygoretroformat-Kasten nicht oben unter der Überschrift: " + JSON.stringify(yp),
	);
	// Handy: auch eine Karte mit sieben Schildern braucht zugeklappt nur zwei Zeilen, Bannliste so hoch wie die anderen
	await pg.fill("#q", "Brionac");
	await pg.waitForFunction(() => /Brionac/.test(document.querySelector("#list summary")?.textContent));
	const zeilen = await pg.evaluate(() => {
		const t = [...document.querySelector("#list details:not([open]) > summary .tags").children];
		return {
			n: t.length,
			zeilen: new Set(t.map((x) => Math.round(x.getBoundingClientRect().top))).size,
			hoehen: new Set(t.map((x) => Math.round(x.getBoundingClientRect().height))).size,
		};
	});
	assert.deepEqual(zeilen, { n: 7, zeilen: 2, hoehen: 1 });
	await pg.click("#list details summary");
	await pg.waitForSelector("#list details[open]");
	// Karte zu: wieder der Seitentitel
	await pg.click("#list details[open] summary");
	await pg.waitForFunction(() => document.title === "Edison-Format – Individual Card Rulings");
	assert.deepEqual(fehler, []);
});

test("Link teilen, Kartenfilter, Tasten / und Esc, Hell/Dunkel-Schalter, Filter & Ansicht beim Laden zu", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.context().grantPermissions(["clipboard-read", "clipboard-write"], { origin: BASE.slice(0, -1) });
	await pg.goto(BASE + "#Sangan");
	await bereit(pg);
	await pg.waitForSelector("#list details[open] .shr");
	// Link teilen steht unten links in der Zeile von "Fehler melden", oben nur die Sprungknöpfe
	assert.equal(await pg.locator("#list details[open] .ctools .shr").count(), 0);
	assert.equal(await pg.locator("#list details[open] .repr > .shr + a.repb").count(), 1);
	await pg.click("#list details[open] .shr");
	await pg.waitForFunction(() => /Link kopiert/.test(document.querySelector("#list details[open] .shr").textContent));
	assert.equal(await pg.evaluate(() => navigator.clipboard.readText()), BASE + "#Sangan");
	// Kartenfilter: nur Schnellzauber; dann ein Filter ohne Treffer und "Kartenfilter zurücksetzen"
	await pg.fill("#q", "");
	await pg.click("#optT");
	await pg.selectOption("#fArt", "s:Quick-Play");
	await pg.waitForFunction(() => /Karten angezeigt/.test(document.getElementById("count").textContent));
	const dots = await pg.$$eval("#list summary .dot", (d) => [...new Set(d.map((x) => x.className))]);
	assert.deepEqual(dots, ["dot s"]);
	assert.match(await pg.textContent("#optA"), /1 aktiv/);
	await pg.selectOption("#fArt", "m");
	await pg.selectOption("#fAt", "DARK");
	await pg.selectOption("#fLv", "4");
	await pg.click("#list details summary");
	await pg.waitForSelector("#list details[open] .meta");
	assert.match(await pg.textContent("#list details[open] .meta"), /DARK · Level 4/);
	await pg.selectOption("#fArt", "t:Counter");
	await pg.waitForSelector('#list .empty button[data-x="kf"]');
	await pg.click('#list .empty button[data-x="kf"]');
	await pg.waitForFunction(
		() => Number(document.getElementById("count").textContent.replace(/\D/g, "").slice(0, 4)) > 1000,
	);
	assert.deepEqual(await pg.$$eval("#kf select", (s) => s.map((x) => x.value)), ["", "", "", ""]);
	// "/" springt ins Suchfeld, Esc leert es
	await pg.click("h1");
	await pg.keyboard.press("/");
	assert.equal(await pg.evaluate(() => document.activeElement.id), "q");
	await pg.keyboard.type("Sangan");
	await pg.waitForFunction(() => /^1 /.test(document.getElementById("count").textContent));
	await pg.keyboard.press("Escape");
	assert.equal(await pg.inputValue("#q"), "");
	// Hell/Dunkel: Gerät hell -> dunkel (gemerkt, auch nach Neuladen), zurück -> wieder wie das Gerät
	const thema = () =>
		pg.evaluate(() => [document.documentElement.dataset.theme || "", localStorage.getItem("edTheme")]);
	assert.deepEqual(await thema(), ["", null]);
	await pg.click("#thm");
	assert.deepEqual(await thema(), ["dark", "dark"]);
	assert.equal(await pg.evaluate(() => getComputedStyle(document.body).backgroundColor), "rgb(20, 20, 22)");
	// "Filter & Ansicht" ist offen; nach dem Neuladen ist es trotzdem zu, auch mit einem früher gemerkten "offen"
	assert.equal(await pg.isVisible("#optBox"), true);
	await pg.evaluate(() => localStorage.setItem("edOpt", "1"));
	await pg.reload();
	assert.equal(await pg.evaluate(() => document.documentElement.dataset.theme), "dark");
	await bereit(pg);
	assert.equal(await pg.isHidden("#optBox"), true);
	assert.equal(await pg.getAttribute("#optT", "aria-expanded"), "false");
	assert.equal(await pg.evaluate(() => document.body.classList.contains("optOpen")), false);
	assert.equal(await pg.evaluate(() => localStorage.getItem("edOpt")), null);
	await pg.click("#optT");
	assert.equal(await pg.isVisible("#optBox"), true);
	assert.equal(await pg.evaluate(() => localStorage.getItem("edOpt")), null);
	await pg.click("#thm");
	assert.deepEqual(await thema(), ["", null]);
	assert.equal(await pg.evaluate(() => getComputedStyle(document.body).backgroundColor), "rgb(246, 245, 242)");
	assert.deepEqual(fehler, []);
});

test("Deckliste prüfen: Text, Passcode, ydke, Bannliste, Deckgröße, Schließen", async (t) => {
	const { pg, fehler } = await seite(t);
	await pg.goto(BASE);
	await bereit(pg);
	await pg.click("#optT");
	await pg.click("#deckT");
	await pg.waitForSelector("#deckBox:not([hidden]) #deckIn");
	await pg.fill(
		"#deckIn",
		[
			"Main Deck (8):",
			"2 Judgment Dragon",
			"57774843",
			"Mystical Space Typhoon x2",
			"1x Pot of Greed",
			"Cyber Dragn",
			"Extra Deck",
			"Goyo Guardian",
			"Sangan",
		].join("\n"),
	);
	await pg.click("#deckGo");
	await pg.waitForSelector("#deckOut .dkSum");
	const aus = await pg.textContent("#deckOut");
	assert.match(aus, /Main 6 · Extra 2 · Side 0/);
	assert.match(aus, /„Judgment Dragon“: 3 Exemplare/);
	assert.match(aus, /„Mystical Space Typhoon“: 2 Exemplare/);
	assert.match(aus, /„Pot of Greed“ – Edison-Bannliste: Verboten/);
	assert.match(aus, /„Sangan“ gehört ins Main Deck/);
	assert.match(aus, /erlaubt sind 40 bis 60/);
	assert.match(aus, /„Cyber Dragn“ \(meinten Sie „Cyber Dragon“\?\)/);
	// Liste zeigt nur die 5 erkannten Karten
	await pg.waitForFunction(() =>
		/^5 von 5 Karten aus der Deckliste/.test(document.getElementById("count").textContent),
	);
	assert.match(await pg.textContent("#optA"), /1 aktiv/);
	// ydke-Link: 1 Judgment Dragon im Main Deck
	const b = Buffer.alloc(4);
	b.writeUInt32LE(57774843);
	await pg.click("#deckEd");
	await pg.fill("#deckIn", "ydke://" + b.toString("base64") + "!!!");
	await pg.click("#deckGo");
	await pg.waitForFunction(() => /Main 1 · Extra 0 · Side 0/.test(document.getElementById("deckOut").textContent));
	await pg.waitForFunction(() => /^1 von 1 /.test(document.getElementById("count").textContent));
	// Schließen: wieder alle Karten
	await pg.click("#deckX");
	assert.equal(await pg.isHidden("#deckBox"), true);
	await pg.waitForFunction(
		() => Number(document.getElementById("count").textContent.replace(/\D/g, "").slice(0, 4)) > 1000,
	);
	assert.deepEqual(fehler, []);
});

test("Vorschauseiten je Karte: gleiche Ordnernamen wie der Knopf Link teilen", async (t) => {
	const ziel = await mkdtemp(join(tmpdir(), "vorschau-"));
	t.after(() => rm(ziel, { recursive: true, force: true }));
	const py = spawnSync(
		process.platform === "win32" ? "py" : "python3",
		["-I", "-B", "tools/vorschau_seiten.py", "--ziel", ziel],
		{
			cwd: ROOT,
			encoding: "utf-8",
		},
	);
	assert.equal(py.status, 0, py.stderr || py.stdout);
	const ordner = new Set(
		(await readdir(join(ziel, "k"), { withFileTypes: true })).filter((d) => d.isDirectory()).map((d) => d.name),
	);
	const { pg, fehler } = await seite(t);
	await pg.goto(BASE);
	await bereit(pg);
	const js = await pg.evaluate(() => window.EDCARDS.map((e) => window.ED_GH.slug(e.page.en)));
	assert.equal(new Set(js).size, js.length, "zwei Karten mit demselben Ordnernamen");
	assert.deepEqual(
		js.filter((x) => !ordner.has(x)),
		[],
		"Ordner fehlen",
	);
	assert.equal(ordner.size, js.length);
	// Inhalt einer Vorschauseite: Titel, Weiterleitung zur Karte
	const h = await readFile(join(ziel, "k", "judgment-dragon", "index.html"), "utf-8");
	assert.match(h, /<meta property="og:title" content="Judgment Dragon \(Urteilsdrache\) – Edison-Format Rulings">/);
	assert.match(h, /<meta property="og:url" content="https:\/\/rulings\.edisonformat\.app\/k\/judgment-dragon\/">/);
	// Kleine Vorschau (kein großer Banner): kleines quadratisches Bild + twitter:card "summary", wie auf der Startseite
	const klein = (x) => {
		assert.match(
			x,
			/<meta property="og:image" content="https:\/\/rulings\.edisonformat\.app\/data\/img\/preview-klein\.png"/,
		);
		assert.match(x, /<meta property="og:image:width" content="256"/);
		assert.match(x, /<meta property="og:image:height" content="256"/);
		assert.match(x, /<meta name="twitter:card" content="summary"/);
	};
	klein(h);
	klein(await readFile(join(ROOT, "index.html"), "utf-8"));
	assert.match(h, /url=\.\.\/\.\.\/#Judgment%20Dragon"/);
	// Weiterleitung im Browser (über den Testserver, der den Ordner nicht kennt: Seite direkt laden)
	const s0 = h.indexOf("<script>"),
		s1 = h.indexOf("</script>", s0);
	assert.ok(s0 > 0 && s1 > s0, "Weiterleitungs-Skript fehlt");
	await pg.setContent(h.slice(0, s0) + h.slice(s1 + "</script>".length));
	assert.equal(await pg.getAttribute("a", "href"), "../../#Judgment%20Dragon");
	assert.deepEqual(fehler, []);
});

test("Kürzel in der FAQ-Suche und im FAQ-Kartenfilter, Regelthema Kartenkürzel", async (t) => {
	const { pg, fehler } = await seite(t);
	await pg.goto(BASE + "#faq");
	await bereit(pg);
	await pg.waitForSelector("#fqq", { state: "visible" });
	const zahl = () => Number(document.getElementById("fcount").textContent.replace(/\D/g, "").slice(0, 6));
	const suche = async (q) => {
		await pg.fill("#fqq", q);
		await pg.waitForFunction((h) => location.hash === h, "#faq?" + new URLSearchParams({ q }));
		await pg.waitForTimeout(250);
		return { n: await pg.evaluate(zahl), info: await pg.textContent("#fcount") };
	};
	// Kartenfilter "Mystical Space Typhoon": Zahl der FAQs mit dieser Karte
	await pg.click("#fxT");
	await pg.fill("#fcq", "MST");
	await pg.waitForSelector("#fsug:not([hidden]) button");
	assert.match(await pg.textContent("#fsug button"), /Mystical Space Typhoon \(MST\)$/);
	await pg.click("#fsug button");
	await pg.waitForFunction(() => location.hash === "#faq?card=Mystical+Space+Typhoon");
	const karte = await pg.evaluate(zahl);
	assert.ok(karte > 100, "MST-FAQs " + karte);
	await pg.click("#fsel button");
	// Suche "MST": alle FAQs der Karte, dazu Fragen, in denen MST steht; in jeder Sprache gleich
	const zahlen = [];
	for (const [g, name] of [
		["de", "Mystischer Raum-Taifun"],
		["en", "Mystical Space Typhoon"],
		["both", "Mystical Space Typhoon"],
	]) {
		await pg.click(`#glang button[data-g="${g}"]`);
		const r = await suche(g === "en" ? "mst" : "MST");
		assert.ok(r.n >= karte, g + ": " + r.n + " < " + karte);
		assert.ok(r.info.endsWith("MST = " + name), r.info);
		zahlen.push(r.n);
	}
	assert.equal(new Set(zahlen).size, 1, "Zahl je Sprache anders: " + zahlen);
	// Kürzel mit Bindestrich, mehrere Wörter, Kürzel nicht als Wortteil ("TT" nicht in "Battle")
	assert.match((await suche("E-Con")).info, /E-Con = Enemy Controller$/);
	const tt = await suche("TT");
	const battle = await suche("battle");
	assert.ok(tt.n > 50 && tt.n < battle.n / 2, "TT " + tt.n + ", battle " + battle.n);
	const zwei = await suche("TT battle");
	assert.ok(zwei.n > 0 && zwei.n < tt.n, "TT battle " + zwei.n);
	// CED = nur Chaos Emperor Dragon (in der FAQ steht CED zweimal für Compulsory Evacuation Device): keine FAQ
	const ced = await suche("CED");
	assert.equal(ced.n, 0);
	assert.match(await pg.textContent("#flist .empty"), /Chaos Emperor Dragon - Envoy of the End/);
	// Regelthema Kartenkürzel: Tabelle mit Kürzel, englischem und deutschem Namen; Klick öffnet die Karte
	await pg.click('#glang button[data-g="de"]');
	await pg.goto(BASE + "#rules/card-abbreviations");
	await pg.waitForSelector("#rbody table.kk");
	assert.equal(await pg.textContent("#rbody h2"), "Kartenkürzel & Sets");
	const zeilen = await pg.$$eval("#rbody table.kk tbody tr", (l) =>
		l.map((r) => [...r.cells].map((c) => c.textContent)),
	);
	assert.ok(zeilen.length >= 40, "nur " + zeilen.length + " Kürzel");
	assert.deepEqual(
		zeilen.find((z) => z[0] === "MST"),
		["MST", "Mystical Space Typhoon", "Mystischer Raum-Taifun"],
	);
	assert.deepEqual(
		zeilen.find((z) => z[0] === "CED"),
		["CED", "Chaos Emperor Dragon - Envoy of the End", "Chaos-Imperatordrache - Gesandter des Endes"],
	);
	await pg.click('#rbody a.rc[data-n="Mystical Space Typhoon"]');
	await pg.waitForSelector("#list details[open] .meta");
	assert.match(await pg.textContent("#list details[open] summary"), /Mystical Space Typhoon/);
	// Abkürzung in der Infozeile führt zurück zu „Kartenkürzel & Sets“ (das erste Set ist kein Link, Nutzerwunsch)
	const ks = '#list details[open] .meta a.rl[data-r="card-abbreviations"]';
	assert.deepEqual(await pg.$$eval(ks, (as) => as.map((a) => a.textContent)), ["MST"]);
	assert.match(await pg.textContent("#list details[open] .meta"), /1\. Set: Magic Ruler \(MRL-047\)/);
	await pg.click(ks);
	await pg.waitForFunction(
		() => location.hash === "#rules/card-abbreviations" && document.querySelector("#rbody table.kk"),
	);
	await pg.click('#rbody a.rc[data-n="Mystical Space Typhoon"]');
	await pg.waitForSelector("#list details[open] .meta");
	await pg.click('#glang button[data-g="en"]');
	await pg.goto(BASE + "#rules/card-abbreviations");
	await pg.waitForFunction(() => document.querySelector("#rbody h2")?.textContent === "Card Abbreviations & Sets");
	assert.deepEqual(fehler, []);
});

test("Kartenlink und „Meinten Sie“ trotz Kartenfilter oder Deckliste, Filterzahlen", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE);
	await bereit(pg);
	await pg.click("#optT");
	// DE+EN: Filter englisch wie die Infozeile; Zahlen nur für Karten mit Rulings, solange der Haken gesetzt ist
	await pg.click('#glang button[data-g="both"]');
	const dark = () => pg.$eval('#fAt option[value="DARK"]', (o) => o.textContent);
	assert.match(await dark(), /^DARK \(\d+\)$/);
	const mit = Number((await dark()).replace(/\D/g, ""));
	await pg.click('#glang button[data-g="de"]');
	assert.match(await dark(), /^FINSTERNIS \(\d+\)$/);
	if (await pg.isChecked("#onlyR")) {
		await pg.uncheck("#onlyR");
		assert.ok(Number((await dark()).replace(/\D/g, "")) >= mit);
		await pg.check("#onlyR");
	}
	// Filter FINSTERNIS + Tippfehler: der Vorschlag öffnet die (LICHT-)Karte und setzt den Filter zurück
	await pg.selectOption("#fAt", "DARK");
	await pg.fill("#q", "Judgement Dragon");
	await pg.waitForSelector("#list .dym button");
	await pg.click("#list .dym button");
	await pg.waitForSelector("#list details[open] .meta");
	assert.match(await pg.textContent("#list details[open] summary"), /Judgment Dragon/);
	assert.equal(await pg.inputValue("#fAt"), "");
	// Deckliste: Kartenlink auf eine Karte außerhalb der Liste zeigt sie trotzdem
	await pg.fill("#q", "");
	await pg.click("#deckT");
	await pg.fill(
		"#deckIn",
		[
			"Monster Cards",
			"1 Sangan",
			"Effect Monsters",
			"Raimei",
			"Spell Cards",
			"1 Mystical Space Typhoon",
			"Fusion",
			"Synchro",
		].join("\n"),
	);
	await pg.click("#deckGo");
	await pg.waitForSelector("#deckOut .dkSum");
	const aus = await pg.textContent("#deckOut");
	assert.match(aus, /Main 3 · Extra 0 · Side 0/);
	assert.match(aus, /Main Deck: 3 Karten/);
	assert.doesNotMatch(aus, /Nicht erkannt/);
	await pg.waitForFunction(() =>
		/^3 von 3 Karten aus der Deckliste/.test(document.getElementById("count").textContent),
	);
	// Raimei ist nicht Rai-Mei
	const namen = await pg.$$eval("#list summary", (l) => l.map((e) => e.textContent).join(" | "));
	assert.match(namen, /Raimei/);
	assert.doesNotMatch(namen, /Rai-Mei/);
	await pg.fill("#q", "Call of the Haunted");
	await pg.waitForFunction(() => /Nicht in der Deckliste: \S/.test(document.getElementById("count").textContent));
	assert.match(await pg.textContent("#list summary"), /Call of the Haunted/);
	await pg.fill("#q", "Judgement Dragon");
	await pg.waitForSelector('#list .empty button[data-x="deck"]');
	await pg.click('#list .empty button[data-x="deck"]');
	// Deckliste zu, Suche bleibt: jetzt mit Vorschlag aus allen Karten
	assert.equal(await pg.isHidden("#deckBox"), true);
	await pg.waitForSelector("#list .dym button");
	assert.equal(await pg.textContent("#list .dym button"), "Urteilsdrache");
	assert.deepEqual(fehler, []);
});

test("Englische Kartenlinks in FAQ und Regeln wie im Deutschen, Regeltext bleibt in seiner Spalte", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	const links = (sel) => pg.$$eval(sel, (as) => as.map((a) => a.dataset.n + "=" + a.textContent));
	// FAQ-Reiter, nur Englisch: Namen ohne Anführungszeichen, Mehrzahl, Bindestrich, Kürzel
	await pg.goto(BASE + "#faq?i=i4f");
	await bereit(pg);
	await pg.click('#glang button[data-g="en"]');
	await pg.waitForSelector("#flist .fitem .fsc a.x");
	const f = await links("#flist .fitem .fsc a.x");
	assert.ok(f.includes("Dupe Frog=Dupe Frogs"), f.join(", "));
	await pg.goto(BASE + "#faq?i=i4rm");
	await pg.waitForSelector("#flist .fitem .fsc a.x");
	assert.ok((await links("#flist .fsc a.x")).includes("Jinzo - Returner=Jinzo Returner"));
	await pg.goto(BASE + "#faq?i=i2r0");
	await pg.waitForSelector("#flist .fitem .fsc a.x");
	const k = await links("#flist .fsc a.x");
	assert.ok(k.includes("Torrential Tribute=TT") && k.includes("Bottomless Trap Hole=BTH"), k.join(", "));
	// Klick auf einen englischen Link öffnet die Karte
	await pg.click("#flist .fsc a.x");
	await pg.waitForSelector("#list details[open]");
	// DE+EN: beide Spalten verlinkt; Wörter wie "Contact" oder die Zahl 7 werden keine Links
	await pg.click('#glang button[data-g="both"]');
	await pg.goto(BASE + "#faq?i=i1");
	await pg.waitForSelector("#flist .fitem .fsc .col[lang=en] a.x");
	assert.deepEqual(await links("#flist .fsc .col[lang=en] a.x"), ["Sangan=Sangan", "Sangan=Sangan"]);
	// FAQ in der aufgeklappten Karte: englische Spalte so viele Links wie die deutsche, keiner auf die Karte selbst
	await pg.goto(BASE + "#Sangan");
	await pg.waitForSelector("#list details[open] .sec.faq .qa");
	const de = await links("#list details[open] .sec.faq .qa .col[lang=de] a.x");
	const en = await links("#list details[open] .sec.faq .qa .col[lang=en] a.x");
	assert.ok(en.length > 0 && en.length === de.length, "DE " + de.length + ", EN " + en.length);
	assert.ok(!en.some((x) => x.startsWith("Sangan=")), "Link auf die Karte selbst");
	// Regeln: englische Namen in "geraden" Anführungszeichen und ohne werden Kartenlinks (a.rc wie im Deutschen)
	for (const [id, n] of [
		["conjunctions", "Torrential Tribute"],
		["simultaneous-effects-go-on-chain", "Dupe Frog"],
		["changing-control", "Brain Control"],
	]) {
		await pg.goto(BASE + "#rules/" + id);
		await pg.waitForSelector("#rbody .rcol[lang=en]");
		assert.ok((await links("#rbody .rcol[lang=en] a.rc")).includes(n + "=" + n), id + ": " + n);
	}
	await pg.click("#rbody .rcol[lang=en] a.rc");
	await pg.waitForSelector("#list details[open]");
	// Battle Phase & Damage Step (EN): der ganze Text bleibt in der englischen Spalte
	await pg.goto(BASE + "#rules/battle-phase");
	await pg.waitForSelector("#rbody .rcol[lang=en]");
	assert.equal(await pg.$$eval("#rbody > *", (e) => e.map((x) => x.className).join(" ")), " rmeta rcols");
	assert.ok(await pg.$('#rbody .rcol[lang=en] a.rc[data-n="Enemy Controller"]'));
	// FAQ-Knöpfe für alle drei Themen der Battle Phase
	assert.deepEqual(await pg.$$eval("#rbody .rmeta .chip.rt", (b) => b.map((x) => x.dataset.t)), [
		"battle-phase",
		"battle-replay",
		"damage-step",
	]);
	await pg.click('#rbody .rmeta .chip.rt[data-t="battle-phase"]');
	await pg.waitForSelector("#list details");
	assert.equal(await pg.inputValue("#topic"), "battle-phase");
	// German rules also link quoted card names to the matching card page.
	await pg.click('#glang button[data-g="de"]');
	await pg.goto(BASE + "#rules/missing-the-timing");
	await pg.waitForSelector("#rbody .rcol");
	assert.ok((await links("#rbody .rcol a.rc")).includes("Dupe Frog=Täuschungsfrosch"));
	await pg.goto(BASE + "#rules/simultaneous-effects-go-on-chain");
	await pg.waitForSelector("#rbody .rcol");
	assert.ok((await links("#rbody .rcol a.rc")).filter((x) => x === "Sangan=Sangan").length >= 5);
	assert.ok((await links("#rbody .rcol a.rc")).includes("Dandylion=Löwenzahn-Löwe"));
	await pg.goto(BASE + "#rules/battle-phase");
	await pg.waitForSelector("#rbody .rcol");
	assert.ok((await links("#rbody .rcol a.rc")).includes("Ancient Gear=Antiker Antrieb"));
	await pg.goto(BASE + "#rules/does-this-card-target");
	await pg.waitForSelector("#rbody .rcol");
	assert.ok((await links("#rbody .rcol a.rc")).includes("D.D. Crow=D.D. Krähe"));
	assert.ok((await links("#rbody .rcol a.rc")).includes("Dust Tornado=Staubtornado"));
	assert.deepEqual(fehler, []);
});

test("Suchfeld im Regelmenü: Titel und Text, Markierung, Enter, Esc, Taste /, Handy", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	await pg.goto(BASE + "#rules");
	await bereit(pg);
	const menue = () => pg.$$eval("#rnl a", (a) => a.map((x) => x.dataset.r));
	const alle = (await menue()).length;
	// Titel zuerst (Deutsch oder Englisch), dann Themen mit dem Begriff im Text; "Übersicht" fällt beim Suchen weg
	await pg.fill("#rq", "Damage Step");
	assert.equal((await menue())[0], "battle-phase");
	assert.ok((await menue()).includes("atk-def-modifiers") && !(await menue()).includes(""));
	assert.match(await pg.textContent("#rqn"), /^\d+ Themen gefunden$/);
	assert.match(await pg.textContent('#rnav a[data-r="atk-def-modifiers"] small'), /\d+ Treffer im Text/);
	// Treffer nur im Text: die Wendung wird markiert und angesprungen
	await pg.click('#rnav a[data-r="atk-def-modifiers"]');
	assert.equal(await pg.evaluate(() => location.hash), "#rules/atk-def-modifiers");
	assert.ok((await pg.$$eval("#rbody mark", (m) => m.map((x) => x.textContent))).every((x) => /damage.step/i.test(x)));
	// ue = ü, englischer Titel im deutschen Menü; Enter öffnet den ersten Treffer
	await pg.fill("#rq", "Beschwoerungen");
	assert.equal((await menue())[0], "summon-negate");
	await pg.fill("#rq", "Priority");
	await pg.press("#rq", "Enter");
	assert.equal(await pg.evaluate(() => location.hash), "#rules/priority");
	await pg.fill("#rq", "xyzzy");
	assert.equal(await pg.textContent("#rqn"), "Kein Thema gefunden");
	await pg.press("#rq", "Escape");
	assert.equal(await pg.inputValue("#rq"), "");
	assert.equal((await menue()).length, alle);
	assert.equal(await pg.textContent("#rqn"), "");
	// Das Feld bleibt beim Blättern in der Themenliste sichtbar
	await pg.setViewportSize({ width: 1280, height: 500 });
	await pg.$eval("#rnav", (n) => (n.scrollTop = n.scrollHeight));
	const [f, nv] = await pg.evaluate(() => [
		document.getElementById("rq").getBoundingClientRect().top,
		document.getElementById("rnav").getBoundingClientRect().top,
	]);
	assert.ok(f >= nv && f < nv + 20, `Suchfeld oben ${f}, Menü oben ${nv}`);
	// Taste / springt bei den Regeln ins Suchfeld des Menüs
	await pg.click("#rbody h2");
	await pg.keyboard.press("/");
	assert.equal(await pg.evaluate(() => document.activeElement.id), "rq");
	// Handy, Englisch: Feld nur im geöffneten Menü, / öffnet es; ✕ leert
	await pg.click('#glang button[data-g="en"]');
	await pg.setViewportSize({ width: 390, height: 800 });
	await pg.click("#rbody h2");
	assert.equal(await pg.isVisible("#rq"), false);
	await pg.keyboard.press("/");
	assert.equal(await pg.getAttribute("#rnav .rnt", "aria-expanded"), "true");
	assert.equal(await pg.evaluate(() => document.activeElement.id), "rq");
	await pg.keyboard.type("segoc");
	assert.equal((await menue())[0], "simultaneous-effects-go-on-chain");
	assert.match(await pg.textContent("#rqn"), /^\d+ topics found$/);
	await pg.click("#rqClear");
	assert.equal(await pg.inputValue("#rq"), "");
	assert.equal((await menue()).length, alle);
	assert.deepEqual(fehler, []);
});

test("Deutsche Kartenlinks in der FAQ: Namen ohne Anführungszeichen, Apostroph und &, keine klein geschriebenen Wörter", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	const links = (sel) => pg.$$eval(sel, (as) => as.map((a) => a.dataset.n + "=" + a.textContent));
	const de = "#flist .fitem .fsc .col[lang=de] a.x";
	await pg.goto(BASE + "#faq?i=i1");
	await bereit(pg);
	await pg.click('#glang button[data-g="both"]');
	await pg.waitForSelector(de);
	// „Sangan wird als Tribut angeboten …“: wie im Englischen verlinkt
	assert.deepEqual(await links(de), ["Sangan=Sangan", "Sangan=Sangan"]);
	// Namen mit Apostroph oder & in Anführungszeichen
	await pg.goto(BASE + "#faq?i=ise");
	await pg.waitForSelector(de);
	assert.ok((await links(de)).includes("Wrath of Neos=Neos' Zorn"));
	await pg.goto(BASE + "#faq?i=ieb");
	await pg.waitForSelector(de);
	assert.ok((await links(de)).includes("Double Tool C&D=Doppelwerkzeug S&B"));
	// Shorthand card names in German questions/scenarios use the card's alternate name.
	await pg.goto(BASE + "#faq?i=i1yb");
	await pg.waitForSelector("#flist .fitem h3 > a.x");
	assert.deepEqual(await links("#flist .fitem h3 > a.x"), [
		"Destiny HERO - Diamond Dude=Diamond Dude",
		"Allure of Darkness=Verlockung der Finsternis",
	]);
	assert.deepEqual(await links(de), ["Destiny HERO - Diamond Dude=Diamond Dude", "Allure of Darkness=Allure"]);
	// Card names in German compounds remain links (for example "Pole-Position-Schleife").
	await pg.goto(BASE + "#faq?i=i1j");
	await pg.waitForSelector("#flist .fitem h3 > a.x");
	assert.ok((await links("#flist .fitem h3 > a.x")).includes("Pole Position=Pole-Position"));
	await pg.goto(BASE + "#faq?i=i2z");
	await pg.waitForSelector(de);
	assert.ok((await links(de)).includes("Future Fusion=Future-Fusion"));
	await pg.goto(BASE + "#faq?i=if4");
	await pg.waitForSelector(de);
	assert.ok((await links(de)).includes("Light and Darkness Dragon=LADDs"));
	// Kürzel im deutschen Text
	await pg.goto(BASE + "#faq?i=i4h");
	await pg.waitForSelector(de);
	assert.ok((await links(de)).includes("Light and Darkness Dragon=LaDD"));
	// „sie verschwinden“ ist ein Verb, nicht die Karte
	await pg.goto(BASE + "#faq?i=i332");
	await pg.waitForSelector(de);
	assert.ok(!(await links(de)).some((x) => /=verschwinden$/.test(x)));
	// Klick auf einen deutschen Link öffnet die Karte
	await pg.click(de);
	await pg.waitForSelector("#list details[open]");
	// In der Karte: deutsche und englische Spalte gleich viele Links, keiner auf die Karte selbst
	await pg.goto(BASE + "#Caius%20the%20Shadow%20Monarch");
	await pg.waitForSelector("#list details[open] .sec.faq .qa");
	const d = await links("#list details[open] .sec.faq .qa .col[lang=de] a.x");
	assert.ok(
		d.some((x) => x.startsWith("Sangan=")),
		"Sangan fehlt",
	);
	assert.ok(!d.some((x) => x.startsWith("Caius the Shadow Monarch=")), "Link auf die Karte selbst");
	await pg.goto(BASE + "#Amplifier");
	await pg.waitForSelector("#list details[open] .sec.com");
	assert.ok((await links("#list details[open] .sec.com a.x")).includes("Jinzo=Jinzo"));
	assert.deepEqual(fehler, []);
});

test("Separate Regeln bei Ryko und Prohibition: DE, EN, DE+EN, Kartenlinks, alte Regel-Links, Ruling-Text-Suche", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	const block = () =>
		pg.evaluate(() => {
			const d = document.querySelector("#list details[open]");
			const h = d.querySelector(".sec.net h2.cph");
			if (!h) return null;
			const src = h.nextElementSibling;
			return {
				titel: h.textContent,
				src: src.querySelector("a").getAttribute("href"),
				li: [...src.nextElementSibling.querySelectorAll("li")].length,
				links: [...src.nextElementSibling.querySelectorAll("a.x")].map((a) => a.dataset.n),
				text: src.nextElementSibling.textContent,
			};
		});
	// Alter Direktlink auf das frühere Regelthema öffnet die Karte, die Adresse zeigt dann die Karte
	await pg.goto(BASE);
	await bereit(pg);
	await pg.click('#glang button[data-g="de"]');
	await pg.goto(BASE + "#rules/prohibition");
	await pg.waitForSelector("#list details[open] .sec.net");
	assert.equal(await pg.evaluate(() => location.hash), "#Prohibition");
	let b = await block();
	assert.equal(b.titel, "Separate Regeln");
	assert.equal(b.src, "https://edisonformat.net/rules/compendium/Prohibition");
	assert.equal(b.li, 6);
	assert.match(b.text, /zweites Mal auf den Friedhof/);
	for (const n of ["Treeborn Frog", "Future Fusion", "Blackwing Armed Wing", "Hero Blast", "Elemental HERO Neos Alius"])
		assert.ok(b.links.includes(n), n);
	await pg.click('#glang button[data-g="en"]');
	b = await block();
	assert.equal(b.titel, "Separate Rules");
	assert.equal(b.li, 6);
	assert.match(b.text, /sent to the GY a second time/);
	assert.doesNotMatch(b.text, /Friedhof/);
	await pg.click('#glang button[data-g="both"]');
	b = await block();
	assert.equal(b.titel, "Separate Regeln · Separate Rules");
	assert.equal(b.li, 12);
	// Der alte Kompendium-Link bei Neos Alius (edisonformat.net …/prohibition, dort 404) führt jetzt zur Karte
	await pg.goto(BASE + "#" + encodeURIComponent("Elemental HERO Neos Alius"));
	await pg.waitForFunction(() =>
		document.querySelector("#list details[open] summary")?.textContent.includes("Neos Alius"),
	);
	await pg.waitForSelector("#list details[open] .sec.net");
	const alius = await pg.evaluate(() => {
		const n = document.querySelector("#list details[open] .sec.net");
		return {
			karte: [...n.querySelectorAll('a.x[data-n="Prohibition"]')].map((a) => a.textContent),
			extern: n.querySelectorAll('a[href*="compendium/prohibition"]').length,
		};
	});
	assert.equal(alius.extern, 0);
	for (const x of ["📖 Prohibition", "📖 Verbot"]) assert.ok(alius.karte.includes(x), x);
	// Ryko: alter Link, ein Eintrag mit Link auf Stardust Dragon
	await pg.goto(BASE + "#rules/ryko");
	await pg.waitForFunction(() => location.hash === "#" + encodeURIComponent("Ryko, Lightsworn Hunter"));
	await pg.waitForSelector("#list details[open] .sec.net");
	b = await block();
	assert.equal(b.src, "https://edisonformat.net/rules/compendium/Ryko");
	assert.equal(b.li, 2);
	assert.ok(b.links.includes("Stardust Dragon"));
	// Die Regelthemen gibt es nicht mehr
	await pg.click('#tabs button[data-v="rules"]');
	await pg.waitForSelector("#rnav a[data-r]", { state: "attached" });
	assert.equal(await pg.$('#rnav a[data-r="ryko"], #rnav a[data-r="prohibition"]'), null);
	// FAQ-Knopf heißt wie das Regelthema „Timing verpassen“
	await pg.goto(BASE + "#rules/missing-the-timing");
	await pg.waitForSelector("#rbody .rmeta .chip.rt");
	assert.match(await pg.textContent("#rbody .rmeta .chip.rt"), /^FAQs zum Thema „Timing verpassen“ \(\d+\)$/);
	// Ruling-Text-Suche findet die Ergänzungen (ohne sie fehlt Prohibition bei „Plaguespreader Prohibited“)
	await pg.click('#tabs button[data-v="cards"]');
	await pg.click("#optT");
	if (!(await pg.isChecked("#full"))) await pg.check("#full");
	await pg.fill("#q", "Plaguespreader Prohibited");
	await pg.waitForFunction(() =>
		[...document.querySelectorAll("#list details > summary")].some((s) => /Prohibition/.test(s.textContent)),
	);
	assert.deepEqual(fehler, []);
});

test("Zusammengelegte Regelthemen: alte Links, Abschnitte, FAQ-Knöpfe, Kartenlinks (DE, EN, DE+EN)", async (t) => {
	const { pg, fehler } = await seite(t, { breite: 1280 });
	const thema = () =>
		pg.evaluate(() => ({
			hash: location.hash,
			h2: document.querySelector("#rbody h2").textContent,
			h3: [...document.querySelectorAll("#rbody .rcol[lang=de] h3")].map((h) => h.textContent),
			h3en: [...document.querySelectorAll("#rbody .rcol[lang=en] h3")].map((h) => h.textContent),
			h4: document.querySelectorAll("#rbody .rcol[lang=de] h4").length,
			chips: [...document.querySelectorAll("#rbody .rmeta .chip.rt")].map((b) => b.dataset.t),
			rl: [...document.querySelectorAll("#rbody a.rl")].map((a) => a.getAttribute("href")),
		}));
	const oeffne = async (alt, neu) => {
		await pg.goto(BASE + "#rules/" + alt);
		await pg.waitForFunction((n) => location.hash === "#rules/" + n && document.querySelector("#rbody .rcol"), neu);
		return thema();
	};
	await pg.goto(BASE);
	await bereit(pg);
	await pg.click('#glang button[data-g="both"]');
	// 1 Priorität: Aktivierungseffekte-Artikel vorn, Ablauf Schritt 0–7 hinten, kein Link mehr auf sich selbst
	let r = await oeffne("ignition-effect-priority", "priority");
	assert.equal(r.h2, "Priorität");
	assert.deepEqual(r.h3, [
		"Was ist Priorität?",
		"Priorität für Aktivierungseffekte",
		"Wird jemals angenommen, dass ich die Priorität abgegeben habe?",
		"Beeinflusst Priorität Triggereffekte?",
		"Priorität Schritt für Schritt",
	]);
	assert.deepEqual(r.h3en, [
		"What is Priority?",
		"Ignition Effect Priority",
		"Is it ever assumed I have passed Priority?",
		"Does Priority affect Trigger Effects?",
		"Priority Step by Step",
	]);
	assert.equal(r.h4, 8);
	assert.deepEqual(r.chips, ["priority"]);
	assert.deepEqual([...new Set(r.rl)], ["#rules/simultaneous-effects-go-on-chain"]);
	// Zwillingsmonster verweist jetzt auf Priorität
	r = await oeffne("gemini-monsters", "gemini-monsters");
	assert.ok(r.rl.includes("#rules/priority") && !r.rl.some((h) => /ignition/.test(h)));
	// 2 Kartentext lesen (PSCT)
	r = await oeffne("both-those-them", "conjunctions");
	assert.equal(r.h2, "Kartentext lesen (PSCT)");
	assert.deepEqual(r.h3, ["Konjunktionen", "Beide / Diese / Sie"]);
	assert.deepEqual(r.h3en, ["Conjunctions", "Both / Those / Them"]);
	assert.equal(r.h4, 4);
	assert.deepEqual(r.chips, ["conjunctions", "both-those-them"]);
	// 3 Triggereffekte im Edison-Format
	r = await oeffne("phase-dependent-mandatory-trigger-effects", "trigger-location-recognition");
	assert.equal(r.h2, "Triggereffekte im Edison-Format");
	assert.deepEqual(r.h3, ["Ort und Erkennung von Auslösern", "Phasenabhängige verpflichtende Triggereffekte"]);
	assert.deepEqual(r.chips, ["trigger-location-recognition", "phase-dependent-mandatory-trigger-effects"]);
	// 5 Infos & Kontrolle = Kontrollwechsel + Informationen behalten, beide FAQ-Knöpfe
	r = await oeffne("retaining-information", "changing-control");
	assert.equal(r.h2, "Infos & Kontrolle");
	assert.deepEqual(r.h3, ["Kontrollwechsel", "Informationen behalten"]);
	assert.deepEqual(r.h3en, ["Changing Control", "Retaining Information"]);
	assert.deepEqual(r.chips, ["changing-control", "retaining-information"]);
	// 4 Monster mit 0 ATK steht jetzt in Battle Phase & Damage Step
	r = await oeffne("0-atk-monsters", "battle-phase");
	assert.equal(r.h3.at(-1), "Monster mit 0 ATK");
	assert.equal(r.h3en.at(-1), "0 ATK Monsters");
	// 6 Kartenkürzel & Sets = Kartenkürzel + Legale Sets (Set-Gruppen als h4), je mit Quellenzeile
	r = await oeffne("legal-sets", "card-abbreviations");
	assert.equal(r.h2, "Kartenkürzel & Sets");
	assert.deepEqual(r.h3, ["Kartenkürzel", "Legale Sets"]);
	assert.deepEqual(r.h3en, ["Card Abbreviations", "Legal Sets"]);
	assert.equal(r.h4, 6);
	// eigenes FAQ-Thema „Legale Sets“ (21 FAQs zur Kartenlegalität)
	assert.deepEqual(r.chips, ["legal-sets"]);
	assert.match(await pg.textContent("#rbody .rmeta .chip.rt"), /„Legale Sets“ \(21\)/);
	const quellen = await pg.$$eval("#rbody .rcol[lang=de] p", (ps) =>
		ps.map((p) => p.textContent).filter((x) => x.startsWith("Quelle für den Abschnitt")),
	);
	assert.deepEqual(
		quellen.map((x) => x.split(":")[0]),
		["Quelle für den Abschnitt Kartenkürzel", "Quelle für den Abschnitt Legale Sets"],
	);
	// Menü: die alten Themen gibt es nicht mehr, Englisch heißt das PSCT-Thema „Reading Card Text (PSCT)“
	const weg = [
		"ignition-effect-priority",
		"both-those-them",
		"phase-dependent-mandatory-trigger-effects",
		"0-atk-monsters",
		"retaining-information",
		"legal-sets",
	];
	assert.equal(await pg.$$eval("#rnav a[data-r]", (as, w) => as.filter((a) => w.includes(a.dataset.r)).length, weg), 0);
	// Themensuche findet die früheren Themen über ihre Abschnittsüberschrift, auch in der anderen Sprache, ganz oben
	await pg.click('#glang button[data-g="de"]');
	for (const [q, id] of [
		["Changing Control", "changing-control"],
		["Monster mit 0 ATK", "battle-phase"],
		["Beide / Diese / Sie", "conjunctions"],
		["Starting Player", "end-of-turn-discard"],
		["Phase-Dependent Mandatory Trigger Effects", "trigger-location-recognition"],
		["Ignition Effect Priority", "priority"],
		["Legal Sets", "card-abbreviations"],
	]) {
		await pg.fill("#rq", q);
		assert.equal(await pg.getAttribute("#rnl a", "data-r"), id, q);
	}
	await pg.fill("#rq", "Changing Control");
	assert.equal(await pg.textContent("#rnl a small"), "Abschnitt „Changing Control“");
	await pg.fill("#rq", "");
	await pg.click('#glang button[data-g="en"]');
	await pg.goto(BASE + "#rules/conjunctions");
	await pg.waitForFunction(() => document.querySelector("#rbody h2")?.textContent === "Reading Card Text (PSCT)");
	// FAQ-Knöpfe der früheren Themen führen zum neuen Thema
	const faq = await pg.evaluate(() => {
		const i = (tg) => window.EDFAQ.items.find((x) => x.t.includes(tg)).i;
		return {
			b: i("both-those-them"),
			p: i("phase-dependent-mandatory-trigger-effects"),
			r: i("retaining-information"),
		};
	});
	for (const [i, tg, ziel] of [
		[faq.b, "both-those-them", "conjunctions"],
		[faq.p, "phase-dependent-mandatory-trigger-effects", "trigger-location-recognition"],
		[faq.r, "retaining-information", "changing-control"],
	]) {
		await pg.goto(BASE + "#faq?i=" + i);
		await pg.waitForSelector('#flist .rtg[data-t="' + tg + '"]');
		assert.equal(await pg.getAttribute('#flist .rtg[data-t="' + tg + '"]', "data-r"), ziel);
	}
	// Kompendium-Link „both-those-them“ bei Snowman Eater führt zum neuen Thema
	await pg.click('#glang button[data-g="both"]');
	await pg.goto(BASE + "#" + encodeURIComponent("Snowman Eater"));
	await pg.waitForSelector("#list details[open] .sec.net");
	assert.deepEqual(
		await pg.$$eval('#list details[open] .sec.net a.rl[data-r="conjunctions"]', (as) => as.map((a) => a.textContent)),
		["📖 Kartentext lesen (PSCT)", "📖 Reading Card Text (PSCT)"],
	);
	assert.deepEqual(fehler, []);
});

test("Regelthemen bei 901 bis 1180 px in DE+EN: Tabellen scrollen für sich, die Seite wird nicht breiter", async (t) => {
	for (const breite of [901, 1024, 1180]) {
		const { pg, fehler } = await seite(t, { breite });
		await pg.goto(BASE + "#rules");
		await bereit(pg);
		await pg.evaluate(() => window.ED_UI.set("both"));
		const ids = await pg.$$eval("#rnl a[data-r]", (a) => a.map((x) => x.dataset.r).filter(Boolean));
		assert.ok(ids.includes("conjunctions") && ids.includes("card-abbreviations"));
		const zuBreit = [];
		for (const id of ids) {
			await pg.evaluate(
				(id) =>
					new Promise((ok) => {
						addEventListener("hashchange", () => requestAnimationFrame(() => requestAnimationFrame(ok)), {
							once: true,
						});
						location.hash = "#rules/" + id;
					}),
				id,
			);
			const r = await pg.evaluate(() => ({
				ueber: document.documentElement.scrollWidth - innerWidth,
				ohneHuelle: [...document.querySelectorAll("#rbody table")].filter(
					(tb) => !tb.parentElement.classList.contains("tw"),
				).length,
			}));
			if (r.ueber > 0 || r.ohneHuelle)
				zuBreit.push(id + " (" + r.ueber + " px, " + r.ohneHuelle + " Tabellen ohne .tw)");
		}
		assert.deepEqual(zuBreit, [], breite + " px");
		assert.deepEqual(fehler, []);
	}
});

test("Eingebettet (z. B. Duellseite): nur die Karte aufgeklappt, ohne Kopf und Filter; Nachricht, ?q=, ?lang=, ?theme=", async (t) => {
	const { pg, fehler } = await seite(t);
	const ctx = pg.context();
	// Rahmen auf einer anderen Herkunft (localhost statt 127.0.0.1), wie eine fremde Duellseite
	const rahmen = async (src) => {
		await pg.goto(BASE.replace("127.0.0.1", "localhost") + "__einbett.html?src=" + encodeURIComponent(src));
		const f = await (await pg.waitForSelector("#f")).contentFrame();
		await bereit(f);
		return f;
	};
	const zustand = (f) =>
		f.evaluate(() => {
			const zu = (s) =>
				[...document.querySelectorAll(s)].every((e) => !e.offsetParent && getComputedStyle(e).position !== "fixed");
			return {
				embed: document.documentElement.classList.contains("embed"),
				kopfWeg: zu("h1") && zu("#cardsBar") && zu("footer") && zu("#tabs button[data-v]"),
				sprache: !!document.getElementById("glang").offsetParent,
				karten: [...document.querySelectorAll("#list > details")].map((d) => d.querySelector("summary").textContent),
				offen: document.querySelectorAll("#list > details[open]").length,
				mark: document.querySelectorAll("#list > details > summary mark").length,
				// Kopf sichtbar, Kartentext/PSCT/Text vor der Errata da
				ort: [
					!!document.querySelector("header").offsetParent,
					[...document.querySelectorAll("#list h2")].some((h) => /Kartentext|Card Text|PSCT/.test(h.textContent)),
				],
				hellDunkel: !!document.getElementById("thm").offsetParent,
				// sichtbar in der (ersten) Karte: Namenszeile, Springen zu, Infozeile
				teile: ["summary", ".body > .ctools", ".body > .meta"].map(
					(s) => !!document.querySelector("#list > details > " + s)?.offsetParent,
				),
			};
		});
	// 1. ?q=Name im fremden Rahmen: nur diese Karte, gleich aufgeklappt, ohne Titel, Reiter, Suche, Filter, Fusszeile
	let f = await rahmen(BASE + "?q=Gladiator%20Beast%20Equeste");
	let z = await zustand(f);
	assert.equal(z.embed, true);
	assert.equal(z.kopfWeg, true, "Kopf, Suche, Filter oder Fusszeile sichtbar");
	assert.equal(z.karten.length, 1);
	assert.match(z.karten[0], /^Gladiator Beast Equeste/);
	assert.equal(z.offen, 1);
	assert.equal(z.mark, 0, "Markierung im Namen");
	// gleich die Rulings: ohne Namenszeile und Infozeile (zeigt die Duellseite selbst); statt „Springen zu“ kurz „Zu:“ vor den Knöpfen
	assert.deepEqual(z.teile, [false, true, false]);
	// kompakt: gar kein Kopf (auch keine Sprachwahl und kein Hell/Dunkel, das gibt die Duellseite vor), kein Kartentext
	assert.deepEqual(z.ort, [false, false]);
	assert.equal(z.sprache, false, "Sprachwahl sichtbar");
	assert.equal(z.hellDunkel, false);
	assert.equal(await f.evaluate(() => window.ED_UI.g), "both");
	assert.equal(await f.evaluate(() => !!document.getElementById("embX")), false, "× ohne ?close=1");
	assert.equal(
		await f.evaluate(() => [...document.querySelectorAll("#list h2")].filter((h) => h.offsetParent).length),
		0,
		"Überschrift wie „Karten-Rulings“ sichtbar",
	);
	assert.deepEqual(
		await f.evaluate(() => [
			!!document.querySelector("#list > details .jmp > span").offsetParent &&
				document.querySelector("#list > details .jmp > span").textContent,
			document.querySelectorAll("#list > details .jmp > button").length,
			!!document.querySelector("#list > details .jmp > button").offsetParent,
		]),
		["Zu:", 4, true],
	);
	// 2. Nachricht der Duellseite: andere Karte; genauer Name zeigt nur diese (nicht Dark Magician Girl), kein neuer Verlaufseintrag
	const lang0 = await f.evaluate(() => history.length);
	await pg.evaluate(() =>
		document
			.getElementById("f")
			.contentWindow.postMessage({ type: "EDISON_RULING_QUERY", query: "Dark Magician" }, "*"),
	);
	await f.waitForFunction(() =>
		/^Dark Magician/.test(document.querySelector("#list details[open] summary")?.textContent || ""),
	);
	z = await zustand(f);
	assert.equal(z.karten.length, 1, z.karten.join(", "));
	assert.equal(z.offen, 1);
	assert.equal(await f.evaluate(() => history.length), lang0);
	assert.match(f.url(), /#Dark%20Magician$/);
	assert.deepEqual(z.teile, [false, true, false]);
	// ohne genauen Treffer mehrere Karten: dann mit Namenszeile (zum Aufklappen)
	await pg.evaluate(() =>
		document
			.getElementById("f")
			.contentWindow.postMessage({ type: "EDISON_RULING_QUERY", query: "Gladiator Beast" }, "*"),
	);
	await f.waitForFunction(() => document.querySelectorAll("#list > details").length > 1);
	z = await zustand(f);
	assert.equal(z.teile[0], true, "Namenszeile fehlt bei mehreren Karten");
	assert.deepEqual([z.ort[0], z.sprache, z.hellDunkel], [false, false, false], "Kopf bei mehreren Karten sichtbar");
	// 2b. ?close=1 (Duellseite ohne eigene Kopfzeile): × rechts in der Zeile der Sprungknöpfe, bleibt beim Scrollen oben;
	// Antippen und Esc schicken der Duellseite „schließen“
	const fx = await rahmen(BASE + "?close=1&q=Gladiator%20Beast%20Equeste");
	const xLage = () =>
		fx.evaluate(() => {
			const x = document.getElementById("embX").getBoundingClientRect(),
				j = document.querySelector("#list .ctools .jmp").getBoundingClientRect(),
				c = document.querySelector("#list .ctools").getBoundingClientRect(),
				s = document.querySelector("#list .sec").getBoundingClientRect();
			return {
				zeile: Math.abs(x.top + x.height / 2 - (j.top + j.height / 2)) <= 2,
				rechts: innerWidth - x.right <= 12 && x.left > j.right,
				oben: Math.round(c.top),
				frei: s.top >= c.bottom - 1 || scrollY > 0,
			};
		});
	assert.deepEqual(await xLage(), { zeile: true, rechts: true, oben: 0, frei: true });
	await fx.evaluate(() => window.scrollTo(0, 900));
	await fx.waitForFunction(() => scrollY > 800);
	assert.deepEqual(await xLage(), { zeile: true, rechts: true, oben: 0, frei: true }, "× nach dem Scrollen weg");
	await fx.click("#embX");
	await fx.press("body", "Escape");
	await pg.waitForFunction(() => window.got.length >= 2);
	assert.deepEqual(
		(await pg.evaluate(() => window.got)).map((d) => d && d.type),
		["EDISON_RULING_CLOSE", "EDISON_RULING_CLOSE"],
	);
	await pg.evaluate(() =>
		document.getElementById("f").contentWindow.postMessage({ type: "EDISON_RULING_QUERY", query: "Sangan" }, "*"),
	);
	await fx.waitForSelector("#list details[open] a.rl");
	f = fx;
	// 3. Regelthema und FAQ-Thema öffnen die ganze Seite in einem neuen Tab, der Rahmen bleibt bei der Karte
	const [p1] = await Promise.all([ctx.waitForEvent("page"), f.click("#list details[open] a.rl")]);
	assert.match(p1.url(), /^http:\/\/127\.0\.0\.1:\d+\/#rules\/[\w-]+$/);
	await p1.close();
	const [p2] = await Promise.all([ctx.waitForEvent("page"), f.click("#list details[open] .chip >> nth=0")]);
	assert.match(p2.url(), /^http:\/\/127\.0\.0\.1:\d+\/#faq\?tag=[\w-]+$/);
	await p2.close();
	assert.match(f.url(), /#Sangan$/);
	assert.equal((await zustand(f)).offen, 1);
	// 4. ?embed=0 im Rahmen: normale Seite, die Karte trotzdem aufgeklappt
	f = await rahmen(BASE + "?embed=0&q=Sangan");
	z = await zustand(f);
	assert.equal(z.embed, false);
	assert.equal(z.kopfWeg, false);
	assert.equal(z.offen, 1);
	// 5. ohne Rahmen: ?q= ist eine normale Suche mit aufgeklappter Karte, ähnliche Namen bleiben in der Liste
	await pg.goto(BASE + "?q=Dark%20Magician");
	await bereit(pg);
	z = await zustand(pg.mainFrame());
	assert.equal(z.embed, false);
	assert.equal(z.kopfWeg, false);
	assert.ok(z.karten.length > 1, "nur " + z.karten.length + " Karte");
	assert.equal(z.offen, 1);
	assert.deepEqual(z.teile, [true, true, true]);
	assert.deepEqual(z.ort, [true, true]);
	assert.deepEqual([z.sprache, z.hellDunkel], [true, true]);
	assert.equal(await pg.isVisible("h1"), true);
	// 6. ?embed=1 ohne Rahmen, Sprache und Farben aus der Adresse (nicht gemerkt); Nachricht vor dem Laden der Daten
	let los;
	const halt = new Promise((ok) => (los = ok));
	await pg.route(/cards-en\.js$/, async (r) => {
		await halt;
		await r.continue();
	});
	await pg.goto(BASE + "?embed=1&lang=en&theme=dark", { waitUntil: "commit" });
	await pg.waitForFunction(() => window.ED_EMB && window.ED_EMB.ok);
	await pg.evaluate(() => window.postMessage({ type: "EDISON_RULING_QUERY", query: "Sangan" }, "*"));
	await pg.waitForFunction(() => window.ED_EMB.pend === "Sangan");
	los();
	await bereit(pg);
	await pg.waitForSelector("#list details[open]");
	z = await zustand(pg.mainFrame());
	assert.equal(z.embed, true);
	assert.equal(z.kopfWeg, true);
	assert.equal(z.karten.length, 1);
	assert.match(z.karten[0], /^Sangan/);
	assert.deepEqual(
		await pg.evaluate(() => [
			window.ED_UI.g,
			document.documentElement.dataset.theme,
			localStorage.getItem("edGL"),
			localStorage.getItem("edTheme"),
		]),
		["en", "dark", null, null],
	);
	assert.equal(z.sprache, false);
	await pg.unroute(/cards-en\.js$/);
	// 7. eingebettet ohne ?lang= / ?theme=: beide Sprachen und die Farben des Geräts, nicht die gemerkte Wahl der
	// normalen Seite (die gilt dort weiter)
	await pg.evaluate(() => {
		localStorage.setItem("edGL", "de");
		localStorage.setItem("edTheme", "light");
	});
	const wahl = () => pg.evaluate(() => [window.ED_UI.g, document.documentElement.dataset.theme || ""]);
	await pg.goto(BASE + "?embed=1&q=Sangan");
	await bereit(pg);
	assert.deepEqual(await wahl(), ["both", ""]);
	await pg.goto(BASE + "?q=Sangan");
	await bereit(pg);
	assert.deepEqual(await wahl(), ["de", "light"]);
	await pg.evaluate(() => localStorage.clear());
	// Chrome meldet das blockierte autofocus des (ausgeblendeten) Suchfelds im fremden Rahmen als Fehler: kein Skriptfehler
	// (data/karte/ gibt es hier nicht, nur veröffentlicht: Das Fenster lädt dann alle Karten, der 404 gehört dazu)
	assert.deepEqual(
		fehler.filter((x) => !/Blocked autofocusing|Failed to load resource.*404/.test(x)),
		[],
	);
});

test("Eingebettet: nur die Datei der einen Karte laden (tools/karten_einzeln.py), gleiche Anzeige wie mit allen Daten", async (t) => {
	const tmp = await mkdtemp(join(tmpdir(), "karte-"));
	t.after(() => rm(tmp, { recursive: true, force: true }));
	const py = spawnSync("python3", ["-I", "-B", join(ROOT, "tools/karten_einzeln.py"), "--ziel", tmp], { encoding: "utf-8" });
	assert.equal(py.status, 0, py.stderr);
	const { pg, fehler } = await seite(t, { breite: 900 });
	let alle = 0; // Aufrufe der großen Datendateien
	await pg.route("**/data/js/*.js", (r) => (alle++, r.continue()));
	const voll = await pg.context().newPage(); // ohne data/karte/: lädt alles
	await pg.route("**/data/karte/*.js", async (r) => {
		const f = join(tmp, "data/karte", decodeURIComponent(new URL(r.request().url()).pathname.split("/").pop()));
		const body = await readFile(f).catch(() => null);
		await r.fulfill(body ? { body, contentType: TYP[".js"] } : { status: 404, body: "fehlt" });
	});
	const karte = async (p, q) => {
		await p.goto(BASE + "?embed=1&q=" + encodeURIComponent(q));
		await bereit(p);
		await p.waitForSelector("#list details[open] .body");
		return p.evaluate(() => [
			window.ED_EMB.nur || "",
			[...document.querySelectorAll("#list > details")]
				.map((d) => d.outerHTML.replace(/ data-i="\d+"/g, ""))
				.join("\n"),
		]);
	};
	for (const [q, name] of [
		["Sangan", "Sangan"],
		["Royal Oppression", "Royal Oppression"],
		["Ryko, Lightsworn Hunter", "Ryko, Lightsworn Hunter"],
		["Mystischer Raum-Taifun", "Mystical Space Typhoon"],
		["MST", "Mystical Space Typhoon"],
		["26202165", "Sangan"],
	]) {
		alle = 0;
		const [nur, a] = await karte(pg, q);
		assert.equal(nur, name, q);
		assert.equal(alle, 0, q + ": große Datendateien geladen");
		const [nurV, b] = await karte(voll, q);
		assert.equal(nurV, "");
		assert.ok(a === b, q + ": Anzeige anders als mit allen Daten");
	}
	// Kartenlink: Fenster lädt die Datei der anderen Karte, Einstellungen in der Adresse bleiben, Zurück führt zurück
	await pg.goto(BASE + "?embed=1&lang=de&q=Sangan");
	await pg.waitForSelector("#list details[open] .body");
	const n = await pg.$$eval("#list a.x", (as) => as.map((a) => a.dataset.n).find((x) => x !== "Sangan"));
	await pg.click('#list a.x[data-n="' + n + '"] >> nth=0');
	await pg.waitForFunction((x) => window.ED_EMB && window.ED_EMB.nur === x, n);
	assert.match(pg.url(), /lang=de/);
	await pg.goBack();
	await pg.waitForFunction(() => window.ED_EMB && window.ED_EMB.nur === "Sangan");
	// Nachricht der Duellseite
	await bereit(pg);
	await pg.evaluate(() => window.postMessage({ type: "EDISON_RULING_QUERY", query: "Dark Magician" }, "*"));
	await pg.waitForFunction(() => window.ED_EMB && window.ED_EMB.nur === "Dark Magician");
	// kein genauer Name: alle Karten, wie sonst auch
	await pg.goto(BASE + "?embed=1&q=Gladiator%20Beast");
	await bereit(pg);
	assert.ok((await pg.locator("#list > details").count()) > 1);
	assert.deepEqual(
		fehler.filter((x) => !/Failed to load resource.*404/.test(x)),
		[],
	);
});
