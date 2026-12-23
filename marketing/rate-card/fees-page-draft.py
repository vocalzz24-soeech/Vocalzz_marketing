# DRAFT v2 (23 Dec 2026), NOT LIVE: /fees/ page preview. Usage: python3 fees-page-draft.py <preview-root>. Needs owner OK before adding to website/build_pages.py.
import sys
from pathlib import Path
sys.path.insert(0, "/home/user/Vocalzz_marketing/website")
import build_pages as bp
bp.ROOT = Path(sys.argv[1])
css = """<style>
.fees-wrap{max-width:760px}
.rc-hero{text-align:center;padding:36px 0 6px}
.rc-hero .lead{margin:10px auto 0}
.rc-tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:22px auto 0;max-width:620px}
.rc-tiles div{background:#fff;border:2px solid var(--line);border-radius:16px;padding:12px 6px;text-align:center;font-weight:700;font-size:.92rem;line-height:1.25}
.rc-tiles div i{display:block;font-style:normal;font-size:1.5rem;margin-bottom:4px}
.rc-sec{margin:30px 0 0}
.rc-sec h2{margin:0;font-size:1.6rem}
.rc-sec .rc-where{color:var(--muted);font-weight:600;margin:2px 0 14px}
.rc-row{position:relative;display:grid;grid-template-columns:1fr auto;grid-template-areas:"t p" "s s";align-items:baseline;column-gap:16px;background:#fff;border:2px solid var(--line);border-radius:18px;padding:18px 20px;margin:0 0 14px}
.rc-row.best{border-color:var(--teal);background:var(--coral-soft);margin-top:24px}
.rc-row .rc-t{grid-area:t;font-weight:800;font-size:1.1rem}
.rc-row .rc-p{grid-area:p;font-family:var(--font-head);font-weight:700;font-size:1.65rem;text-align:right;white-space:nowrap;line-height:1}
.rc-row .rc-u{flex:none;text-align:right;font-size:.8rem;font-weight:700;color:var(--muted);white-space:nowrap}
.rc-row .rc-s{grid-area:s;display:flex;justify-content:space-between;align-items:baseline;gap:12px;color:var(--muted);font-size:.93rem;margin-top:6px}
.rc-row .rc-tag{position:absolute;top:-13px;left:18px;background:var(--teal);color:#fff;font-size:.72rem;font-weight:800;letter-spacing:.08em;padding:4px 10px;border-radius:999px}
.rc-note{color:var(--muted);font-size:.92rem;margin:4px 0 0}
.rc-steps{list-style:none;padding:0!important;margin:14px 0 0;display:grid;gap:12px}
.rc-steps li{display:grid;grid-template-columns:40px 1fr;gap:14px;align-items:start;background:#fff;border:2px solid var(--line);border-radius:18px;padding:16px 18px;margin:0!important}
.rc-steps li b.n{width:40px;height:40px;border-radius:50%;background:var(--teal);color:#fff;display:flex;align-items:center;justify-content:center;font-size:1.05rem}
.rc-steps li strong{display:block;font-size:1.02rem}
.rc-steps li span{font-size:.95rem;line-height:1.5;color:var(--ink)}
.rc-share{text-align:center;margin-top:34px}
.rc-img{display:block;width:100%;max-width:420px;height:auto;border-radius:18px;box-shadow:var(--shadow);margin:14px auto 16px}
.rc-share .btn{width:100%;max-width:420px;justify-content:center}
.fees-aside{max-width:760px;margin-top:30px}
</style>"""
def row(title, price, sub, best=False, unit=""):
    tag = '<span class="rc-tag">BEST VALUE</span>' if best == "tag" else ""
    cls = "rc-row best" if best else "rc-row"
    u = f'<span class="rc-u">{unit}</span>' if unit else ""
    return f'<div class="{cls}">{tag}<div class="rc-t">{title}</div><div class="rc-p">{price}</div><div class="rc-s"><span>{sub}</span>{u}</div></div>'
body = css + f"""<div class="fees-wrap" style="margin:0 auto">
<header class="rc-hero">
<span class="eyebrow">Fees</span>
<h1>Our fees</h1>
<p class="lead">Clear fees, told to you before you start. Every session is 40 minutes.</p>
<div class="rc-tiles"><div><i>🗣️</i>Speech therapy</div><div><i>🧩</i>Occupational therapy</div><div><i>📚</i>Special education</div></div>
<p class="rc-note" style="margin-top:10px">Same rates for all three.</p>
</header>
<section class="rc-sec"><h2>At the clinic</h2><p class="rc-where">📍 Sector 137, Noida</p>
{row("Consultation", "₹399", "Fully adjusted if you take a package")}
{row("15-session package", "₹9,500*", "Works out to ₹633 per session", best="tag")}
{row("Single session", "₹800*", "Pay per session, no package", unit="per session")}
</section>
<section class="rc-sec"><h2>At your home</h2><p class="rc-where">🏠 Parts of Noida &amp; Greater Noida</p>
{row("15-session package", "₹12,000*", "Plus travel at actuals: ₹4 per km. Depends on therapist availability and your area.", best=True, unit="+ travel")}
<p class="rc-note"><a href="/therapy-at-home/">More about therapy at home →</a></p>
</section>
<p class="rc-note" style="margin-top:18px">* Rates may vary with the therapist you choose. Rates as of December 2026.</p>
<section class="rc-sec"><h2>How it works</h2>
<ol class="rc-steps">
<li><b class="n">1</b><span><strong>Consultation, ₹399</strong>We understand the concern and check where your child, or you, are today.</span></li>
<li><b class="n">2</b><span><strong>A plan</strong>The therapist explains what may help and the suggested number of sessions. Everyone is different, so we don't promise timelines.</span></li>
<li><b class="n">3</b><span><strong>You choose</strong>A 15-session package (the ₹399 is adjusted in it) or single sessions. Parents get guidance on what to practise at home after every session.</span></li>
</ol></section>
<section class="rc-share"><h2>Share our rate card</h2>
<img class="rc-img" src="/photos/vocalzz-rate-card.jpg" width="1080" height="1350" alt="Vocalzz rate card: consultation ₹399, 15-session package ₹9,500, single session ₹800, home package ₹12,000 plus travel" loading="lazy">
<a class="btn btn-wa" href="{bp.esc(bp.wa("Hi Vocalzz, I'd like to book a consultation (₹399)."))}" target="_blank" rel="noopener">Book a consultation on WhatsApp</a>
</section>
<div class="fees-aside">{bp.aside("assessment", "Hi Vocalzz, I'd like to know more about your fees.")}</div>
</div>"""
schema = [{"@context": "https://schema.org", "@type": "WebPage", "name": "Fees | Vocalzz Speech & Audio", "url": f"{bp.SITE}/fees/", "about": bp.CLINIC}]
bp.page("/fees/", "Fees: Speech Therapy, OT & Special Education | Vocalzz Noida",
        "Vocalzz fees: consultation ₹399 (adjusted in a package), 15 sessions ₹9,500, single session ₹800. Home package ₹12,000 + travel. Sector 137, Noida. WhatsApp +91 99106 71188.",
        [("Home", "/"), ("Fees", "/fees/")], body, schema)
