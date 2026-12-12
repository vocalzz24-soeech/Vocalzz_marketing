// Server-rendered HTML pages. `html` escapes every interpolated value.
import { html, raw } from "hono/html";
import type { User } from "./auth.ts";
import { CONSULTATION, isConsultation, type ApptRow } from "./notify.ts";
import { dateToIstLocal, formatDateTime, formatTime, istDay } from "./time.ts";
import { endOf, MAX_SERIES, timeSlots } from "./schedule.ts";
import { CHANNELS, channelLabel, SOURCES, sourceLabel } from "./sources.ts";
import { clickTypeLabel, type ClickLine } from "./google-ads.ts";

// Clinic hours 10:00–20:00, Mon–Sat (matches OPEN_HOUR / CLOSE_HOUR in wrangler.toml).
const TIME_SLOTS = timeSlots(10, 20);

type H = ReturnType<typeof html>;

/** Short content hash of CSS, so /app.css can be cached for a long time and still update when CSS changes. */
export const cssVersion = (css: string) => { let h = 0; for (let i = 0; i < css.length; i++) h = (h * 31 + css.charCodeAt(i)) | 0; return (h >>> 0).toString(36); };
export const CSS = `
:root{--bg:#f4f7fb;--card:#fff;--ink:#0b1220;--muted:#5b6474;--line:#dfe6ef;--brand:#1f6fd1;--brand-ink:#fff;--bar:#0b1220;--bar-ink:#fff;--wk-bg:#fff1e6;--wk-line:#f5b27a;--wk-ink:#c2410c;--warn:#b45309;--bad:#b91c1c;--ok:#15803d}
@media (prefers-color-scheme:dark){:root{--bg:#070b14;--card:#111827;--ink:#e8eef7;--muted:#9aa6b8;--line:#243044;--brand:#5aa2f0;--brand-ink:#04101f;--bar:#000;--bar-ink:#fff;--wk-bg:#2a1608;--wk-line:#9a4d18;--wk-ink:#fdba74;--warn:#f59e0b;--bad:#f87171;--ok:#4ade80}}
*{box-sizing:border-box}body{margin:0;font:16px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
header{position:sticky;top:0;z-index:20;background:var(--bar);color:var(--bar-ink);padding:8px 12px 8px 16px;display:flex;gap:10px;align-items:center;border-bottom:3px solid var(--brand)}
.home-link{display:flex;align-items:center;gap:8px;margin-right:auto;color:var(--bar-ink);text-decoration:none;font-weight:800;letter-spacing:.02em;min-width:0;border-radius:8px;padding:4px 6px 4px 0}
.home-link img{background:#fff;border-radius:6px;padding:1px;flex:none}.home-link span{color:var(--brand);font-weight:600}
.home-link:focus-visible,.menu summary:focus-visible{outline:2px solid #fff;outline-offset:2px}
.top-book{margin:0!important;padding:7px 14px!important;font-size:15px;white-space:nowrap}
.menu{position:relative}
.menu summary{list-style:none;cursor:pointer;display:grid;place-items:center;width:44px;height:44px;border-radius:10px;border:1px solid rgba(255,255,255,.35);color:var(--bar-ink)}
.menu summary::-webkit-details-marker{display:none}
.menu summary svg{width:22px;height:22px}.menu .i-close{display:none}.menu[open] .i-open{display:none}.menu[open] .i-close{display:block}
.menu[open] summary{background:rgba(255,255,255,.12)}
.menu-panel{position:absolute;right:0;top:calc(100% + 10px);width:260px;max-width:calc(100vw - 24px);max-height:calc(100vh - 90px);max-height:calc(100dvh - 90px);overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:14px;box-shadow:0 16px 40px rgba(0,0,0,.22);padding:8px;display:flex;flex-direction:column}
.menu-panel a,.menu-panel button{display:flex;align-items:center;gap:10px;width:100%;margin:0;padding:11px 12px;border:0;border-radius:9px;background:none;color:var(--ink);font:inherit;font-weight:600;font-size:16px;text-align:left;text-decoration:none;cursor:pointer}
.menu-panel a:hover,.menu-panel button:hover{background:var(--bg)}
.menu-panel a[aria-current="page"]{background:var(--brand);color:var(--brand-ink)}
.menu-panel .sep{height:1px;background:var(--line);margin:6px 4px}
.menu-panel .label{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding:8px 12px 2px}
.menu-panel form{margin:0}.menu-panel .logout{color:var(--bad)}
@media (max-width:420px){.home-link .app-word{display:none}}
a{color:var(--brand)}.btn.small{margin:0;padding:4px 12px;font-size:14px}
main{max-width:860px;margin:0 auto;padding:16px}
h1{font-size:22px;margin:4px 0 14px}h2{font-size:18px;margin:22px 0 10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin-bottom:12px}
label{display:block;font-weight:600;font-size:14px;margin:12px 0 4px}
input,select,textarea{width:100%;font:inherit;padding:10px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink)}
input[type=checkbox],input[type=radio]{width:auto}
.btn.wa-send{background:#25d366;border-color:#25d366;color:#fff;white-space:nowrap}.btn.wa-send.secondary{background:transparent;color:var(--ok);border-color:var(--ok)}
.send-panel{border:2px solid #25d366}.send-row{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;justify-content:space-between;padding:10px 0;border-top:1px solid var(--line)}.send-row .btn{margin:0}
.send-banner{display:flex;justify-content:space-between;gap:12px;text-decoration:none;color:inherit;border:2px solid #25d366}
.msg-list{display:flex;flex-direction:column;gap:8px}
.msg-day{font-weight:800;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin:14px 0 2px}
.msg{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px 16px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.msg.pending{border-left:4px solid #25d366}
.msg-head{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}.msg-who{min-width:0}
.msg-meta{font-size:13px;margin-top:2px}
.msg-body{margin-top:6px}.msg-body summary{display:flex;gap:10px;align-items:baseline;cursor:pointer;list-style:none;font-size:14px}
.msg-body summary::-webkit-details-marker{display:none}
.msg-preview{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--ink)}
.msg-more{flex:none;font-size:13px;color:var(--brand);font-weight:600}.msg-body[open] .msg-more{display:none}.msg-body[open] .msg-preview{display:none}
.msg-full{white-space:pre-wrap;font-size:14px;background:var(--bg);border-radius:8px;padding:10px 12px}
.msg-action .btn{margin:0}
.pill{display:inline-block;font-size:12px;font-weight:700;padding:3px 10px;border-radius:99px;white-space:nowrap;border:1px solid}
.pill.ok{color:var(--ok);border-color:var(--ok)}.pill.bad{color:var(--bad);border-color:var(--bad)}.pill.wait{color:#fff;background:#d97706;border-color:#d97706}.pill.muted-pill{color:var(--muted);border-color:var(--line)}
.msg-main{min-width:0}
.repeat-box{margin-top:14px;padding:12px;border:1px solid var(--line);border-radius:10px;background:var(--bg)}.repeat-toggle{display:flex!important;gap:8px;align-items:center;margin:0!important;font-size:16px}.chips label.wk{background:var(--wk-bg);border-color:var(--wk-line)}
.day-chip.holiday{background:repeating-linear-gradient(45deg,var(--card),var(--card) 6px,var(--line) 6px,var(--line) 8px);border-style:dashed}.day-chip.holiday .dn{text-decoration:line-through;color:var(--muted)}
.sw.holiday{background:repeating-linear-gradient(45deg,var(--card),var(--card) 3px,var(--line) 3px,var(--line) 5px);border:1px dashed var(--muted)}
.holiday-badge{color:var(--bad);border-color:var(--bad)}
.followup-banner{border:2px solid var(--warn)}.followup-banner a{font-weight:700}
.continue-card{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;justify-content:space-between;border:2px dashed var(--brand)}
.stat-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:8px}.stat{background:var(--bg);border-radius:10px;padding:10px;text-align:center}.stat b{display:block;font-size:26px}
.danger-zone{margin-top:28px;border:1px solid var(--bad)}.danger-zone summary{cursor:pointer;color:var(--bad);font-weight:700;font-size:14px}.danger-zone button[disabled]{opacity:.45;cursor:not-allowed}
.locked{padding:10px;border:1px dashed var(--line);border-radius:8px;background:var(--bg);font-weight:600}
.comment{padding:10px 0;border-bottom:1px solid var(--line)}.comment-body{white-space:pre-wrap;margin-top:2px}
textarea{width:100%;font:inherit;padding:10px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink)}
.seg{display:inline-flex;border:1px solid var(--brand);border-radius:8px;overflow:hidden}.seg a{padding:4px 12px;font-size:14px;text-decoration:none;color:var(--brand)}.seg a.on{background:var(--brand);color:var(--brand-ink)}
.ev{background:var(--card);border:1px solid var(--line);border-radius:12px}
.ev.pending{border-left:4px solid #25d366}
.ev-row{display:grid;grid-template-columns:1.1fr 1.3fr 1.1fr auto;gap:6px 16px;align-items:center;padding:12px 14px;cursor:pointer;list-style:none}
.ev-row::-webkit-details-marker{display:none}
.ev-when{display:flex;flex-direction:column;line-height:1.3}.ev-when .muted{font-size:13px}
.ev-who{min-width:0;display:flex;flex-wrap:wrap;align-items:center;gap:4px 6px}
.lbl{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
.ev-kind{display:flex;flex-direction:column;align-items:flex-end;gap:6px}
.ev-toggle{font-size:13px;font-weight:700;color:var(--brand);white-space:nowrap}.ev-toggle::after{content:" ▾"}.ev[open] .ev-toggle::after{content:" ▴"}
.ev[open] .ev-toggle{color:var(--muted)}
.ev-body{border-top:1px solid var(--line);padding:12px 14px;display:flex;flex-direction:column;gap:12px}
.ev-msg{display:flex;flex-direction:column;gap:6px}
@media (max-width:760px){.ev-row{grid-template-columns:minmax(0,1fr)}.ev-kind{flex-direction:row;justify-content:space-between;align-items:center}}
@media (max-width:640px){.msg{grid-template-columns:minmax(0,1fr)}.msg-action .btn{display:block;text-align:center;white-space:normal}.msg-who .muted{display:block}}
.weeknav{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:10px}.weeknav input{width:auto;padding:6px 10px}
.week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.day-chip{display:flex;flex-direction:column;align-items:center;gap:1px;padding:8px 2px;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);text-decoration:none;text-align:center;min-width:0}
.day-chip .wd{font-size:12px;font-weight:700;color:var(--muted)}.day-chip .dn{font-size:22px;font-weight:800;line-height:1.1}.day-chip .mo{font-size:12px;color:var(--muted)}
.day-chip .cnt{font-size:11px;color:var(--muted);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
.day-chip.weekend{background:var(--wk-bg);border-color:var(--wk-line)}.day-chip.weekend .wd,.day-chip.weekend .dn{color:var(--wk-ink)}
.day-chip.today{border-width:2px;border-color:var(--brand)}
.day-chip.selected{background:var(--brand);border-color:var(--brand)}.day-chip.selected *{color:var(--brand-ink)!important}
.day-chip .cnt b{font-weight:800;color:var(--ink)}.day-chip.weekend .cnt b{color:var(--wk-ink)}@media (max-width:560px){.cnt-word{display:none}}
.legend{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px;margin:8px 0 0}.legend>span{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}.legend a{margin-left:auto}.sw{display:inline-block;width:14px;height:14px;border-radius:4px}.sw.weekend{background:var(--wk-bg);border:1px solid var(--wk-line)}
.weekend-badge{color:var(--wk-ink);border-color:var(--wk-line);background:var(--wk-bg);vertical-align:middle}
.daynav{display:grid;grid-template-columns:auto 1fr auto;gap:8px;align-items:end}.daynav .btn{margin:0}
.row{display:flex;gap:10px;flex-wrap:wrap}.row>*{flex:1 1 160px}
button,.btn{display:inline-block;font:inherit;font-weight:600;padding:10px 16px;border-radius:8px;border:1px solid var(--brand);background:var(--brand);color:var(--brand-ink);text-decoration:none;cursor:pointer;margin-top:14px}
.btn.secondary,button.secondary{background:transparent;color:var(--brand)}
button.danger{background:var(--bad);border-color:var(--bad);color:#fff}
.flash{padding:10px 14px;border-radius:8px;margin-bottom:12px;border:1px solid}
.flash.error{border-color:var(--bad);color:var(--bad)}.flash.ok{border-color:var(--ok);color:var(--ok)}
.muted{color:var(--muted);font-size:14px}
.appt{display:flex;gap:12px;align-items:flex-start;text-decoration:none;color:inherit}
.appt .time{min-width:84px;font-weight:700}
.badge{font-size:12px;padding:2px 8px;border-radius:99px;border:1px solid var(--line)}
.badge.cancelled{color:var(--bad);border-color:var(--bad)}.badge.completed{color:var(--ok);border-color:var(--ok)}.badge.no_show{color:var(--warn);border-color:var(--warn)}.badge.consult{color:var(--brand);border-color:var(--brand)}.consult-card{border-color:var(--brand)}
table{width:100%;border-collapse:collapse;font-size:14px}td,th{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:top}
.chips{display:flex;gap:8px;flex-wrap:wrap}.chips label{font-weight:400;margin:0;display:flex;gap:6px;align-items:center;border:1px solid var(--line);border-radius:99px;padding:6px 12px}
`;
const CSS_VERSION = cssVersion(CSS);

export function layout(title: string, user: User | null, body: H | string, flash?: { type: "ok" | "error"; text: string }) {
  return html`<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title} · Vocalzz Appointments</title><link rel="icon" href="/logo-mark.png" type="image/png">
<link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#0b1220">
<link rel="apple-touch-icon" href="/pwa/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Vocalzz"><meta name="apple-mobile-web-app-status-bar-style" content="black">
<link rel="stylesheet" href="/app.css?v=${CSS_VERSION}">
<script>if ("serviceWorker" in navigator) navigator.serviceWorker.register("/sw.js").catch(function () {});</script>
<meta name="turbo-cache-control" content="no-cache"><meta name="turbo-prefetch" content="false">
<script>
// Installed app only: switch pages in place (no full reload, no browser loading bar). The website in a browser is unchanged.
(function () {
  if (!(matchMedia("(display-mode: standalone)").matches || navigator.standalone)) return;
  var s = document.createElement("script"); s.src = "/vendor/turbo-8.0.12.js"; s.defer = true;
  s.onload = function () { try { Turbo.setProgressBarDelay(100000); } catch (e) {} };
  document.head.appendChild(s);
  // Downloads, uploads and pages that leave the app keep normal browser behaviour.
  function mark() {
    document.querySelectorAll('a[href$=".pdf"], a[href*="report.pdf"], a[href*="/file"], a[href^="/messages/"][href$="/send"], a[download]').forEach(function (a) { a.setAttribute("data-turbo", "false"); });
    document.querySelectorAll('form[enctype="multipart/form-data"]').forEach(function (f) { f.setAttribute("data-turbo", "false"); });
  }
  document.addEventListener("DOMContentLoaded", mark); document.addEventListener("turbo:load", mark);
})();
</script>
<style>.turbo-progress-bar{display:none!important}</style></head>
<body>
<header>
<a class="home-link" href="${user ? "/" : "/login"}" aria-label="Vocalzz Appointments: go to the schedule"><img src="/logo-mark.png" width="28" height="28" alt="">VOCALZZ <span class="app-word">Appointments</span></a>
${user ? html`<a class="btn top-book" href="/appointments/new">+ Book</a>
<details class="menu"><summary aria-label="Menu"><svg class="i-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="i-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></summary>
<nav class="menu-panel" aria-label="Main menu">
<a href="/">📅 Schedule</a>
<a href="/appointments/new">＋ Book appointment</a>
<a href="/leave">🌴 Leave</a>
<a href="/policies">📄 Policies</a>
${user.role === "admin" ? html`<div class="sep"></div><div class="label">Admin</div>
<a href="/dashboard">📊 Dashboard</a>
<a href="/seo">🔎 SEO report</a>
<a href="/ads">📈 Google Ads</a>
<a href="/callbacks">📞 Call-back requests</a>
<a href="/patients">👨‍👩‍👧 Patients</a>
<a href="/therapists">🧑‍⚕️ Therapists</a>
<a href="/bills">🧾 Bills</a>
<a href="/messages">💬 Messages</a>
<a href="/admin/whatsapp">⚙️ WhatsApp setup</a>` : ""}
<div class="sep"></div>
<a href="#" id="install-app" hidden>📲 Install the app</a>
<a class="site-link" href="https://vocalzz.com/">🌐 Website</a>
<form method="post" action="/logout"><button class="logout">↩ Log out</button></form>
</nav></details>
<script>
// Scrolling on the menu moves only the menu (overscroll-behavior: contain); scrolling beside it moves the page. Tapping outside closes it.
(function () {
  var m = document.querySelector("details.menu"); if (!m) return;
  document.addEventListener("click", function (e) { if (m.open && !m.contains(e.target)) m.open = false; });
})();
(function () {
  var link = document.getElementById("install-app"); if (!link) return;
  var standalone = matchMedia("(display-mode: standalone)").matches || navigator.standalone;
  if (standalone) return; // already running as the installed app
  var ua = navigator.userAgent, ios = /iphone|ipad|ipod/i.test(ua) || (/macintosh/i.test(ua) && "ontouchend" in document);
  var prompt = null;
  link.hidden = false; // always offered; the browser's own prompt is used when it is available
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); prompt = e; });
  window.addEventListener("appinstalled", function () { link.hidden = true; });
  link.addEventListener("click", function (e) {
    e.preventDefault();
    if (prompt) { prompt.prompt(); prompt.userChoice.then(function () { prompt = null; }); return; }
    alert(ios
      ? "To install on iPhone/iPad: open this page in Safari, tap the Share button (square with arrow), then “Add to Home Screen”."
      : "To install: tap Chrome's menu (⋮, top right), then “Install app” or “Add to Home screen”. If you don't see it, the app may already be installed: look for the Vocalzz icon on your home screen.");
  });
})();
</script>` : html`<a class="site-link" href="https://vocalzz.com/" style="color:var(--bar-ink);text-decoration:none">← Website</a>`}
</header>
<main>
${flash ? html`<div class="flash ${flash.type}">${flash.text}</div>` : ""}
${body}
</main>
<script>
(function () {
  var menu = document.querySelector("details.menu"); if (!menu) return;
  var path = location.pathname, best = null;
  menu.querySelectorAll(".menu-panel a[href^='/']").forEach(function (a) {
    var h = a.getAttribute("href");
    if ((h === "/" && path === "/") || (h !== "/" && (path === h || path.indexOf(h + "/") === 0))) { if (!best || h.length > best.getAttribute("href").length) best = a; }
  });
  if (best) best.setAttribute("aria-current", "page");
  document.addEventListener("click", function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); } });
})();
// "Website" link: same Cloudflare account on workers.dev, vocalzz.com on the real domain.
(function () {
  var h = location.hostname, site = null;
  var m = /^vocalzz-(appointments|marketing)\\./.exec(h);
  if (m) site = h.replace(m[0], "vocalzz-website.");
  else if (/(^|\\.)vocalzz\\.com$/.test(h)) site = "vocalzz.com";
  if (site) document.querySelectorAll("a.site-link").forEach(function (a) { a.href = "https://" + site + "/"; });
})();
// Small load-time note at the bottom: total time vs time spent on our server, to tell a slow app from a slow network.
(function () {
  function show(total, server) {
    var el = document.getElementById("load-time"); if (!el) return;
    el.textContent = "Loaded in " + (total / 1000).toFixed(1) + " s" + (server != null ? " (server " + (server / 1000).toFixed(2) + " s)" : "");
  }
  window.addEventListener("load", function () { setTimeout(function () {
    var n = performance.getEntriesByType("navigation")[0]; if (!n) return;
    var st = (n.serverTiming || []).filter(function (x) { return x.name === "app"; })[0];
    show(n.loadEventStart || n.duration, st ? st.duration : null);
  }, 0); });
  var t0 = 0;
  document.addEventListener("turbo:visit", function () { t0 = performance.now(); });
  document.addEventListener("turbo:load", function () {
    if (!t0) return;
    var total = performance.now() - t0; t0 = 0;
    setTimeout(function () {
      // The page request Turbo just made: its server time and how long we waited for the first byte.
      var r = performance.getEntriesByType("resource").filter(function (e) { return e.initiatorType === "fetch" && e.name.split("#")[0] === location.href.split("#")[0]; }).pop();
      if (!r) return show(total, null);
      var st = (r.serverTiming || []).filter(function (x) { return x.name === "app"; })[0];
      var el = document.getElementById("load-time"); if (!el) return;
      el.textContent = "Loaded in " + (total / 1000).toFixed(1) + " s" + (st ? " (server " + (st.duration / 1000).toFixed(2) + " s" : " (")
        + ", first byte after " + ((r.responseStart - r.startTime) / 1000).toFixed(1) + " s, download " + ((r.responseEnd - r.responseStart) / 1000).toFixed(1) + " s)";
    }, 0);
  });
})();
</script>
<div id="loading-pill" role="status" aria-live="polite" hidden style="position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:999;background:#0b1220;color:#fff;border-radius:999px;padding:9px 16px;font-size:14px;font-weight:700;box-shadow:0 6px 18px rgba(0,0,0,.25)"></div>
<script>
// Loading indicator: appears if a page or a save takes more than 0.6 s, with a seconds counter, so a slow connection is visible.
(function () {
  var pill = document.getElementById("loading-pill"), timer = null, tick = null, t0 = 0;
  function start() {
    stop(); t0 = Date.now();
    timer = setTimeout(function () {
      pill.hidden = false;
      var upd = function () { pill.textContent = "⏳ Loading… " + Math.round((Date.now() - t0) / 1000) + " s"; };
      upd(); tick = setInterval(function () {
        upd();
        if (Date.now() - t0 > 45000) return stop();
        if (Date.now() - t0 > 12000) pill.textContent = "⏳ Still loading… " + Math.round((Date.now() - t0) / 1000) + " s (slow connection?)";
      }, 1000);
    }, 600);
  }
  function stop() { clearTimeout(timer); clearInterval(tick); timer = tick = null; if (pill) pill.hidden = true; }
  function failed() { stop(); pill.hidden = false; pill.textContent = "⚠️ No connection. Check Wi-Fi and try again."; setTimeout(function () { pill.hidden = true; }, 6000); }
  document.addEventListener("turbo:visit", start);
  document.addEventListener("turbo:submit-start", start);
  document.addEventListener("turbo:load", stop);
  document.addEventListener("turbo:submit-end", stop);
  document.addEventListener("turbo:fetch-request-error", failed);
  // Without the installed app (normal browser): show it on link taps and form submits too, until the new page appears.
  if (!window.Turbo) {
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]");
      if (a && !a.target && a.origin === location.origin && !a.hasAttribute("download") && a.getAttribute("data-turbo") !== "false"
        && a.pathname.indexOf(".pdf") < 0 && a.pathname.indexOf("/file") < 0 && a.getAttribute("href").charAt(0) !== "#") start();
    });
    document.addEventListener("submit", function (e) { if (!e.defaultPrevented) start(); });
    window.addEventListener("pageshow", stop);
  }
})();
</script>
<p id="load-time" class="muted" style="text-align:center;font-size:11px;margin:16px 0 24px"></p>
</body></html>`;
}

export function loginPage(error?: string) {
  return layout("Log in", null, html`
<div class="card"><h1>Log in</h1>
<form method="post" action="/login">
<label for="login">Phone number</label><input id="login" name="login" inputmode="tel" autocomplete="username" required>
<label for="password">Password</label><input id="password" name="password" type="password" autocomplete="current-password" required>
<button>Log in</button></form></div>`, error ? { type: "error", text: error } : undefined);
}

export function setupPage(error?: string) {
  return layout("First-time setup", null, html`
<div class="card"><h1>Create the admin login</h1>
<p class="muted">This page works only once, before any login exists.</p>
<form method="post" action="/setup">
<label for="name">Your name</label><input id="name" name="name" required>
<label for="login">Phone number (used to log in)</label><input id="login" name="login" inputmode="tel" required>
<label for="password">Password (at least 8 characters)</label><input id="password" name="password" type="password" minlength="8" required>
<button>Create admin</button></form></div>`, error ? { type: "error", text: error } : undefined);
}

export interface TherapistRow { id: number; name: string; phone: string; specialty: string | null; active: number; has_login: number; deleted_at?: string | null }
export interface PatientRow { id: number; name: string; guardian_name: string | null; phone: string; whatsapp_consent: number; notes: string | null; stage?: string;
  source?: string | null; enquiry_date?: string | null; contact_channel?: string | null; hold_status?: string | null; added_on?: string | null;
  enquiry_time?: string | null; visit_pref?: string | null; journey_tag?: string | null; ad_group?: string | null; ad_click_type?: string | null; ad_match?: string | null }

/** Schedule and payment counts for one patient (Patients list). */
export interface PatientProgress { consultBooked: number; consultDone: number; sessionsBooked: number; sessionsDone: number; consultPaid: number; sessionsPaid: number; due: number; bills: number }
export const VISIT_PREFS: [string, string][] = [["clinic", "Clinic"], ["home", "Home visits"], ["online", "Online"], ["any", "Any / not sure"]];
const visitLabel = (v: string | null | undefined) => VISIT_PREFS.find(([k]) => k === v)?.[1] ?? "";
function visitField(v: string | null | undefined) {
  return html`<label for="visit_pref">Therapy wanted at</label>
<select id="visit_pref" name="visit_pref"><option value="">Not asked yet</option>${VISIT_PREFS.map(([k, l]) => html`<option value="${k}" ${k === v ? "selected" : ""}>${l}</option>`)}</select>`;
}
/** Journey tabs on the Patients page (besides All and Follow up). */
export const JOURNEY: [string, string][] = [
  ["to_book", "Consultation to book"], ["consult_booked", "Consultation booked"], ["pending", "Consult done · decision pending"],
  ["sessions_to_book", "Going ahead · sessions to book"], ["therapy", "In therapy"], ["closed", "Not going ahead"],
];
/**
 * Where the patient is, worked out from the schedule plus the manual status:
 * closed → Not going ahead; then sessions booked/done → In therapy; consultation booked → Consultation booked;
 * consultation done and "Confirmed" (stage active) → Going ahead · sessions to book; consultation done, no answer yet → decision pending;
 * otherwise (incl. "In talks") → Consultation to book. "Follow up" (hold) is shown as a note on top.
 */
export function journey(p: { stage?: string; hold_status?: string | null; journey_tag?: string | null }, g: PatientProgress | undefined): { key: string; label: string; tone: string } {
  const x = g ?? { consultBooked: 0, consultDone: 0, sessionsBooked: 0, sessionsDone: 0 } as PatientProgress;
  if (p.stage === "closed") return { key: "closed", label: "Not going ahead", tone: "cancelled" };
  // From the schedule
  let auto: { key: string; label: string; tone: string };
  if (x.sessionsDone > 0) auto = { key: "therapy", label: `In therapy · ${x.sessionsDone} session${x.sessionsDone === 1 ? "" : "s"} done${x.sessionsBooked ? ` · ${x.sessionsBooked} upcoming` : " · no upcoming session"}`, tone: x.sessionsBooked ? "completed" : "no_show" };
  else if (x.sessionsBooked > 0) auto = { key: "therapy", label: `Sessions booked (${x.sessionsBooked}) · not started yet`, tone: "consult" };
  else if (x.consultBooked > 0) auto = { key: "consult_booked", label: "Consultation booked", tone: "consult" };
  else if (p.stage === "active") auto = { key: "sessions_to_book", label: "Going ahead · sessions to book", tone: "no_show" };
  else if (x.consultDone > 0) auto = { key: "pending", label: "Consultation done · decision pending", tone: "no_show" };
  else auto = { key: "to_book", label: p.hold_status === "talking" ? "In talks · consultation to book" : "Consultation to book", tone: "no_show" };
  // A stage set by hand counts only if it is later than the schedule's
  const rank = (k: string) => JOURNEY.findIndex(([key]) => key === k);
  const tag = p.journey_tag;
  if (tag && rank(tag) > rank(auto.key)) {
    const label = JOURNEY.find(([k]) => k === tag)![1];
    return { key: tag, label, tone: tag === "therapy" ? "completed" : tag === "consult_booked" ? "consult" : "no_show" };
  }
  return auto;
}
const inr = (n: number) => `₹${Math.round(n).toLocaleString("en-IN")}`;
function paymentLine(g: PatientProgress | undefined) {
  if (!g || (!g.bills && !g.consultDone && !g.sessionsDone)) return html`<span>Payment <b>none recorded</b></span>`;
  const consult = g.consultPaid > 0 ? "paid ✓" : g.consultDone > 0 ? "not paid" : "–";
  const left = g.sessionsPaid - g.sessionsDone;
  return html`<span>Consultation <b>${consult}</b></span><span>Sessions paid <b>${g.sessionsPaid}</b> · done <b>${g.sessionsDone}</b>${g.sessionsPaid || g.sessionsDone ? html` · <b style="color:${left < 0 ? "var(--bad)" : "inherit"}">${left >= 0 ? `${left} prepaid left` : `${-left} unpaid`}</b>` : ""}</span>${g.due > 0 ? html`<span>Due <b style="color:var(--bad)">${inr(g.due)}</b></span>` : ""}`;
}

/** One conversation note about a patient (call, WhatsApp chat, visit) with an optional next follow-up date. */
export interface PatientNote { id: number; patient_id: number; body: string; next_followup: string | null; next_followup_time?: string | null; created_at: string; by_name: string | null }

const dmyDate = (d: string) => d.split("-").reverse().join("-");
/** "Follow up 27-11-2026", tagged today / overdue / in N days, relative to `today` (IST YYYY-MM-DD). */
function followupTag(next: string | null, today: string, time?: string | null) {
  if (!next) return "";
  const days = Math.round((Date.parse(`${next}T00:00:00Z`) - Date.parse(`${today}T00:00:00Z`)) / 86400000);
  const when = days === 0 ? "today" : days < 0 ? `${-days} day${days === -1 ? "" : "s"} overdue` : days === 1 ? "tomorrow" : `in ${days} days`;
  return html`<span class="badge ${days <= 0 ? "no_show" : "consult"}">Follow up ${dmyDate(next)}${time ? ` at ${time}` : ""} · ${when}</span>`;
}
/** "24-11-2026, 4:10 pm · Tanu" for a note. */
const noteWhen = (n: PatientNote) => `${formatDateTime(new Date(n.created_at))}${n.by_name ? ` · ${n.by_name}` : ""}`;

/** Shared "Add conversation note" pop-up for the Patients list and the patient page. Opened by noteButton(). */
export function noteDialog(today: string) {
  return html`<dialog id="note-dlg" class="note-dlg"><form method="post" id="note-form">
<h3 style="margin:0 0 4px">Conversation note</h3><p class="muted" id="note-who" style="margin:0 0 10px"></p>
<label for="note-body">What was discussed? (no medical details)</label>
<textarea id="note-body" name="body" required maxlength="500" rows="4" placeholder="e.g. Spoke to mother. Wants Saturday slot; will confirm after talking to father."></textarea>
<div class="row" style="gap:8px"><div><label for="note-next">Next follow-up (optional)</label><input id="note-next" name="next_followup" type="date" min="${today}"></div>
<div><label for="note-time">Time (optional)</label><input id="note-time" name="next_followup_time" type="time"></div></div>
<div class="row" style="gap:8px;margin-top:10px"><button style="flex:0 0 auto">Save note</button>
<button type="button" class="secondary" style="flex:0 0 auto" onclick="this.closest('dialog').close()">Cancel</button></div></form></dialog>
<style>.note-dlg{border:1px solid var(--line);border-radius:12px;padding:16px;width:min(92vw,480px);background:var(--card);color:var(--ink)}.note-dlg::backdrop{background:rgba(0,0,0,.4)}.note-dlg textarea{width:100%;box-sizing:border-box;font:inherit}</style>
<script>window.openNote=function(b){var d=document.getElementById("note-dlg");if(!d||!d.showModal){location.href="/patients/"+b.dataset.id+"/summary#notes";return;}
document.getElementById("note-form").action="/patients/"+b.dataset.id+"/notes";document.getElementById("note-who").textContent=b.dataset.name;
document.getElementById("note-body").value="";document.getElementById("note-next").value="";document.getElementById("note-time").value="";d.showModal();document.getElementById("note-body").focus();};</script>`;
}
const noteButton = (p: { id: number; name: string }, label = "Add note") =>
  html`<button type="button" class="secondary small" data-id="${p.id}" data-name="${p.name}" onclick="openNote(this)">${label}</button>`;

export interface DayChip { day: string; booked: number; holiday?: string }
export interface FollowUp { id: number; name: string; missed: number; lastMissed: string }

export interface DayPanel { day: string; appts: ApptRow[]; therapists: TherapistRow[]; onLeave: Set<number> }

export function schedulePage(user: User, win: { selected: string; start: string; prevStart: string; nextStart: string }, chips: DayChip[], today: string, days: DayPanel[], flash?: { type: "ok" | "error"; text: string }, pendingCount = 0, mineOnly = false, followUps: FollowUp[] = [], leaveBanner: unknown = "") {
  const day = win.selected;
  const groupsOf = (p: DayPanel) => p.therapists
    .map((t) => ({ t, list: p.appts.filter((a) => a.therapist_id === t.id) }))
    .filter((g) => !mineOnly || g.t.id === user.therapist_id)
    .sort((x, y) => Number(y.t.id === user.therapist_id) - Number(x.t.id === user.therapist_id));
  const q = (extra: string) => `/?${extra}${mineOnly ? "&mine=1" : ""}`;
  const WD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const chip = (c: DayChip) => {
    const d = new Date(`${c.day}T00:00:00Z`);
    const wd = d.getUTCDay();
    const cls = ["day-chip", wd === 0 || wd === 6 ? "weekend" : "", c.holiday ? "holiday" : "", c.day === day ? "selected" : "", c.day === today ? "today" : ""].join(" ");
    return html`<a class="${cls}" data-day="${c.day}" href="${q(`day=${c.day}&start=${win.start}`)}" aria-current="${c.day === day ? "date" : "false"}">
<span class="wd">${c.day === today ? "Today" : WD[wd]}</span><span class="dn">${d.getUTCDate()}</span><span class="mo">${MON[d.getUTCMonth()]}</span>
<span class="cnt">${c.holiday ? html`<b>Closed</b>` : c.booked ? html`<b>${c.booked}</b><span class="cnt-word"> booked</span>` : "free"}</span></a>`;
  };
  const panel = (p: DayPanel) => {
    const sel = new Date(`${p.day}T00:00:00Z`);
    const hol = chips.find((c) => c.day === p.day)?.holiday;
    const groups = groupsOf(p);
    return html`<section class="day-panel" data-day="${p.day}" ${p.day === day ? "" : "hidden"}>
<h2 style="margin-top:8px">${WD[sel.getUTCDay()]}, ${sel.getUTCDate()} ${MON[sel.getUTCMonth()]} ${sel.getUTCFullYear()}${
  sel.getUTCDay() === 0 || sel.getUTCDay() === 6 ? html` <span class="badge weekend-badge">Weekend</span>` : ""}${hol ? html` <span class="badge holiday-badge">Closed: ${hol}</span>` : ""}</h2>
${groups.length === 0 ? html`<div class="card muted">No therapists yet. ${user.role === "admin" ? html`<a href="/therapists">Add one</a>.` : ""}</div>` : ""}
${groups.map((g) => html`
<h2>${g.t.name} <span class="muted">${g.list.filter((a) => a.status === "booked").length} booked</span>${p.onLeave.has(g.t.id) ? html` <span class="badge holiday-badge">On leave</span>` : ""}</h2>
${g.list.length === 0 ? html`<div class="card muted">No appointments.</div>` : ""}
${g.list.map((a) => apptCard(a))}`)}
</section>`;
  };
  return layout("Schedule", user, html`
<h1>Schedule</h1>
${user.role === "admin" ? pendingBanner(pendingCount) : ""}
${leaveBanner}
${followUps.length ? html`<div class="card followup-banner"><strong>⚠ Follow up: ${followUps.length} patient${followUps.length === 1 ? "" : "s"} missed ${FOLLOW_UP}+ sessions in a row</strong>
<div>${followUps.slice(0, 5).map((f) => html`<a href="/patients/${f.id}/summary">${f.name}</a> <span class="muted">(${f.missed} missed)</span> `)}</div></div>` : ""}
<div class="weeknav">
<a class="btn secondary small" href="${q(`day=${win.prevStart}&start=${win.prevStart}`)}">‹ Prev week</a>
<a class="btn secondary small" href="${q(`day=${win.nextStart}&start=${win.nextStart}`)}">Next week ›</a>
<a class="btn secondary small" href="${q("")}">Today</a>
<form method="get" action="/" style="margin:0"><input type="date" name="day" value="${day}" onchange="this.form.requestSubmit ? this.form.requestSubmit() : this.form.submit()" aria-label="Jump to a date">${mineOnly ? html`<input type="hidden" name="mine" value="1">` : ""}</form>
${user.role === "therapist" ? html`<span class="seg"><a class="${mineOnly ? "" : "on"}" href="/?day=${day}&start=${win.start}">Everyone</a><a class="${mineOnly ? "on" : ""}" href="/?day=${day}&start=${win.start}&mine=1">Only my sessions</a></span>` : ""}
</div>
<div class="week">${chips.map(chip)}</div>
<p class="muted legend"><span><span class="sw weekend"></span> Sat &amp; Sun</span><span><span class="sw holiday"></span> Closed</span>${user.role === "admin" ? html`<a href="/holidays">Clinic holidays →</a>` : ""}</p>
${days.map(panel)}
<script>
// Days in this week are already on the page: switch instantly, without asking the server.
(function () {
  var chips = document.querySelectorAll(".week .day-chip[data-day]");
  var panels = document.querySelectorAll(".day-panel");
  var jump = document.querySelector('.weeknav input[name="day"]');
  chips.forEach(function (chip) {
    chip.addEventListener("click", function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      var d = chip.getAttribute("data-day");
      panels.forEach(function (p) { p.hidden = p.getAttribute("data-day") !== d; });
      chips.forEach(function (c) { var on = c === chip; c.classList.toggle("selected", on); c.setAttribute("aria-current", on ? "date" : "false"); });
      if (jump) jump.value = d;
      document.querySelectorAll(".weeknav .seg a").forEach(function (a) { a.href = a.href.replace(/day=[0-9-]+/, "day=" + d); });
      history.replaceState(null, "", chip.getAttribute("href"));
    });
  });
})();
</script>
`, flash);
}

function apptCard(a: ApptRow) {
  const start = new Date(a.start_utc);
  const end = endOf({ start, durationMin: a.duration_min, extraMin: a.extra_min });
  return html`<a class="card appt" href="/appointments/${a.id}">
<div class="time">${formatTime(start)}<div class="muted">to ${formatTime(end)}</div></div>
<div><div><strong>${a.patient_name}</strong> · ${a.service}</div>
${a.status !== "booked" ? html`<span class="badge ${a.status}">${statusLabel(a.status)}</span>` : ""}
${a.extra_min ? html`<span class="badge">+${a.extra_min} min</span>` : ""}</div></a>`;
}

export const SERVICES = [
  CONSULTATION, "Speech therapy", "Occupational therapy", "Behavioural therapy", "Special education",
  "Audiology / hearing test", "Physiotherapy", "Assessment", "Online therapy",
];

const statusLabel = (s: string) => ({ booked: "Booked", cancelled: "Cancelled", completed: "Completed", no_show: "No-show" })[s] ?? s;

export interface ApptForm { patient_id?: string; therapist_id?: string; service?: string; start?: string; duration?: string; extra?: string; notes?: string;
  repeat?: string; repeat_days?: string[]; repeat_until?: string; repeat_until_date?: string }

export function newAppointmentPage(user: User, patients: PatientRow[], therapists: TherapistRow[], defaultDuration: number, form: ApptForm = {}, error?: string, consultDuration = 30, flash?: { type: "ok" | "error"; text: string }) {
  return layout("Book appointment", user, html`
<h1>Book an appointment</h1>
${patients.length === 0 ? html`<div class="card">${user.role === "admin" ? html`Add a patient first on the <a href="/patients">Patients</a> page.` : "No patients yet. Ask the clinic admin to add the patient first."}</div>` : ""}
<form class="card" method="post" action="/appointments">
<label for="patient_id">Patient</label>
<select id="patient_id" name="patient_id" required><option value="">Choose…</option>
${patients.filter((p) => (p.stage !== "closed" && p.hold_status !== "hold") || String(p.id) === form.patient_id).map((p) => html`<option value="${p.id}" data-stage="${p.hold_status === "talking" ? "consultation" : p.stage ?? "active"}" ${String(p.id) === form.patient_id ? "selected" : ""}>${p.name}${p.guardian_name ? ` (parent: ${p.guardian_name})` : ""} · ${p.phone.slice(2)}${p.stage === "consultation" ? " · NEW: consultation first" : ""}</option>`)}
</select>
<div id="consult-hint" class="card consult-card" style="margin:8px 0 0;padding:10px 12px" hidden>New patient: book their <strong>consultation</strong> first. Regular sessions open up once the consultation is confirmed.</div>
<p class="muted">${user.role === "admin" ? html`New patient? <a href="/patients">Add them first</a>.` : "New patient? Ask the clinic admin to add them first."}</p>
${apptFields(therapists, defaultDuration, form, user.role === "therapist" ? therapists.find((t) => t.id === user.therapist_id) : undefined)}
${repeatFields(form)}
<button>Book and send WhatsApp messages</button>
</form>
<script>
(function () {
  var pick = document.getElementById("patient_id"), hint = document.getElementById("consult-hint"), svc = document.getElementById("service");
  var rep = document.getElementById("repeat"), box = rep && rep.closest(".repeat-box");
  function isNew() { var o = pick.options[pick.selectedIndex]; return !!o && o.getAttribute("data-stage") === "consultation"; }
  // Default length: consultation vs regular session, unless someone typed their own length.
  var dur = document.getElementById("duration"), touched = ${raw(form.duration ? "true" : "false")};
  dur.addEventListener("input", function () { touched = true; });
  function sync() {
    hint.hidden = !isNew();
    var consult = svc.value === "${CONSULTATION}";
    if (!touched) dur.value = consult ? "${consultDuration}" : "${defaultDuration}";
    if (box) box.hidden = consult;
    if (consult && rep && rep.checked) rep.click();
  }
  // Choosing a new patient pre-selects Consultation; the server still blocks other therapies until it is confirmed.
  pick.addEventListener("change", function () { if (isNew()) svc.value = "${CONSULTATION}"; sync(); });
  svc.addEventListener("change", sync);
  if (isNew() && !${raw(form.service ? "true" : "false")}) svc.value = "${CONSULTATION}";
  sync();
})();
</script>`, error ? { type: "error", text: error } : flash);
}

function repeatFields(form: ApptForm) {
  const on = form.repeat === "1";
  const days = new Set(form.repeat_days ?? []);
  const until = form.repeat_until ?? "month_end";
  const WD = [["1", "Mon"], ["2", "Tue"], ["3", "Wed"], ["4", "Thu"], ["5", "Fri"], ["6", "Sat"], ["0", "Sun"]];
  return html`<div class="repeat-box">
<label class="repeat-toggle"><input type="checkbox" id="repeat" name="repeat" value="1" ${on ? "checked" : ""}> <span>Repeat every week</span></label>
<div id="repeat-opts" ${on ? "" : "hidden"}>
<label>On these days</label>
<div class="chips">${WD.map(([v, l]) => html`<label class="${v === "0" || v === "6" ? "wk" : ""}"><input type="checkbox" name="repeat_days" value="${v}" ${days.has(v) ? "checked" : ""}> ${l}</label>`)}</div>
<label for="repeat_until">Until</label>
<div class="row">
<div><select id="repeat_until" name="repeat_until">
${[["month_end", "End of this month"], ["4w", "4 weeks"], ["8w", "8 weeks"], ["date", "A date I choose…"]].map(([v, l]) => html`<option value="${v}" ${v === until ? "selected" : ""}>${l}</option>`)}
</select></div>
<div id="until-date-wrap" ${until === "date" ? "" : "hidden"}><input type="date" name="repeat_until_date" value="${form.repeat_until_date ?? ""}" aria-label="Last date"></div>
</div>
<p class="muted" id="repeat-preview" style="margin:6px 0 0"></p>
<p class="muted" style="margin:4px 0 0">Same time, therapist and length each week. Dates that clash are skipped and listed after booking. The patient gets one WhatsApp message listing all dates, plus the usual reminders before each session.</p>
</div></div>
<script>
(function () {
  var cb = document.getElementById("repeat"), opts = document.getElementById("repeat-opts");
  var date = document.getElementById("date"), until = document.getElementById("repeat_until"), wrap = document.getElementById("until-date-wrap");
  var prev = document.getElementById("repeat-preview");
  var boxes = Array.prototype.slice.call(document.querySelectorAll('input[name="repeat_days"]'));
  var WD = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"], MO = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  function iso(d) { return d.toISOString().slice(0, 10); }
  function addDays(s, n) { var d = new Date(s + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return iso(d); }
  function ensureDay() {
    if (!date.value) return;
    var wd = String(new Date(date.value + "T00:00:00Z").getUTCDay());
    if (!boxes.some(function (b) { return b.checked; })) boxes.forEach(function (b) { if (b.value === wd) b.checked = true; });
  }
  function preview() {
    if (!cb.checked || !date.value) { prev.textContent = ""; return; }
    var first = date.value, last;
    if (until.value === "4w") last = addDays(first, 27);
    else if (until.value === "8w") last = addDays(first, 55);
    else if (until.value === "date") last = document.querySelector('input[name="repeat_until_date"]').value;
    else { var d = new Date(first + "T00:00:00Z"); last = iso(new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0))); }
    if (!last || last < first) { prev.textContent = "Choose a last date after the first session."; return; }
    var set = boxes.filter(function (b) { return b.checked; }).map(function (b) { return Number(b.value); });
    var out = [first];
    for (var x = addDays(first, 1); x <= last && out.length < ${MAX_SERIES}; x = addDays(x, 1)) {
      if (set.indexOf(new Date(x + "T00:00:00Z").getUTCDay()) >= 0) out.push(x);
    }
    prev.textContent = out.length + " sessions: " + out.map(function (s) { var d = new Date(s + "T00:00:00Z"); return WD[d.getUTCDay()] + " " + d.getUTCDate() + " " + MO[d.getUTCMonth()]; }).join(", ");
  }
  cb.addEventListener("change", function () { opts.hidden = !cb.checked; ensureDay(); preview(); });
  date.addEventListener("change", function () { ensureDay(); preview(); });
  until.addEventListener("change", function () { wrap.hidden = until.value !== "date"; preview(); });
  document.addEventListener("change", function (e) { if (e.target.name === "repeat_days" || e.target.name === "repeat_until_date") preview(); });
  preview();
})();
</script>`;
}

function apptFields(therapists: TherapistRow[], defaultDuration: number, form: ApptForm, lockedTo?: TherapistRow) {
  const extra = form.extra ?? "0";
  return html`
<label for="therapist_id">Therapist</label>
${lockedTo
  ? html`<input type="hidden" name="therapist_id" value="${lockedTo.id}"><div class="locked">${lockedTo.name} (you)</div>`
  : html`<select id="therapist_id" name="therapist_id" required><option value="">Choose…</option>
${therapists.filter((t) => t.active).map((t) => html`<option value="${t.id}" ${String(t.id) === form.therapist_id ? "selected" : ""}>${t.name}${t.specialty ? ` · ${t.specialty}` : ""}</option>`)}
</select>`}
<label for="service">Therapy</label>
<select id="service" name="service" required>
${SERVICES.map((s) => html`<option ${s === form.service ? "selected" : ""}>${s}</option>`)}
</select>
<div class="row">
<div><label for="date">Date</label><input id="date" name="date" type="date" value="${(form.start ?? "").slice(0, 10)}" required></div>
<div><label for="time">Time</label><select id="time" name="time" required><option value="">Choose time…</option>
${TIME_SLOTS.map((t) => html`<option value="${t.value}" ${t.value === (form.start ?? "").slice(11, 16) ? "selected" : ""}>${t.label}</option>`)}
</select></div>
<div><label for="duration">Length (minutes)</label><input id="duration" name="duration" type="number" min="15" max="180" step="5" value="${form.duration ?? String(defaultDuration)}" required></div>
</div>
<label>Extra time</label>
<div class="chips">
${["0", "10", "15"].map((v) => html`<label><input type="radio" name="extra" value="${v}" ${v === extra ? "checked" : ""}> ${v === "0" ? "None" : `+${v} min`}</label>`)}
</div>
<label for="notes">Note for the clinic (optional, no medical details)</label>
<input id="notes" name="notes" value="${form.notes ?? ""}" maxlength="200">`;
}

export interface MessageRow { id: number; appointment_id: number | null; recipient: string; to_phone: string; kind: string; body_preview: string; status: string; error: string | null; created_at: string; manual_sent_at: string | null; to_name?: string | null;
  patient_name?: string | null; guardian_name?: string | null; therapist_name?: string | null; appt_start?: string | null; appt_service?: string | null; appt_status?: string | null }

/** Not delivered automatically (WhatsApp not connected yet, or a send failed) and not yet sent by hand. */
export const needsManualSend = (m: MessageRow) => (m.status === "dry_run" || m.status === "failed") && !m.manual_sent_at;

const KIND_LABEL: Record<string, string> = {
  confirmation: "booking confirmation", reminder_24h: "day-before reminder", reminder_2h: "2-hour reminder",
  rescheduled: "new time", cancelled: "cancellation",
  series_confirmation: "weekly sessions booked", consult_confirmation: "consultation booked", series_cancelled: "weekly sessions cancelled", series_moved: "weekly sessions moved",
};
const kindLabel = (k: string) => KIND_LABEL[k] ?? k;

function statusLabel2(m: MessageRow) {
  if (m.manual_sent_at) return html`<strong style="color:var(--ok)">Sent by you</strong><br><span class="muted">${formatDateTime(new Date(m.manual_sent_at))}</span>`;
  if (m.status === "sent") return html`<strong style="color:var(--ok)">Sent automatically</strong>`;
  if (m.status === "skipped") return html`Not sent<br><span class="muted">${m.error ?? ""}</span>`;
  if (m.status === "failed") return html`<strong style="color:var(--bad)">Failed</strong>, send it yourself<br><span class="muted">${m.error ?? ""}</span>`;
  return html`<strong style="color:var(--warn)">Waiting for you to send</strong>`;
}

/** One-tap button: opens WhatsApp in the chat with this exact number, message already typed. */
export function sendButton(m: MessageRow, who: string) {
  return html`<a class="btn wa-send" href="/messages/${m.id}/send" target="_blank" rel="noopener"
    onclick="this.textContent='Opened in WhatsApp ✓';this.classList.add('secondary')">Send to ${who} on WhatsApp</a>`;
}

export interface CommentRow { id: number; body: string; created_at: string; author: string; role: string }

export function appointmentPage(user: User, a: ApptRow, messages: MessageRow[], therapists: TherapistRow[], defaultDuration: number, comments: CommentRow[], bookedBy: string | null, series: { total: number; later: number; nextMonth: string } | null, flash?: { type: "ok" | "error"; text: string }) {
  const start = new Date(a.start_utc);
  const end = endOf({ start, durationMin: a.duration_min, extraMin: a.extra_min });
  const isAdmin = user.role === "admin";
  const isOwn = user.role === "therapist" && user.therapist_id === a.therapist_id;
  return layout("Appointment", user, html`
<h1>${a.patient_name} · ${a.service}</h1>
<div class="card">
<div><strong>${formatDateTime(start)}</strong> to ${formatTime(end)} (${a.duration_min + a.extra_min} min${a.extra_min ? `, incl. +${a.extra_min}` : ""})</div>
<div>Therapist: ${a.therapist_name}</div>
<div>Contact: ${a.guardian_name ? `${a.guardian_name} (parent) · ` : ""}+${a.patient_phone}</div>
<div>Status: <span class="badge ${a.status}">${statusLabel(a.status)}</span>${a.cancel_reason ? html` <span class="muted">${a.cancel_reason}</span>` : ""}</div>
${a.notes ? html`<div class="muted">Note: ${a.notes}</div>` : ""}
${bookedBy ? html`<div class="muted">Booked by ${bookedBy}</div>` : ""}
${series ? html`<div class="muted">🔁 Part of a weekly series: ${series.total} sessions${series.later ? `, ${series.later} more after this one` : ""}</div>` : ""}
${!isAdmin ? html`<div class="muted" style="margin-top:6px">Only the clinic admin can change or cancel appointments. Add a comment below if something needs changing.</div>` : ""}
${!a.whatsapp_consent ? html`<div class="flash error" style="margin-top:10px">No WhatsApp consent recorded, so this patient gets no messages. Update it on the Patients page.</div>` : ""}
</div>
${isAdmin ? sendPanel(a, messages) : ""}
${isAdmin && isConsultation(a) && a.patient_stage === "consultation" && a.status !== "cancelled" ? html`
<div class="card consult-card"><h2 style="margin-top:0">Consultation outcome</h2>
<p class="muted" style="margin-top:0">${a.patient_name} is a new patient. Regular therapy sessions can be booked once the family confirms after this consultation.</p>
<form method="post" action="/appointments/${a.id}/consultation" class="row" style="gap:8px">
<button name="outcome" value="confirmed" style="margin:0">✓ Confirmed: book therapy sessions</button>
<button name="outcome" value="declined" class="secondary" style="margin:0" onclick="return confirm('Mark that ${a.patient_name} is not going ahead after the consultation?')">Not going ahead</button>
</form></div>` : ""}
${series && (isAdmin || isOwn) ? html`
<form class="card continue-card" method="post" action="/appointments/${a.id}/continue">
<div><strong>🔁 Continue this weekly series</strong><div class="muted">Books the same days and time for ${series.nextMonth}. Clashes and clinic holidays are skipped.</div></div>
<button class="secondary" style="margin:0">Continue for ${series.nextMonth}</button></form>` : ""}
${a.status === "booked" && (isAdmin || isOwn) ? html`
<div class="card"><h2 style="margin-top:0">After the session</h2>
<form method="post" action="/appointments/${a.id}/status" class="row">
<button name="status" value="completed" class="secondary">Mark completed</button>
<button name="status" value="no_show" class="secondary">Mark no-show</button>
</form></div>` : ""}
${isAdmin && a.status === "booked" ? html`
<details class="card"><summary><strong>Change time or therapist</strong></summary>
<form method="post" action="/appointments/${a.id}/reschedule">
${apptFields(therapists, defaultDuration, {
  therapist_id: String(a.therapist_id), service: a.service, start: dateToIstLocal(start),
  duration: String(a.duration_min), extra: String(a.extra_min), notes: a.notes ?? "",
})}
${series && series.later ? html`<label>Apply to</label>
<div class="chips"><label><input type="radio" name="scope" value="one" checked> Only this session</label>
<label><input type="radio" name="scope" value="following"> This and the ${series.later} later session${series.later === 1 ? "" : "s"}</label></div>
<p class="muted" style="margin:4px 0 0">For the whole series, later sessions move by the same amount (e.g. 1 hour later, or Monday → Tuesday) and take the new therapist and length.</p>` : ""}
<button>Save and notify both</button></form></details>
<details class="card"><summary><strong>Cancel appointment</strong></summary>
<form method="post" action="/appointments/${a.id}/cancel">
${series && series.later ? html`<label>Which sessions?</label>
<div class="chips"><label><input type="radio" name="scope" value="one" checked> Only this session</label>
<label><input type="radio" name="scope" value="following"> This and the ${series.later} later session${series.later === 1 ? "" : "s"}</label></div>` : ""}
<label for="reason">Reason (internal, optional)</label><input id="reason" name="reason" maxlength="200">
<button class="danger">Cancel and notify both</button></form></details>` : ""}
<h2>Comments</h2>
<div class="card">
${comments.length === 0 ? html`<p class="muted" style="margin-top:0">No comments yet.</p>` : ""}
${comments.map((k) => html`<div class="comment"><div><strong>${k.author}</strong> <span class="muted">${k.role === "admin" ? "admin" : "therapist"} · ${formatDateTime(new Date(k.created_at))}</span></div><div class="comment-body">${k.body}</div></div>`)}
<form method="post" action="/appointments/${a.id}/comments">
<label for="comment">Add a comment</label>
<textarea id="comment" name="body" rows="2" maxlength="500" required placeholder="e.g. Parent asked to move next week's session to the evening"></textarea>
<p class="muted" style="margin:4px 0 0">Visible to the clinic team. Keep it short and avoid sensitive medical details.</p>
<button>Add comment</button></form>
</div>
${isAdmin ? html`<h2>WhatsApp messages</h2>${messageTable(messages)}` : ""}
`, flash);
}

function sendPanel(a: ApptRow, messages: MessageRow[]) {
  const pending = messages.filter(needsManualSend);
  if (pending.length === 0) return "";
  const who = (m: MessageRow) =>
    m.to_phone === a.patient_phone ? `${a.guardian_name || a.patient_name} (patient)`
    : m.to_phone === a.therapist_phone ? `${a.therapist_name} (therapist)`
    : `+${m.to_phone}`;
  return html`<div class="card send-panel">
<h2 style="margin-top:0">Send on WhatsApp (${pending.length})</h2>
<p class="muted">WhatsApp isn't connected yet, so send these from your own WhatsApp. Each button opens the chat with that person's number and the message already typed: just tap Send.</p>
${pending.map((m) => html`<div class="send-row"><div><strong>${kindLabel(m.kind)}</strong> → ${who(m)} <span class="muted">+${m.to_phone}</span></div>${sendButton(m, who(m).replace(/ \(.*\)$/, ""))}</div>`)}
</div>`;
}

const fmtPhone = (p: string) => (p.length === 12 && p.startsWith("91") ? `+91 ${p.slice(2, 7)} ${p.slice(7)}` : `+${p}`);

function statusPill(m: MessageRow) {
  if (m.manual_sent_at) return html`<span class="pill ok" title="${formatDateTime(new Date(m.manual_sent_at))}">Sent by you · ${formatTime(new Date(m.manual_sent_at))}</span>`;
  if (m.status === "sent") return html`<span class="pill ok">Sent</span>`;
  if (m.status === "skipped") return html`<span class="pill muted-pill" title="${m.error ?? ""}">Not sent · no consent</span>`;
  if (m.status === "failed") return html`<span class="pill bad" title="${m.error ?? ""}">Failed</span>`;
  return html`<span class="pill wait">Waiting for you</span>`;
}

function dayHeading(iso: string) {
  const d = istDay(new Date(iso)), now = new Date();
  if (d === istDay(now)) return "Today";
  if (d === istDay(new Date(now.getTime() - 86_400_000))) return "Yesterday";
  return formatDateTime(new Date(iso)).replace(/, \d+:\d+ [AP]M$/, "");
}

/** Compact, mobile-friendly message list grouped by day. */
export function messageTable(messages: MessageRow[]) {
  if (messages.length === 0) return html`<div class="card muted">No messages here.</div>`;
  let lastDay = "";
  return html`<div class="msg-list">${messages.map((m) => {
    const heading = dayHeading(m.created_at);
    const showHeading = heading !== lastDay;
    lastDay = heading;
    const who = m.to_name || (m.recipient === "patient" ? "Patient" : "Therapist");
    const firstLine = m.body_preview.split("\n")[0];
    return html`${showHeading ? html`<div class="msg-day">${heading}</div>` : ""}
<div class="msg ${needsManualSend(m) ? "pending" : ""}">
  <div class="msg-main">
    <div class="msg-head">
      ${statusPill(m)}
      <span class="msg-who"><strong>${who}</strong> <span class="muted">${m.recipient} · ${fmtPhone(m.to_phone)}</span></span>
    </div>
    <div class="msg-meta muted">${kindLabel(m.kind)}${m.appointment_id ? html` · <a href="/appointments/${m.appointment_id}">appointment #${m.appointment_id}</a>` : ""} · ${formatTime(new Date(m.created_at))}</div>
    <details class="msg-body"><summary><span class="msg-preview">${firstLine}</span><span class="msg-more">Show message</span></summary><div class="msg-full">${m.body_preview}</div></details>
  </div>
  ${needsManualSend(m) ? html`<div class="msg-action">${sendButton(m, who === "Patient" || who === "Therapist" ? m.recipient : who)}</div>` : ""}
</div>`;
  })}</div>`;
}

export interface NewPatientForm { enquiry_time?: string; visit_pref?: string; name?: string; guardian_name?: string; phone?: string; whatsapp_consent?: string; notes?: string; source?: string; enquiry_date?: string; contact_channel?: string; self?: string;
  is_new?: string; therapist_id?: string; date?: string; time?: string; duration?: string }

/** "How did you hear about us?" and first-contact date, shared by the add and edit forms. */
function sourceFields(source: string | null | undefined, date: string | null | undefined, channel: string | null | undefined, time?: string | null) {
  return html`<div class="row">
<div><label for="source">How did they hear about us?</label>
<select id="source" name="source"><option value="">Not asked / not sure</option>
${SOURCES.map((s) => html`<option value="${s.key}" ${s.key === source ? "selected" : ""}>${s.label}</option>`)}
</select></div>
<div><label for="enquiry_date">First contacted us on</label><input id="enquiry_date" name="enquiry_date" type="date" value="${date ?? ""}"></div>
<div><label for="enquiry_time">At (time, optional)</label><input id="enquiry_time" name="enquiry_time" type="time" value="${time ?? ""}"></div>
</div>
<label for="contact_channel">How did they contact us?</label>
<select id="contact_channel" name="contact_channel"><option value="">Not sure</option>
${CHANNELS.map((c) => html`<option value="${c.key}" ${c.key === channel ? "selected" : ""}>${c.label}</option>`)}
</select>
<p class="muted" style="margin:4px 0 0">Used for the monthly "where new patients came from" report on the Dashboard.</p>`;
}

/** Consultation state of new patients: the next booked consultation's start (UTC ISO), or null when none is booked yet. */
export type ConsultState = Map<number, string | null>;

export function patientsPage(user: User, patients: PatientRow[], q: string, flash?: { type: "ok" | "error"; text: string }, flagged: Set<number> = new Set(),
  opts: { therapists?: TherapistRow[]; defaultDuration?: number; consultDuration?: number; consults?: ConsultState; form?: NewPatientForm; open?: boolean; view?: string; sort?: string; counts?: Record<string, number>; range?: { key: string; from?: string; to?: string };
    notes?: Map<number, PatientNote>; today?: string; progress?: Map<number, PatientProgress> } = {}) {
  const progress = opts.progress ?? new Map<number, PatientProgress>();
  const notes = opts.notes ?? new Map<number, PatientNote>();
  const today = opts.today ?? istDay(new Date());
  const f = opts.form ?? {};
  const fresh = !opts.form;
  const isNew = fresh || f.is_new === "1";
  const consults = opts.consults ?? new Map();
  const stageBadge = (p: PatientRow) => {
    if (p.stage !== "closed" && p.hold_status === "hold") return html` <span class="badge no_show">Follow up</span>`;
    const at = consults.get(p.id);
    return p.stage === "consultation" && at ? html` <span class="badge consult">Consultation ${formatDateTime(new Date(at))}</span>` : "";
  };

  return layout("Patients", user, html`
<h1>Patients</h1>
<details class="card" ${opts.open || flash?.type === "error" ? "open" : ""}><summary><strong>+ Add patient</strong></summary>
<form method="post" action="/patients">
<label for="name">Patient name</label><input id="name" name="name" required maxlength="80" value="${f.name ?? ""}">
<label style="font-weight:400;display:flex;gap:8px;align-items:center"><input type="checkbox" id="self" name="self" value="1" ${f.self ? "checked" : ""}> The patient is an adult and comes for themselves (no parent / guardian)</label>
<div id="guardian-box" ${f.self ? "hidden" : ""}>
<label for="guardian_name">Parent / guardian name (for children)</label><input id="guardian_name" name="guardian_name" maxlength="80" value="${f.guardian_name ?? ""}"></div>
<script>(function(){var c=document.getElementById("self"),b=document.getElementById("guardian-box"),g=document.getElementById("guardian_name");function s(){b.hidden=c.checked;if(c.checked)g.value="";}c.addEventListener("change",s);s();})();</script>
<label for="phone">WhatsApp number</label><input id="phone" name="phone" inputmode="tel" required placeholder="98XXXXXXXX" value="${f.phone ?? ""}">
<label style="font-weight:400;display:flex;gap:8px;align-items:center"><input type="checkbox" name="whatsapp_consent" value="1" ${fresh || f.whatsapp_consent ? "checked" : ""}>
They agreed to get appointment messages on WhatsApp</label>
<label for="notes">Admin note (optional, no medical details)</label><input id="notes" name="notes" maxlength="200" value="${f.notes ?? ""}">
${sourceFields(f.source, fresh ? istDay(new Date()) : f.enquiry_date, f.contact_channel, f.enquiry_time)}
${visitField(f.visit_pref)}
<div class="repeat-box consult-box">
<label class="repeat-toggle"><input type="checkbox" id="is_new" name="is_new" value="1" ${isNew ? "checked" : ""}> <span>New patient: first visit is a consultation</span></label>
<p class="muted" style="margin:4px 0 0">Untick only for someone who is already in therapy with us.</p>
<div id="consult-opts" ${isNew ? "" : "hidden"}>
<h3 style="margin:12px 0 0">Book the consultation</h3>
<label for="c_therapist">Consultation with</label>
<select id="c_therapist" name="therapist_id"><option value="">Choose…</option>
${(opts.therapists ?? []).filter((t) => t.active).map((t) => html`<option value="${t.id}" ${String(t.id) === f.therapist_id ? "selected" : ""}>${t.name}${t.specialty ? ` · ${t.specialty}` : ""}</option>`)}
</select>
<div class="row">
<div><label for="c_date">Date</label><input id="c_date" name="date" type="date" value="${f.date ?? ""}"></div>
<div><label for="c_time">Time</label><select id="c_time" name="time"><option value="">Choose time…</option>
${TIME_SLOTS.map((t) => html`<option value="${t.value}" ${t.value === f.time ? "selected" : ""}>${t.label}</option>`)}
</select></div>
<div><label for="c_duration">Length (minutes)</label><input id="c_duration" name="duration" type="number" min="15" max="180" step="5" value="${f.duration ?? String(opts.consultDuration ?? 30)}"></div>
</div>
<p class="muted" style="margin:6px 0 0">The parent gets a consultation message on WhatsApp, and the therapist gets one too. Don't know the time yet? Leave the date empty and book it later: the patient shows as <em>New · book consultation</em>.</p>
</div></div>
<button id="add-btn">${isNew ? "Add patient and book consultation" : "Add patient"}</button></form></details>
<script>
(function () {
  var cb = document.getElementById("is_new"), opts = document.getElementById("consult-opts"), btn = document.getElementById("add-btn");
  var date = document.getElementById("c_date"), time = document.getElementById("c_time"), who = document.getElementById("c_therapist");
  function sync() {
    opts.hidden = !cb.checked;
    var booking = cb.checked && !!date.value;
    time.required = booking; who.required = booking;
    btn.textContent = !cb.checked ? "Add patient" : booking ? "Add patient and book consultation" : "Add patient (book consultation later)";
  }
  cb.addEventListener("change", sync); date.addEventListener("change", sync); sync();
})();
</script>
${patientFilters(q, opts.view ?? "all", opts.sort ?? "newest", opts.counts ?? {}, opts.range ?? { key: "all" })}
<style>
.plist{display:flex;flex-direction:column;gap:10px;margin-top:14px}
.pcard{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 16px;align-items:start}
.pcard .pname{font-size:17px;font-weight:700;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.pcard .pname a{text-decoration:none}.pcard .pname .badge{font-size:12px;font-weight:600}
.pcard .pmeta{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:4px 18px;font-size:14px;color:var(--muted)}
.pcard .pmeta b{color:var(--ink);font-weight:600}
.pcard .pstatus{justify-self:end}.pcard .pstatus select{margin:0;padding:6px 10px;width:auto;min-width:150px}
.pcard .pactions{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;align-items:center;border-top:1px solid var(--line);padding-top:10px}
.pcard .pactions form{margin:0}.pcard .pactions .btn,.pcard .pactions button{margin:0}.pcard .pactions button.small{padding:4px 12px;font-size:14px}
.pcard .pactions .push{margin-left:auto}
.pcard .pprog{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;font-size:14px;color:var(--muted)}.pcard .pprog b{color:var(--ink)}.pcard .pprog .badge{font-size:12px;font-weight:700}
.pcard .pnote{grid-column:1/-1;background:var(--bg);border-left:3px solid var(--brand);border-radius:8px;padding:8px 10px;font-size:14px}
.pcard .pnote .ptext{white-space:pre-wrap;margin:2px 0 0;color:var(--ink)}.pcard .pnote.none{border-left-color:var(--line);color:var(--muted)}
@media (max-width:560px){.pcard{grid-template-columns:1fr}.pcard .pstatus{justify-self:start}.pcard .pactions .push{margin-left:0}}
</style>
<div class="plist">
${patients.map((p) => html`<div class="pcard">
<div class="pname"><a href="/patients/${p.id}/summary">${p.name}</a>${stageBadge(p)}${flagged.has(p.id) ? html`<span class="badge no_show">Follow up</span>` : ""}</div>
<div class="pstatus">${statusSelect(p, progress.get(p.id))}</div>
<div class="pmeta">
<span>Added <b>${p.added_on ? p.added_on.split("-").reverse().join("-") : "–"}</b></span>
${p.guardian_name ? html`<span>Parent <b>${p.guardian_name}</b></span>` : ""}
<span>WhatsApp <b>+${p.phone}</b></span>
${p.source || p.contact_channel ? html`<span>${p.source ? `via ${sourceLabel(p.source)}` : ""}${p.source && p.contact_channel ? " · " : ""}${p.contact_channel ? channelLabel(p.contact_channel) : ""}</span>` : ""}
${p.visit_pref ? html`<span>Wants <b>${visitLabel(p.visit_pref)}</b></span>` : ""}
${p.ad_group ? html`<span>Ad <b>${p.ad_group}</b> · ${clickTypeLabel(p.ad_click_type)}${p.ad_match === "confirmed" ? "" : " (likely)"}</span>` : ""}
</div>
<div class="pprog">${(() => { const j = journey(p, progress.get(p.id)); return html`<span class="badge ${j.tone}">${j.label}</span>`; })()}${paymentLine(progress.get(p.id))}</div>
${(() => { const n = notes.get(p.id); return n
    ? html`<div class="pnote"><div class="muted"><strong style="color:var(--ink)">Last conversation</strong> · ${noteWhen(n)} ${followupTag(n.next_followup, today, n.next_followup_time)}</div><p class="ptext">${n.body}</p></div>`
    : html`<div class="pnote none">No conversation noted yet.</div>`; })()}
<div class="pactions">
${noteButton(p)}
<a class="btn secondary small" href="/patients/${p.id}/summary">History</a>
<a class="btn secondary small" href="/patients/${p.id}/edit">Edit</a>
<a class="btn secondary small" href="/bills/new?patient_id=${p.id}">+ Payment / bill</a>
${journey(p, progress.get(p.id)).key === "pending" ? html`<form method="post" action="/patients/${p.id}/stage"><button class="small" name="stage" value="active">✓ Going ahead</button></form>
<form method="post" action="/patients/${p.id}/status"><button class="secondary small" name="status" value="closed">Not going ahead</button></form>` : ""}
${p.source === "google_ads" && !p.ad_group ? html`<a class="btn secondary small" href="/patients/${p.id}/ad-match">Match ad click</a>` : ""}
<form method="post" action="/patients/${p.id}/consent"><button class="secondary small" name="value" value="${p.whatsapp_consent ? "0" : "1"}" title="Tap to change">WhatsApp consent: ${p.whatsapp_consent ? "Yes" : "No"}</button></form>
${p.stage === "consultation" && !consults.get(p.id) ? html`<a class="btn secondary small" href="/patients/${p.id}/summary#consult-done">Consultation already done?</a>` : ""}
${p.stage === "closed" ? "" : p.hold_status === "talking" || p.hold_status === "hold" ? html`<a class="btn small push" href="/appointments/new?patient_id=${p.id}">Book consultation</a>` : html`<a class="btn small push" href="/appointments/new?patient_id=${p.id}">${p.stage === "consultation" && !consults.get(p.id) ? "Book consultation" : "Book"}</a>`}
</div>
</div>`)}
${patients.length === 0 ? html`<div class="card"><p class="muted" style="margin:0">No patients found.</p></div>` : ""}
</div>
${noteDialog(today)}
`, flash);
}

/** Patients list: status tabs (with counts), search, and sort. */
function patientFilters(q: string, view: string, sort: string, counts: Record<string, number>, range: { key: string; from?: string; to?: string }) {
  const VIEWS: [string, string][] = [["all", "All"], ...JOURNEY.filter(([k]) => k !== "closed"), ["followup", "Follow up"], ["closed", "Not going ahead"]];
  const RANGES: [string, string][] = [["all", "All"], ["7", "Last 7 days"], ["30", "Last 1 month"], ["90", "Last 3 months"], ["custom", "Custom dates"]];
  const keep = (extra: Record<string, string>) => {
    const p: Record<string, string> = { view, sort, added: range.key, ...(q ? { q } : {}), ...(range.key === "custom" && range.from ? { from: range.from } : {}), ...(range.key === "custom" && range.to ? { to: range.to } : {}), ...extra };
    if (p.added !== "custom") { delete p.from; delete p.to; }
    return `/patients?${new URLSearchParams(p)}`;
  };
  const dmy = (d?: string) => (d ? d.split("-").reverse().join("-") : "");
  return html`<style>.pbars{display:flex;flex-direction:column;gap:8px;width:min(100%,720px);margin:0 0 8px}
.pbars .seg{display:grid;grid-template-columns:repeat(5,1fr);width:100%}
.pbars .seg a{text-align:center;display:flex;align-items:center;justify-content:center;gap:4px;padding:8px 6px;line-height:1.2}
.pbars .seg a + a{border-left:1px solid var(--line)}
.pbars .seg.st{grid-template-columns:repeat(4,1fr)}.pbars .seg.st a:nth-child(4n+1){border-left:0}.pbars .seg.st a:nth-child(n+5){border-top:1px solid var(--line)}
@media (max-width:560px){.pbars .seg a{flex-direction:column;gap:2px;font-size:13px;padding:7px 3px}}</style>
<div class="pbars"><div class="seg st">${VIEWS.map(([v, l]) => html`<a class="${v === view ? "on" : ""}" href="${keep({ view: v, sort: v === "followup" ? "followup" : sort === "followup" ? "newest" : sort })}">${l} <span class="muted" style="${v === view ? "color:inherit" : ""}">${counts[v] ?? 0}</span></a>`)}</div>
<div class="seg" aria-label="Added on">${RANGES.map(([k, l]) => html`<a class="${k === range.key ? "on" : ""}" href="${k === "custom" ? keep({ added: "custom", from: range.from ?? "", to: range.to ?? "" }) : keep({ added: k })}">${l}</a>`)}</div></div>
${view === "followup" ? html`<p class="muted" style="font-size:13px;margin:0 0 8px">Patients with a follow-up date, soonest (and overdue) first. After you contact them, tap <strong>Add note</strong>: set the next date, or leave the date empty to take them off this list.</p>` : ""}
${range.key !== "all" && range.from ? html`<p class="muted" style="font-size:13px;margin:0 0 8px">Added between ${dmy(range.from)} and ${dmy(range.to)}</p>` : ""}
<form method="get" action="/patients" class="row" style="align-items:end">
<input type="hidden" name="view" value="${view}">
<input type="hidden" name="added" value="${range.key}">
${range.key === "custom" ? html`<div style="flex:0 0 auto"><label for="from">From</label><input id="from" type="date" name="from" value="${range.from ?? ""}"></div>
<div style="flex:0 0 auto"><label for="to">To</label><input id="to" type="date" name="to" value="${range.to ?? ""}"></div>` : ""}
<div><label for="q">Search name or phone</label><input id="q" name="q" value="${q}"></div>
<div style="flex:0 0 auto"><label for="sort">Sort by</label><select id="sort" name="sort" onchange="this.form.requestSubmit ? this.form.requestSubmit() : this.form.submit()">
<option value="newest" ${sort === "newest" ? "selected" : ""}>Newest first</option>
<option value="oldest" ${sort === "oldest" ? "selected" : ""}>Oldest first</option>
<option value="name" ${sort === "name" ? "selected" : ""}>Name (A–Z)</option>
<option value="followup" ${sort === "followup" ? "selected" : ""}>Follow-up date (soonest first)</option></select></div>
<button class="secondary">${range.key === "custom" ? "Show" : "Search"}</button></form>
${(() => {
    const p: Record<string, string> = { view, added: range.key, ...(q ? { q } : {}), ...(range.key === "custom" && range.from ? { from: range.from } : {}), ...(range.key === "custom" && range.to ? { to: range.to } : {}) };
    const url = (format: string) => `/patients/export?${new URLSearchParams({ ...p, format })}`;
    return html`<div class="row" style="align-items:center;gap:8px;margin:8px 0 4px;flex-wrap:wrap" id="export-box">
<strong style="flex:0 0 auto">Download this list:</strong>
<a class="btn secondary small" data-x href="${url("csv")}" style="flex:0 0 auto">⬇ CSV (Excel)</a>
<a class="btn secondary small" data-x href="${url("pdf")}" style="flex:0 0 auto">⬇ PDF</a>
<label style="font-weight:400;display:flex;gap:6px;align-items:center;flex:0 0 auto;margin:0"><input type="checkbox" id="x-full"> Include names and phone numbers</label>
</div>
<p class="muted" style="font-size:12px;margin:0 0 8px">Uses the filters above, oldest first. Leave names and phones out when sharing the file for analysis.</p>
<script>(function(){var c=document.getElementById("x-full");document.querySelectorAll("#export-box a[data-x]").forEach(function(a){var b=a.getAttribute("href");function s(){a.setAttribute("href",b+(c.checked?"&full=1":""));}c.addEventListener("change",s);s();});})();</script>`;
  })()}`;
}

/** Patients list: one-tap status. Changing it submits straight away. */
function statusSelect(p: PatientRow, g?: PatientProgress) {
  const j = journey(p, g);
  const cur = p.stage === "closed" ? "closed" : p.hold_status === "hold" ? "hold" : j.key;
  const opt = (v: string, l: string) => html`<option value="${v}" ${v === cur ? "selected" : ""}>${l}</option>`;
  return html`<form method="post" action="/patients/${p.id}/status" style="margin:0"><select name="status" aria-label="Status of ${p.name}" onchange="this.form.requestSubmit ? this.form.requestSubmit() : this.form.submit()">
${JOURNEY.filter(([k]) => k !== "closed").map(([k, l]) => opt(k, l))}${opt("hold", "Follow up")}${opt("closed", "Not going ahead")}${opt("auto", "↺ Reset to schedule")}</select><noscript><button class="secondary small">Save</button></noscript></form>`;
}

export function therapistsPage(user: User, therapists: TherapistRow[], flash?: { type: "ok" | "error"; text: string }) {
  return layout("Therapists", user, html`
<h1>Therapists</h1>
<details class="card" ${flash?.type === "error" ? "open" : ""}><summary><strong>+ Add therapist</strong></summary>
<form method="post" action="/therapists">
<label for="name">Name</label><input id="name" name="name" required maxlength="80">
<label for="phone">WhatsApp number</label><input id="phone" name="phone" inputmode="tel" required>
<label for="specialty">Specialty</label><input id="specialty" name="specialty" maxlength="80" placeholder="e.g. Occupational therapist">
<label for="password">Login password for the therapist (optional, at least 8 characters)</label>
<input id="password" name="password" type="password" minlength="8" autocomplete="new-password">
<p class="muted">With a password, the therapist logs in with their phone number and sees only their own schedule.</p>
<button>Add therapist</button></form></details>
<div class="card" style="overflow-x:auto"><table><tr><th>Name</th><th>Specialty</th><th>WhatsApp</th><th>Login</th><th>Active</th><th></th></tr>
${therapists.map((t) => html`<tr><td>${t.name}</td><td>${t.specialty ?? ""}</td><td>+${t.phone}</td><td>${t.has_login ? "Yes" : "No"}</td>
<td><form method="post" action="/therapists/${t.id}/active" style="margin:0"><button class="secondary" style="margin:0;padding:4px 10px" name="value" value="${t.active ? "0" : "1"}">${t.active ? "Active" : "Inactive"}</button></form></td>
<td><a class="btn secondary small" href="/therapists/${t.id}/edit">Edit</a></td></tr>`)}
</table>${therapists.length === 0 ? html`<p class="muted">No therapists yet.</p>` : ""}</div>
`, flash);
}

export function patientEditPage(user: User, p: PatientRow, flash?: { type: "ok" | "error"; text: string }, counts: DeleteCounts = { total: 0, upcoming: 0 }) {
  return layout("Edit patient", user, html`
<p><a href="/patients">← Patients</a></p>
<h1>Edit patient</h1>
<form class="card" method="post" action="/patients/${p.id}">
<label for="name">Patient name</label><input id="name" name="name" required maxlength="80" value="${p.name}">
<label style="font-weight:400;display:flex;gap:8px;align-items:center"><input type="checkbox" id="self" name="self" value="1" ${p.guardian_name ? "" : "checked"}> The patient is an adult and comes for themselves (no parent / guardian)</label>
<div id="guardian-box" ${p.guardian_name ? "" : "hidden"}>
<label for="guardian_name">Parent / guardian name (for children)</label><input id="guardian_name" name="guardian_name" maxlength="80" value="${p.guardian_name ?? ""}"></div>
<script>(function(){var c=document.getElementById("self"),b=document.getElementById("guardian-box"),g=document.getElementById("guardian_name");function s(){b.hidden=c.checked;if(c.checked)g.value="";}c.addEventListener("change",s);s();})();</script>
<label for="phone">WhatsApp number</label><input id="phone" name="phone" inputmode="tel" required value="${p.phone.slice(2)}">
<label style="font-weight:400;display:flex;gap:8px;align-items:center"><input type="checkbox" name="whatsapp_consent" value="1" ${p.whatsapp_consent ? "checked" : ""}>
They agreed to get appointment messages on WhatsApp</label>
<label for="notes">Admin note (optional, no medical details)</label><input id="notes" name="notes" maxlength="200" value="${p.notes ?? ""}">
${sourceFields(p.source, p.enquiry_date, p.contact_channel, p.enquiry_time)}
${visitField(p.visit_pref)}
<p class="muted">Changes apply to future messages. Messages already sent are not changed.</p>
<button>Save changes</button> <a class="btn secondary" href="/patients">Cancel</a>
</form>
${dangerZone("patient", p.name, `/patients/${p.id}/delete`, html`
<p>This <strong>permanently deletes</strong> ${p.name}'s record together with <strong>${counts.total} appointment${counts.total === 1 ? "" : "s"}</strong>${counts.upcoming ? html` (<strong>${counts.upcoming} upcoming</strong>)` : ""}, their WhatsApp message history and comments. It cannot be undone.</p>
${counts.upcoming ? html`<p class="flash error" style="margin:8px 0">Upcoming sessions will disappear without any message to the family or therapist. To let them know, cancel those sessions first.</p>` : ""}
<p class="muted">Use this when a family asks for their data to be deleted, or a record was added by mistake. To simply stop seeing a patient, there's no need to delete them.</p>`)}`, flash);
}

export function therapistEditPage(user: User, t: TherapistRow, flash?: { type: "ok" | "error"; text: string }, counts: DeleteCounts = { total: 0, upcoming: 0 }) {
  return layout("Edit therapist", user, html`
<p><a href="/therapists">← Therapists</a></p>
<h1>Edit therapist</h1>
<form class="card" method="post" action="/therapists/${t.id}">
<label for="name">Name</label><input id="name" name="name" required maxlength="80" value="${t.name}">
<label for="phone">WhatsApp number${t.has_login ? " (also their login)" : ""}</label><input id="phone" name="phone" inputmode="tel" required value="${t.phone.slice(2)}">
<label for="specialty">Specialty</label><input id="specialty" name="specialty" maxlength="80" value="${t.specialty ?? ""}">
<label for="password">${t.has_login ? "New login password (leave empty to keep the current one)" : "Create a login password (optional, at least 8 characters)"}</label>
<input id="password" name="password" type="password" minlength="8" autocomplete="new-password">
<p class="muted">${t.has_login ? "Setting a new password logs the therapist out of all devices." : "With a password, the therapist logs in with their phone number and sees only their own schedule."}</p>
<button>Save changes</button> <a class="btn secondary" href="/therapists">Cancel</a>
</form>
${dangerZone("therapist", t.name, `/therapists/${t.id}/delete`, html`
<p>This removes ${t.name} from the app: their name, phone number and login are erased and they can no longer log in. Their <strong>${counts.total} past session${counts.total === 1 ? "" : "s"}</strong> stay in patients' history as "Former therapist". It cannot be undone.</p>
<p class="muted">If they're only taking a break, use <strong>Inactive</strong> on the Therapists page instead.</p>`, counts.upcoming
  ? `${t.name} still has ${counts.upcoming} upcoming session${counts.upcoming === 1 ? "" : "s"}. Move them to another therapist or cancel them first.`
  : undefined)}`, flash);
}

/** Messages created together for one appointment event (e.g. the booking confirmation to patient + therapist). */
function groupMessages(messages: MessageRow[]) {
  const groups: { key: string; items: MessageRow[] }[] = [];
  for (const m of messages) {
    const g = groups.at(-1);
    const near = g && Math.abs(Date.parse(g.items[0].created_at) - Date.parse(m.created_at)) < 120_000;
    if (g && near && g.items[0].appointment_id === m.appointment_id && g.items[0].kind === m.kind) g.items.push(m);
    else groups.push({ key: `${m.appointment_id}-${m.kind}-${m.id}`, items: [m] });
  }
  return groups;
}

function shortStatus(m: MessageRow) {
  if (m.manual_sent_at || m.status === "sent") return html`<span class="pill ok">✓ Sent</span>`;
  if (m.status === "skipped") return html`<span class="pill muted-pill">No consent</span>`;
  if (m.status === "failed") return html`<span class="pill bad">Failed</span>`;
  return html`<span class="pill wait">To send</span>`;
}

/** One row per appointment event: session time, patient, therapist; messages expand on tap. */
export function messageGroups(messages: MessageRow[]) {
  if (messages.length === 0) return html`<div class="card muted">No messages here.</div>`;
  let lastDay = "";
  return html`<div class="msg-list">${groupMessages(messages).map(({ items }) => {
    const first = items[0];
    const heading = dayHeading(first.created_at);
    const showHeading = heading !== lastDay;
    lastDay = heading;
    const pending = items.filter(needsManualSend).length;
    const patientMsg = items.find((m) => m.recipient === "patient");
    const therapistMsg = items.find((m) => m.recipient === "therapist");
    const start = first.appt_start ? new Date(first.appt_start) : null;
    return html`${showHeading ? html`<div class="msg-day">${heading}</div>` : ""}
<details class="ev ${pending ? "pending" : ""}">
<summary class="ev-row">
  <div class="ev-when"><strong>${start ? formatDateTime(start).replace(/ \d{4},/, ",") : "—"}</strong>
    <span class="muted">${first.appt_service ?? ""}${first.appt_status === "cancelled" ? " · cancelled" : ""}</span></div>
  <div class="ev-who"><span class="lbl">Patient</span> <strong>${first.patient_name ?? "—"}</strong>${first.guardian_name ? html` <span class="muted">(${first.guardian_name})</span>` : ""}
    ${patientMsg ? shortStatus(patientMsg) : ""}</div>
  <div class="ev-who"><span class="lbl">Therapist</span> <strong>${first.therapist_name ?? "—"}</strong>
    ${therapistMsg ? shortStatus(therapistMsg) : ""}</div>
  <div class="ev-kind"><span class="pill muted-pill">${kindLabel(first.kind)}</span><span class="ev-toggle">View messages</span></div>
</summary>
<div class="ev-body">
${items.map((m) => html`<div class="ev-msg">
  <div class="msg-head">${statusPill(m)} <strong>To ${m.to_name || m.recipient}</strong> <span class="muted">${m.recipient} · ${fmtPhone(m.to_phone)}</span></div>
  <div class="msg-full">${m.body_preview}</div>
  ${needsManualSend(m) ? html`<div class="msg-action">${sendButton(m, m.to_name || m.recipient)}</div>` : ""}
</div>`)}
${first.appointment_id ? html`<a class="muted" href="/appointments/${first.appointment_id}">Open appointment →</a>` : ""}
</div>
</details>`;
  })}</div>`;
}

export interface DeleteCounts { total: number; upcoming: number }

/** A folded, deliberately awkward delete section: type the exact name and tick a box. */
function dangerZone(kind: string, name: string, action: string, explain: ReturnType<typeof html>, blocked?: string) {
  return html`<details class="card danger-zone">
<summary>Danger zone: delete this ${kind}</summary>
${explain}
${blocked
  ? html`<p class="flash error" style="margin:8px 0">${blocked}</p>`
  : html`<form method="post" action="${action}" class="delete-form">
<label for="confirm_name">To confirm, type the ${kind}'s name exactly: <strong>${name}</strong></label>
<input id="confirm_name" name="confirm_name" autocomplete="off" required>
<label style="font-weight:400;display:flex;gap:8px;align-items:center"><input type="checkbox" name="understand" value="1" required> I understand this cannot be undone</label>
<button class="danger" disabled data-name="${name}">Permanently delete ${kind}</button>
</form>
<script>
(function () {
  var f = document.currentScript.previousElementSibling, b = f.querySelector("button"), i = f.querySelector("input[name=confirm_name]"), c = f.querySelector("input[name=understand]");
  function check() { b.disabled = !(c.checked && i.value.trim().toLowerCase() === b.dataset.name.trim().toLowerCase()); }
  i.addEventListener("input", check); c.addEventListener("change", check);
  f.addEventListener("submit", function (e) { if (!confirm("Last check: permanently delete " + b.dataset.name + "?")) e.preventDefault(); });
})();
</script>`}
</details>`;
}

export function messagesPage(user: User, messages: MessageRow[], pendingOnly: boolean) {
  return layout("Messages", user, html`<h1>WhatsApp messages</h1>
<div class="row" style="flex:0 0 auto;gap:8px;margin-bottom:8px">
<a class="btn ${pendingOnly ? "" : "secondary"} small" style="flex:0 0 auto" href="/messages?pending=1">Waiting for you to send</a>
<a class="btn ${pendingOnly ? "secondary" : ""} small" style="flex:0 0 auto" href="/messages">All messages</a></div>
<p class="muted">${pendingOnly ? "Upcoming appointments with messages still to send from your WhatsApp." : "Recent appointment messages. Tap a row to see the messages."}</p>
${messageGroups(messages)}`);
}

export function pendingBanner(count: number) {
  if (!count) return "";
  return html`<a class="card send-banner" href="/messages?pending=1"><strong>${count} WhatsApp message${count === 1 ? "" : "s"} waiting for you to send</strong><span>Open →</span></a>`;
}

export function shiftDay(day: string, delta: number): string {
  const d = new Date(`${day}T00:00:00Z`);
  d.setUTCDate(d.getUTCDate() + delta);
  return d.toISOString().slice(0, 10);
}

const FOLLOW_UP = 2;

export function holidaysPage(user: User, rows: { day: string; name: string; booked: number }[], today: string, flash?: { type: "ok" | "error"; text: string }) {
  return layout("Clinic holidays", user, html`
<p><a href="/">← Schedule</a></p>
<h1>Clinic holidays</h1>
<p class="muted">On these days new bookings are blocked and weekly repeats skip them. Existing sessions are not cancelled automatically.</p>
<form class="card" method="post" action="/holidays">
<div class="row"><div><label for="day">Date</label><input type="date" id="day" name="day" min="${today}" required></div>
<div><label for="name">Name</label><input id="name" name="name" maxlength="60" placeholder="e.g. Diwali"></div></div>
<button>Mark clinic closed</button></form>
<div class="card" style="overflow-x:auto">
${rows.length === 0 ? html`<p class="muted" style="margin:0">No upcoming holidays.</p>` : html`<table><tr><th>Date</th><th>Name</th><th>Booked that day</th><th></th></tr>
${rows.map((h) => html`<tr><td>${formatDateTime(new Date(`${h.day}T06:30:00Z`)).replace(/, \d+:\d+ [AP]M$/, "")}</td><td>${h.name}</td>
<td>${h.booked ? html`<a href="/?day=${h.day}" style="color:var(--bad);font-weight:700">${h.booked} session${h.booked === 1 ? "" : "s"} to move</a>` : html`<span class="muted">none</span>`}</td>
<td><form method="post" action="/holidays/${h.day}/delete" style="margin:0"><button class="secondary small" style="margin:0">Remove</button></form></td></tr>`)}</table>`}
</div>`, flash);
}

export function patientSummaryPage(user: User, p: PatientRow, month: string, appts: ApptRow[], flag: FollowUp | null, flash?: { type: "ok" | "error"; text: string }, billsCard: unknown = "",
  notes: PatientNote[] = [], today: string = istDay(new Date()), therapists: TherapistRow[] = []) {
  const now = Date.now();
  const count = (st: string) => appts.filter((a) => a.status === st).length;
  const attended = count("completed"), missed = count("no_show"), cancelled = count("cancelled");
  const upcoming = appts.filter((a) => a.status === "booked" && Date.parse(a.start_utc) > now).length;
  const unmarked = appts.filter((a) => a.status === "booked" && Date.parse(a.start_utc) <= now).length;
  const [y, m] = month.split("-").map(Number);
  const label = new Date(Date.UTC(y, m - 1, 1)).toLocaleString("en-GB", { month: "long", year: "numeric", timeZone: "UTC" });
  const shift = (d: number) => { const x = new Date(Date.UTC(y, m - 1 + d, 1)); return `${x.getUTCFullYear()}-${String(x.getUTCMonth() + 1).padStart(2, "0")}`; };
  const shortMonth = (d: number) => new Date(Date.UTC(y, m - 1 + d, 1)).toLocaleString("en-GB", { month: "short", timeZone: "UTC" });
  const greetName = p.guardian_name || p.name;
  const parts = [`${attended} attended`, `${missed} missed`, `${cancelled} cancelled`].concat(upcoming ? [`${upcoming} still to come`] : []);
  const share = `Hello ${greetName}, here is ${p.name}'s session summary at Vocalzz for ${label}: ${parts.join(", ")}. Thank you for being part of the therapy journey. For any questions, just reply to this message.`;
  return layout("Patient summary", user, html`
<p><a href="/patients">← Patients</a></p>
<h1>${p.name}${p.guardian_name ? html` <span class="muted" style="font-size:16px">parent: ${p.guardian_name}</span>` : ""}</h1>
${user.role === "admin" ? html`<p class="muted" style="margin:-6px 0 12px">Came via: <strong>${sourceLabel(p.source)}</strong> · contacted us by <strong>${channelLabel(p.contact_channel)}</strong>${p.enquiry_date ? html` · first contacted us on ${p.enquiry_date.split("-").reverse().join("-")}${p.enquiry_time ? ` at ${p.enquiry_time}` : ""}` : ""} · <a href="/patients/${p.id}/edit">change</a>
${p.ad_group ? html`<br>Google ad: <strong>${p.ad_group}</strong> · ${clickTypeLabel(p.ad_click_type)} (${p.ad_match === "confirmed" ? "confirmed" : "likely, matched by time"}) · <a href="/patients/${p.id}/ad-match">change</a>` : p.source === "google_ads" ? html`<br><a href="/patients/${p.id}/ad-match">Match to an ad click</a>` : ""}</p>` : ""}
${user.role === "admin" && p.hold_status === "hold" ? html`<div class="card consult-card"><strong>Follow up</strong><p class="muted" style="margin:4px 0 8px">Contact them on the follow-up date (add a note below with the next date). Only a consultation can be booked until they confirm.</p><a class="btn" style="flex:0 0 auto" href="/appointments/new?patient_id=${p.id}">Book consultation</a></div>` : ""}
${user.role === "admin" && p.hold_status === "talking" ? html`<div class="card consult-card"><strong>In talks</strong><p class="muted" style="margin:4px 0 8px">Only a consultation can be booked until the family confirms.</p><a class="btn" style="flex:0 0 auto" href="/appointments/new?patient_id=${p.id}">Book consultation</a></div>` : ""}
${user.role === "admin" && p.stage === "consultation" && p.hold_status !== "hold" && p.hold_status !== "talking" ? html`<div class="card consult-card"><strong>New patient: consultation first</strong>
<p class="muted" style="margin:4px 0 8px">Regular sessions can be booked once the consultation is confirmed. Confirm it from the consultation appointment, or here if it happened outside the app.</p>
<div class="row" style="gap:8px;flex:0 0 auto"><a class="btn" style="flex:0 0 auto" href="/appointments/new?patient_id=${p.id}">Book consultation</a>
</div>
<details id="consult-done" style="margin-top:10px"><summary><strong>Consultation already done?</strong> <span class="muted">(outside the app, or in the past)</span></summary>
<form method="post" action="/patients/${p.id}/consult-done" style="margin-top:8px">
<div class="row"><div><label for="cd-date">Date</label><input id="cd-date" type="date" name="date" value="${today}" max="${today}" required></div>
<div><label for="cd-time">Time (optional)</label><input id="cd-time" type="time" name="time"></div>
<div><label for="cd-who">With (optional)</label><select id="cd-who" name="therapist_id"><option value="">Not recorded</option>
${therapists.filter((t) => t.active).map((t) => html`<option value="${t.id}">${t.name}</option>`)}</select></div></div>
<label for="cd-note">Note (optional, no medical details)</label><input id="cd-note" name="note" maxlength="400" placeholder="e.g. Family agreed to 2 sessions a week">
<button class="secondary">Record consultation as done and allow sessions</button></form></details><script>if(location.hash==="#consult-done"){var d=document.getElementById("consult-done");if(d){d.open=true;d.scrollIntoView();}}</script></div>` : ""}
${user.role === "admin" && p.stage === "closed" ? html`<div class="card"><strong>Did not go ahead after the consultation</strong>
<form method="post" action="/patients/${p.id}/stage" style="margin:6px 0 0"><button class="secondary" name="stage" value="consultation">Reopen as a new patient</button></form></div>` : ""}
${flag ? html`<div class="card followup-banner"><strong>⚠ Missed ${flag.missed} sessions in a row</strong> <span class="muted">(last on ${formatDateTime(new Date(flag.lastMissed))})</span>
<p style="margin:6px 0 0">A friendly check-in call or message can help. Every family's situation is different.</p>
<div class="row" style="flex:0 0 auto;gap:8px">
${p.whatsapp_consent ? html`<a class="btn wa-send" style="flex:0 0 auto" target="_blank" rel="noopener" href="https://wa.me/${p.phone}?text=${encodeURIComponent(`Hello ${greetName}, we missed ${p.name} at the last couple of sessions at Vocalzz. We hope everything is okay. Would you like us to find a time that suits you better? Just reply to this message.`)}">Message ${greetName} on WhatsApp</a>` : ""}
<a class="btn secondary" style="flex:0 0 auto" href="tel:+${p.phone}">Call ${greetName}</a>
<form method="post" action="/patients/${p.id}/followed-up" style="margin:0;flex:0 0 auto"><button class="secondary">Mark as followed up</button></form></div></div>` : ""}
${user.role === "admin" ? html`<div class="card" id="notes"><div class="row" style="align-items:center;gap:8px"><h2 style="margin:0;flex:1 1 auto">Conversations</h2><span style="flex:0 0 auto">${noteButton(p, "+ Add note")}</span></div>
${notes.length ? html`<div style="display:flex;flex-direction:column;gap:8px;margin-top:10px">${notes.map((n, i) => html`<div style="border-left:3px solid ${i ? "var(--line)" : "var(--brand)"};padding:2px 0 2px 10px">
<div class="muted" style="font-size:13px">${noteWhen(n)} ${i === 0 ? followupTag(n.next_followup, today, n.next_followup_time) : n.next_followup ? html`· follow-up was ${dmyDate(n.next_followup)}` : ""}</div>
<div style="white-space:pre-wrap">${n.body}</div></div>`)}</div>`
    : html`<p class="muted" style="margin:8px 0 0">No conversation noted yet. After each call or WhatsApp chat, add a line: what was said and when to contact them next.</p>`}</div>
${noteDialog(today)}` : ""}
<div class="weeknav"><a class="btn secondary small" href="/patients/${p.id}/summary?month=${shift(-1)}">‹ ${shortMonth(-1)}</a>
<strong style="padding:0 6px">${label}</strong>
<a class="btn secondary small" href="/patients/${p.id}/summary?month=${shift(1)}">${shortMonth(1)} ›</a></div>
<div class="stat-grid card">
<div class="stat"><b style="color:var(--ok)">${attended}</b>attended</div>
<div class="stat"><b style="color:var(--warn)">${missed}</b>missed</div>
<div class="stat"><b style="color:var(--bad)">${cancelled}</b>cancelled</div>
<div class="stat"><b>${upcoming}</b>upcoming</div>
${unmarked ? html`<div class="stat"><b class="muted">${unmarked}</b>not marked yet</div>` : ""}
</div>
${unmarked ? html`<p class="muted">${unmarked} past session${unmarked === 1 ? " is" : "s are"} still "booked". Open ${unmarked === 1 ? "it" : "them"} and mark completed or no-show so the summary is accurate.</p>` : ""}
${p.whatsapp_consent ? html`<a class="btn wa-send" target="_blank" rel="noopener" href="https://wa.me/${p.phone}?text=${encodeURIComponent(share)}">Share this summary with ${greetName} on WhatsApp</a>` : html`<p class="muted">No WhatsApp consent recorded, so sharing is off.</p>`}
${billsCard}
<h2>Sessions</h2>
${appts.length === 0 ? html`<div class="card muted">No sessions this month.</div>` : ""}
${appts.map((a) => html`<a class="card appt" href="/appointments/${a.id}">
<div class="time" style="min-width:110px">${formatDateTime(new Date(a.start_utc)).replace(/ \d{4},/, ",")}</div>
<div><div><strong>${a.service}</strong> · ${a.therapist_name}</div><span class="badge ${a.status}">${statusLabel(a.status)}</span></div></a>`)}
`, flash);
}

/** Admin banner on the schedule: new patients whose consultation is not booked yet. */
export function consultBanner(names: string[]) {
  if (!names.length) return "";
  return html`<a class="card send-banner" style="border-color:var(--brand)" href="/patients"><strong>${names.length} new patient${names.length === 1 ? "" : "s"} waiting for a consultation booking: ${names.slice(0, 3).join(", ")}${names.length > 3 ? "…" : ""}</strong><span>Open →</span></a>`;
}

/** "Match ad click" page: the ad clicks around the time a patient contacted us; tap one to link it. */
export function adMatchPage(user: User, p: PatientRow, opts: { clicks: ClickLine[]; all: ClickLine[]; error?: string; flash?: { type: "ok" | "error"; text: string } }) {
  const when = p.enquiry_date ? `${p.enquiry_date.split("-").reverse().join("-")}${p.enquiry_time ? ` at ${p.enquiry_time}` : ""}` : "";
  const hr = (h: number) => `${String(h).padStart(2, "0")}:00–${String(h + 1).padStart(2, "0")}:00`;
  const linkForm = (c: ClickLine) => html`<form method="post" action="/patients/${p.id}/ad-match" style="margin:0;display:flex;gap:6px;flex-wrap:wrap">
<input type="hidden" name="ad_group" value="${c.group}"><input type="hidden" name="ad_click_type" value="${c.type}">
<button class="small" name="ad_match" value="likely">Link (likely)</button><button class="secondary small" name="ad_match" value="confirmed">Link (patient confirmed)</button></form>`;
  return layout("Match ad click", user, html`<p><a href="/patients/${p.id}/summary">← ${p.name}</a></p>
<h1>Which ad brought ${p.name}?</h1>
${!p.enquiry_date || !p.enquiry_time ? html`<div class="card"><strong>Add the date and time they first contacted you.</strong>
<form method="post" action="/patients/${p.id}/enquiry-time" class="row" style="align-items:end;margin-top:8px">
<div><label for="d">Date</label><input id="d" type="date" name="enquiry_date" value="${p.enquiry_date ?? ""}" required></div>
<div><label for="t">Time</label><input id="t" type="time" name="enquiry_time" value="${p.enquiry_time ?? ""}" required></div>
<button style="flex:0 0 auto">Show ad clicks</button></form></div>` : html`
<p class="muted">Contacted us on <strong>${when}</strong>${p.contact_channel ? html` by <strong>${channelLabel(p.contact_channel)}</strong>` : ""}. <a href="/patients/${p.id}/ad-match?edit=1">Change time</a></p>
${opts.error ? html`<div class="flash error">Google said: ${opts.error}</div>` : ""}
${p.ad_group ? html`<div class="card"><strong>Linked now:</strong> ${p.ad_group} · ${clickTypeLabel(p.ad_click_type)} (${p.ad_match === "confirmed" ? "confirmed" : "likely"})
<form method="post" action="/patients/${p.id}/ad-match" style="margin:8px 0 0"><button class="secondary small" name="clear" value="1">Remove link</button></form></div>` : ""}
${opts.error ? "" : html`<div class="card"><h2 style="margin-top:0">Ad clicks just before they contacted you</h2>
${opts.clicks.length ? html`<div class="tbl-wrap"><table><tr><th>Hour</th><th>Ad group</th><th>Type of click</th><th class="n">Clicks</th><th></th></tr>
${opts.clicks.map((c) => html`<tr><td>${hr(c.hour)}</td><td>${c.group}</td><td>${clickTypeLabel(c.type)}</td><td class="n">${c.clicks}</td><td>${linkForm(c)}</td></tr>`)}</table></div>`
    : html`<p class="muted">No ad clicks in the 2 hours before that time. They probably found you another way (Google Maps without an ad, Instagram, a referral). You can change "How did they hear about us" on the Edit page.</p>`}
<p class="muted" style="margin:8px 0 0">Google reports clicks by the hour, not by person, so this is the most likely match, not proof. A "call button" click in the same hour as a phone call is a strong match. Pick "patient confirmed" only if they told you they saw the ad.</p></div>`}
${opts.all.length ? html`<details class="card"><summary><strong>All ad clicks that day</strong></summary><div class="tbl-wrap"><table><tr><th>Hour</th><th>Ad group</th><th>Type of click</th><th class="n">Clicks</th><th></th></tr>
${opts.all.map((c) => html`<tr><td>${hr(c.hour)}</td><td>${c.group}</td><td>${clickTypeLabel(c.type)}</td><td class="n">${c.clicks}</td><td>${linkForm(c)}</td></tr>`)}</table></div></details>` : ""}`}
`, opts.flash);
}
