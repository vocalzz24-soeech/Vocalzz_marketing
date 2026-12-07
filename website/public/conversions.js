// Google Ads conversion tracking: counts a conversion when someone taps a WhatsApp link or a phone number.
// The Google tag (GTM-KSX477XK) is loaded in <head>; this only sends the conversion event.
(function () {
  var WHATSAPP_CLICK = "AW-18589489528/3wyfCKjmwL0dEPiylKBF";
  var PHONE_CLICK = "AW-18589489528/q355COzj6r4dEPiylKBF"; // "Click to call" (Phone call lead)
  function send(sendTo) {
    if (typeof window.gtag !== "function") return;
    window.gtag("event", "conversion", { send_to: sendTo, transport_type: "beacon" });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a[href]") : null;
    if (!a) return;
    var href = a.getAttribute("href") || "";
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(href)) send(WHATSAPP_CLICK);
    else if (/^tel:/i.test(href)) send(PHONE_CLICK);
  }, true);
})();

// Microsoft Clarity (owner, 7 Dec 2026): anonymous heatmaps and session recordings to see where visitors drop off.
// Project "Vocalzz website" (zpghqi4cwl). Masking set to Strict in Clarity settings. Loaded on every page via this file.
(function (c, l, a, r, i, t, y) {
  c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
  t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
  y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
})(window, document, "clarity", "script", "zpghqi4cwl");
