// Google Analytics 4 (owner, 25 Dec 2026): property "Vocalzz website", Measurement ID G-MDXNVY3DVZ.
// Loaded from here so every page that has this file gets it (same way as Clarity below). No personal data is sent.
(function () {
  var GA4 = "G-MDXNVY3DVZ";
  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== "function") window.gtag = function () { window.dataLayer.push(arguments); };
  var hasJs = false;
  for (var i = 0; i < window.dataLayer.length; i++) { var e = window.dataLayer[i]; if (e && e[0] === "js") { hasJs = true; break; } }
  if (!hasJs) window.gtag("js", new Date());
  var s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA4;
  document.head.appendChild(s);
  window.gtag("config", GA4);
})();

// Google Ads conversion tracking: counts a conversion when someone taps a WhatsApp link or a phone number.
// The Google tag (GTM-KSX477XK) is loaded in <head>; this only sends the conversion event.
(function () {
  var WHATSAPP_CLICK = "AW-18589489528/3wyfCKjmwL0dEPiylKBF";
  var PHONE_CLICK = "AW-18589489528/q355COzj6r4dEPiylKBF"; // "Click to call" (Phone call lead)
  function send(sendTo) {
    if (typeof window.gtag !== "function") return;
    window.gtag("event", "conversion", { send_to: sendTo, transport_type: "beacon" });
  }
  // Clarity labels (owner, 25 Dec 2026): name each tap so Clarity counts WhatsApp, Call, Directions and Reviews
  // separately (Filters → Custom events) instead of one "Outbound click". No personal data is sent.
  // Same names also go to Google Analytics 4 (owner, 25 Dec 2026; property "Vocalzz website", G-MDXNVY3DVZ,
  // added as a destination of the existing Google tag). Event name only: no personal data.
  var GA4 = "G-MDXNVY3DVZ";
  function tag(name) {
    try { if (typeof window.clarity === "function") window.clarity("event", name); } catch (err) {}
    try { if (typeof window.gtag === "function") window.gtag("event", name, { send_to: GA4 }); } catch (err) {}
  }
  window.vzTrack = tag; // used by callback.js
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a[href]") : null;
    if (!a) return;
    var href = a.getAttribute("href") || "";
    var text = (a.textContent || "").toLowerCase();
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(href)) { send(WHATSAPP_CLICK); tag(a.classList.contains("wa-float") ? "tap_whatsapp_floating" : "tap_whatsapp"); }
    else if (/^tel:/i.test(href)) { send(PHONE_CLICK); tag("tap_call"); }
    else if (/^mailto:/i.test(href)) tag("tap_email");
    else if (/google\.[a-z.]+\/maps|maps\.google\.|maps\.app\.goo\.gl|g\.page/.test(href)) tag(/review/.test(text) ? "tap_reviews" : "tap_directions");
    else if (/^https:\/\/book\.vocalzz\.com/.test(href)) tag("tap_staff_login");
    else if (/instagram\.com|facebook\.com/.test(href)) tag("tap_social");
    else if (/^https?:\/\//.test(href) && a.host !== location.host) tag("tap_other_link");
  }, true);
})();

// Microsoft Clarity (owner, 7 Dec 2026): anonymous heatmaps and session recordings to see where visitors drop off.
// Project "Vocalzz website" (zpghqi4cwl). Masking set to Strict in Clarity settings. Loaded on every page via this file.
(function (c, l, a, r, i, t, y) {
  c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
  t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
  y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
})(window, document, "clarity", "script", "zpghqi4cwl");
