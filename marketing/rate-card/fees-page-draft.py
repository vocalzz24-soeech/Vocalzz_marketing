# DRAFT (23 Dec 2026), NOT LIVE: /fees/ page preview. Usage: python3 fees-page-draft.py <preview-root>. Needs owner OK before adding to website/build_pages.py.
import sys
from pathlib import Path
sys.path.insert(0, "/home/user/Vocalzz_marketing/website")
import build_pages as bp
bp.ROOT = Path(sys.argv[1])
css = """<style>
.rc-sec{margin:8px 0 26px}.rc-sec h2{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap}
.rc-sec h2 small{font-family:var(--font-body);font-size:.95rem;color:var(--muted);font-weight:600}
.rc-row{display:flex;justify-content:space-between;align-items:center;gap:14px;background:#fff;border:2px solid var(--line);border-radius:18px;padding:14px 18px;margin:10px 0}
.rc-row.best{border-color:var(--teal);background:var(--coral-soft)}
.rc-row b{display:block;font-size:1.08rem}.rc-row span{display:block;color:var(--muted);font-size:.92rem}
.rc-row .rc-tag{display:inline-block;width:auto;background:var(--teal);color:#fff;font-size:.7rem;font-weight:800;letter-spacing:.06em;padding:2px 8px;border-radius:6px;margin-left:6px;vertical-align:2px}
.rc-p{font-family:var(--font-head);font-weight:700;font-size:1.6rem;white-space:nowrap;text-align:right}.rc-p small{display:block;font-family:var(--font-body);font-size:.8rem;color:var(--muted)}
.rc-chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}.rc-chips span{background:var(--teal);color:#fff;font-weight:700;font-size:.9rem;padding:6px 14px;border-radius:999px}
.rc-note{color:var(--muted);font-size:.92rem}
.rc-img{display:block;max-width:420px;width:100%;height:auto;border-radius:18px;box-shadow:var(--shadow);margin:12px 0}
</style>"""
body = css + f"""<header class="page-hero">
<span class="eyebrow">Fees</span>
<h1>Our fees</h1>
<p class="lead">Clear fees, told to you before you start. The same rates apply to speech therapy, occupational therapy and special education. Every session is 40 minutes.</p>
<div class="rc-chips"><span>Speech therapy</span><span>Occupational therapy</span><span>Special education</span></div>
</header>
<div class="content">
<article class="prose">
<section class="rc-sec"><h2>At the clinic <small>Sector 137, Noida</small></h2>
<div class="rc-row"><div><b>Consultation</b><span>Fully adjusted if you take a package</span></div><div class="rc-p">₹399</div></div>
<div class="rc-row best"><div><b>15-session package<span class="rc-tag">BEST VALUE</span></b><span>Works out to ₹633 per session</span></div><div class="rc-p">₹9,500*</div></div>
<div class="rc-row"><div><b>Single session</b><span>Pay per session, no package</span></div><div class="rc-p">₹800*<small>per session</small></div></div>
</section>
<section class="rc-sec"><h2>At your home <small>Parts of Noida &amp; Greater Noida</small></h2>
<div class="rc-row best"><div><b>15-session package</b><span>Plus travel at actuals: ₹4 per km</span></div><div class="rc-p">₹12,000*<small>+ travel</small></div></div>
<p class="rc-note">Home sessions depend on therapist availability and your area. <a href="/therapy-at-home/">About therapy at home</a></p>
</section>
<p class="rc-note">* Rates may vary with the therapist you choose. Rates as of December 2026.</p>
<h2>How it works</h2>
<ol>
<li><strong>Consultation (₹399):</strong> we understand the concern and check where your child or you are today.</li>
<li><strong>A plan:</strong> the therapist explains what may help and the suggested number of sessions. Everyone is different, so we don't promise timelines.</li>
<li><strong>You choose:</strong> a 15-session package (the ₹399 is adjusted in it) or single sessions. Parents get guidance on what to practise at home after every session.</li>
</ol>
<h2>Save or share our rate card</h2>
<img class="rc-img" src="/photos/vocalzz-rate-card.jpg" width="1080" height="1350" alt="Vocalzz rate card: consultation ₹399, 15-session package ₹9,500, single session ₹800, home package ₹12,000 plus travel" loading="lazy">
<div class="cta-row"><a class="btn btn-wa" href="{bp.esc(bp.wa("Hi Vocalzz, I'd like to book a consultation (₹399)."))}" target="_blank" rel="noopener">Book a consultation on WhatsApp</a></div>
</article>
{bp.aside("assessment", "Hi Vocalzz, I'd like to know more about your fees.")}
</div>"""
schema = [{"@context": "https://schema.org", "@type": "WebPage", "name": "Fees | Vocalzz Speech & Audio", "url": f"{bp.SITE}/fees/", "about": bp.CLINIC}]
bp.page("/fees/", "Fees: Speech Therapy, OT & Special Education | Vocalzz Noida",
        "Vocalzz fees: consultation ₹399 (adjusted in a package), 15 sessions ₹9,500, single session ₹800. Home package ₹12,000 + travel. Sector 137, Noida. WhatsApp +91 99106 71188.",
        [("Home", "/"), ("Fees", "/fees/")], body, schema)
