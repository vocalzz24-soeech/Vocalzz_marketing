// "Request a call back" (owner, 10 Dec 2026). Any button with data-cb="<topic>" opens a small form.
// The request goes to the booking app (book.vocalzz.com/api/callback). Tapping "Call me back" is the consent.
(function () {
  var API = "https://book.vocalzz.com/api/callback";
  var WA = "https://wa.me/919910671188?text=" + encodeURIComponent("Hi Vocalzz, I'd like to know more.");
  var TOPICS = [["late_talker", "Child not talking yet"], ["speech", "Unclear speech"], ["stammering", "Stammering"],
    ["ot", "OT / sensory"], ["adult", "Adult"], ["home", "Therapy at home"], ["other", "Other"]];
  var TIMES = [["asap", "As soon as possible"], ["evening", "This evening"], ["morning", "Tomorrow morning"]];
  var CONSENT = 'By tapping "Call me back", you agree that Vocalzz may call or WhatsApp you about this enquiry.';

  // Remember an ad click for this visit, so a request from a later page still counts as "from Google ad".
  try {
    var q = new URLSearchParams(location.search);
    var g = q.get("gclid") || q.get("gbraid") || q.get("wbraid");
    if (g) sessionStorage.setItem("vz_gclid", g);
    if (g || q.get("gad_source")) sessionStorage.setItem("vz_ad", "1");
  } catch (e) { /* private mode */ }
  function stored(k) { try { return sessionStorage.getItem(k) || ""; } catch (e) { return ""; } }

  function inHours() { // Mon–Sat, 10 am–8 pm IST
    var ist = new Date(Date.now() + (330 + new Date().getTimezoneOffset()) * 60000);
    var d = ist.getDay(), h = ist.getHours();
    return d !== 0 && h >= 10 && h < 20;
  }
  function el(tag, attrs, html) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (html != null) e.innerHTML = html; return e; }
  function chips(name, list, sel) {
    return '<div class="cb-chips" role="radiogroup">' + list.map(function (t) {
      return '<label class="cb-chip"><input type="radio" name="' + name + '" value="' + t[0] + '"' + (t[0] === sel ? " checked" : "") + '><span>' + t[1] + "</span></label>";
    }).join("") + "</div>";
  }

  var sheet, lastBtn;
  function track(n) { // Clarity + Google Analytics label (see conversions.js); no personal data
    try { if (window.vzTrack) window.vzTrack(n); else if (window.clarity) window.clarity("event", n); } catch (e) {}
  }
  function close() { if (!sheet) return; sheet.remove(); sheet = null; document.body.classList.remove("cb-open"); if (lastBtn) lastBtn.focus(); }
  function open(topic, btn) {
    lastBtn = btn; close();
    track("callback_open");
    var when = inHours() ? "Usually within 15 minutes · Mon–Sat, 10 am–8 pm" : "We're closed now: we'll call first thing next morning (Mon–Sat, 10 am–8 pm)";
    sheet = el("div", { class: "cb-wrap", role: "dialog", "aria-modal": "true", "aria-labelledby": "cb-title" },
      '<div class="cb-dim" data-close></div><form class="cb-sheet" novalidate>' +
      '<button type="button" class="cb-x" data-close aria-label="Close">✕</button>' +
      '<h2 id="cb-title">We\'ll call you back 📞</h2><p class="cb-sub">' + when + "</p>" +
      '<label class="cb-l" for="cb-phone">Your mobile number</label>' +
      '<input id="cb-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="98765 43210" required>' +
      '<p class="cb-err" hidden></p>' +
      '<p class="cb-l">What is it about?</p>' + chips("topic", TOPICS, topic) +
      '<p class="cb-l">Best time to call</p>' + chips("best_time", TIMES, "asap") +
      '<input class="cb-hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<p class="cb-consent">' + CONSENT + " We never share your number.</p>" +
      '<button class="cb-go" type="submit">Call me back</button>' +
      '<a class="cb-alt" href="' + WA + '" target="_blank" rel="noopener">or 💬 WhatsApp us instead</a></form>');
    document.body.appendChild(sheet); document.body.classList.add("cb-open");
    sheet.addEventListener("click", function (e) { if (e.target.hasAttribute && e.target.hasAttribute("data-close")) close(); });
    sheet.querySelector("form").addEventListener("submit", submit);
    setTimeout(function () { var i = document.getElementById("cb-phone"); if (i) i.focus(); }, 50);
  }
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });

  function submit(e) {
    e.preventDefault();
    var f = e.target, err = f.querySelector(".cb-err"), go = f.querySelector(".cb-go");
    var digits = (f.phone.value || "").replace(/\D/g, "").replace(/^(91|0)(?=\d{10}$)/, "");
    if (!/^[6-9]\d{9}$/.test(digits)) { err.textContent = "Please enter a valid 10-digit mobile number."; err.hidden = false; f.phone.focus(); return; }
    err.hidden = true; go.disabled = true; go.textContent = "Sending…";
    var topic = (f.querySelector('input[name="topic"]:checked') || {}).value || "";
    var best = (f.querySelector('input[name="best_time"]:checked') || {}).value || "asap";
    var body = { phone: digits, topic: topic, best_time: best, page: location.pathname, gclid: stored("vz_gclid"), from_ad: stored("vz_ad"), website: f.website.value, consent: "yes" };
    fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok && j.ok, j: j }; }); })
      .then(function (res) {
        if (!res.ok) throw new Error((res.j && res.j.error) || "failed");
        done(f, digits, topic, best);
      })
      .catch(function (x) {
        track("callback_error");
        go.disabled = false; go.textContent = "Call me back";
        err.innerHTML = (x && x.message && x.message !== "failed" && x.message !== "Failed to fetch" ? x.message : "Sorry, that didn't go through.") +
          ' <a href="' + WA + '" target="_blank" rel="noopener">Please WhatsApp us instead</a>.';
        err.hidden = false;
      });
  }
  function label(list, k) { for (var i = 0; i < list.length; i++) if (list[i][0] === k) return list[i][1]; return "Not given"; }
  function done(f, digits, topic, best) {
    try { window.dataLayer = window.dataLayer || []; window.dataLayer.push({ event: "callback_request" }); } catch (e) {}
    track("callback_request");
    var when = inHours() ? "within about <b>15 minutes</b> (Mon–Sat, 10 am–8 pm)" : "<b>first thing next morning</b> (Mon–Sat, 10 am–8 pm)";
    f.innerHTML = '<button type="button" class="cb-x" data-close aria-label="Close">✕</button><div class="cb-done"><div class="cb-tick">✓</div>' +
      "<h2>Thank you! We'll call you shortly</h2><p>Our team will call <b>+91 " + digits.slice(0, 5) + " " + digits.slice(5) + "</b> " + when + ".</p>" +
      '<p class="cb-row"><span>About</span><b>' + label(TOPICS, topic) + '</b></p><p class="cb-row"><span>Best time</span><b>' + label(TIMES, best) + "</b></p>" +
      '<p class="cb-row"><span>Calling from</span><b>+91 99106 71188</b></p>' +
      '<a class="cb-wa" href="' + WA + '" target="_blank" rel="noopener">💬 Can\'t wait? WhatsApp us now</a>' +
      '<p class="cb-note">Save our number so you recognise the call: +91 99106 71188</p></div>';
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-cb]") : null;
    if (b) { e.preventDefault(); open(b.getAttribute("data-cb"), b); }
  });

  // Floating "Request a call back" pill (owner, 10 Dec 2026): stays in view while the visitor browses,
  // hidden only while the page's own call-back button is on screen. Pages without a call-back button get none.
  function addFloat() {
    var first = document.querySelector(".btn-cb[data-cb]");
    if (!first || document.querySelector(".cb-float")) return;
    var f = el("button", { type: "button", class: "cb-float cb-hide", "data-cb": first.getAttribute("data-cb") }, "📞 Request a call back");
    document.body.appendChild(f);
    var seen = {};
    var btns = document.querySelectorAll(".btn-cb[data-cb]");
    if (!("IntersectionObserver" in window)) { f.classList.remove("cb-hide"); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { seen[Array.prototype.indexOf.call(btns, x.target)] = x.isIntersecting; });
      var any = false; for (var k in seen) if (seen[k]) any = true;
      f.classList.toggle("cb-hide", any);
    });
    btns.forEach(function (b) { io.observe(b); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", addFloat); else addFloat();
})();
