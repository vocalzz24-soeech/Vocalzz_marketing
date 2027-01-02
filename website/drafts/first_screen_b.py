"""First-screen test pages (2 Jan 2027, owner: Child Speech + OT get clicks but few leads).
Reads the live pages from public/ and writes B versions with a new first screen:
searched words in title/heading, Dr. Tanu photo + 4.9★ + RCI right under the heading, "same-day or next-day
appointments", WhatsApp first, a short "what worries you?" chooser, and a clinic photo straight after the buttons.
Everything below the first screen stays the same as the live page.

  python3 drafts/first_screen_b.py OUT_DIR           → writes OUT_DIR/<slug>-b/index.html (preview / test pages)
Test pages are noindex with canonical → the live page, so Google search only ever shows the live page.

LIVE since 2 Jan 2027 (owner: "update the page directly", no A/B test): apply_live(public) rewrites
public/speech-language-therapy/ and public/occupational-therapy/ in place. build_pages.py calls it after
complete_pages.write(), so a full rebuild keeps the new first screen.
"""
import re, sys, html
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "public"
WA = "https://wa.me/919910671188?text="
TEL = "tel:+919910671188"

CSS = """<style>
.fsb{background:linear-gradient(160deg,#fff1e6,#e9f4ff);border-radius:28px;padding:18px 16px 20px;margin-top:10px}
.fsb h1{font-size:clamp(1.7rem,6.6vw,2.7rem);line-height:1.1;margin:.1em 0 .25em;color:#1f2547}
.fsb h1 .c1{color:#c2392b}.fsb h1 .c2{color:#1a66cc}
.fsb-proof{display:flex;gap:10px;align-items:center;margin:6px 0 10px}
.fsb-proof img{width:58px;height:58px;border-radius:50%;object-fit:cover;border:3px solid #fff;box-shadow:0 4px 12px rgba(31,37,71,.18);flex-shrink:0}
.fsb-proof p{margin:0;font-size:.95rem;line-height:1.35;color:#1f2547}
.fsb-proof .st{color:#b45309;font-weight:800}
.fsb-lead{font-size:1rem;line-height:1.5;margin:0 0 10px;color:#374151}
.fsb-same{display:block;background:#dcfce7;color:#14532d;border-radius:14px;padding:9px 12px;font-weight:700;font-size:.98rem;margin:0 0 12px}
.fsb-same small{display:block;font-weight:600;color:#166534;font-size:.9rem;margin-top:3px}
.fsb .cta{display:grid;gap:10px}
.fsb .cta a,.fsb .cta button{width:100%;justify-content:center;text-align:center}
.fsb .btn-wa{font-size:1.08rem;padding:14px 18px}
.fsb .cta2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.fsb .cta2 .btn{padding:11px 8px;font-size:.95rem;background:#fff;color:#1f2547;border:2px solid #1f2547;box-shadow:none;animation:none}
.fsb-photo{margin:14px 0 0;position:relative}
.fsb-photo img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:18px;display:block}
.fsb-photo figcaption{font-size:.9rem;color:#4b5563;margin-top:6px}
.fsb .reviews{background:none}
.fsb-worry{margin:14px 0 0}
.fsb-worry b{display:block;margin-bottom:8px;color:#1f2547}
.fsb-worry div{display:flex;flex-wrap:wrap;gap:8px}
.fsb-worry a{background:#fff;border:2px solid #cfd8ea;border-radius:999px;padding:8px 12px;font-weight:700;font-size:.95rem;color:#1a66cc;text-decoration:none}
@media (min-width:900px){.fsb .reviews{grid-column:1}.fsb{display:grid;grid-template-columns:1.1fr .9fr;gap:28px;padding:34px}.fsb-photo{grid-row:1/4;grid-column:2;margin:0}.fsb-photo img{aspect-ratio:4/5}}
</style>"""

def wa(text):
    from urllib.parse import quote
    return WA + quote(text)

def hero(h1, proof, lead, wa_text, cb, photo, photo_alt, caption, worries, honest):
    chips = "".join(f'<a href="{html.escape(wa(msg))}" target="_blank" rel="noopener">{label}</a>' for label, msg in worries)
    return f"""<section class="lp-hero fsb"><div>
<h1>{h1}</h1>
<div class="fsb-proof"><img src="/photos/lp/dr-tanu-face-176.webp" alt="Dr. Tanu Garg, speech-language therapist and founder of Vocalzz" width="58" height="58"><p>{proof}</p></div>
<p class="fsb-lead">{lead}</p>
<p class="fsb-same">✅ Same-day or next-day appointments (Mon–Sat)<small>💰 ₹399 first consultation with Dr. Tanu (30–45 min), fully adjusted if you take a therapy package</small><small>🤝 {honest}</small></p>
<div class="cta"><a class="btn btn-wa" href="{html.escape(wa(wa_text))}" target="_blank" rel="noopener">💬 WhatsApp us now</a>
<div class="cta2"><a class="btn" href="{TEL}">📞 Call us</a><button type="button" class="btn btn-cb" data-cb="{cb}">📞 Call me back</button></div></div>
<div class="fsb-worry"><b>What worries you most? Tap it to ask us on WhatsApp</b><div>{chips}</div></div>
</div>
<figure class="fsb-photo"><img src="/photos/lp/{photo}-1200.webp" srcset="/photos/lp/{photo}-640.webp 640w, /photos/lp/{photo}-1200.webp 1200w" sizes="(min-width:900px) 480px, 100vw" alt="{photo_alt}" width="1200" height="675"><figcaption>{caption}</figcaption></figure>
</section>"""

PROOF = ('<span class="st">★ 4.9 on Google · 130 reviews</span><br><b>Your child\'s first consultation is with Dr. Tanu Garg herself</b> · RCI registered · 10+ years, previously at BL Kapoor Hospital &amp; Fortis Noida')

PAGES = {
  "speech-language-therapy": dict(
    honest="If your child doesn't need therapy, Dr. Tanu will tell you honestly",
    title="Speech Therapist & Speech Therapy Centre in Noida, Sector 137 | Vocalzz",
    desc="Speech therapist and speech therapy centre for children in Sector 137, Noida. Late talking, unclear speech, autism, stammering. ★4.9 (130 reviews). Same-day or next-day appointments. Consultation ₹399.",
    h1='<span class="c1">Speech Therapist</span> <span class="c2">in Noida, Sector 137</span>',
    lead="A speech therapy centre for children: late talking, unclear speech (तुतलाना), autism or stammering. Play-based sessions, and simple practice ideas for home after every visit.",
    wa_text="Hi Vocalzz, I'd like to know about speech therapy for my child. Age: ",
    cb="speech", photo="play-room", photo_alt="The colourful play room at Vocalzz speech therapy centre, Sector 137, Noida",
    caption="Our play room at Logix Blossom County, Sector 137 · CCTV-equipped clinic",
    worries=[("🧸 Not talking yet", "Hi Vocalzz, my child is not talking much yet. Age: "), ("🗣️ Unclear speech", "Hi Vocalzz, my child's speech is hard to understand. Age: "),
             ("🧩 Autism signs", "Hi Vocalzz, I'm worried about autism signs in my child. Age: "), ("💬 Stammering", "Hi Vocalzz, my child stammers. Age: ")]),
  "child-not-talking": dict(  # owner, 2 Jan 2027: Late Talkers page gets the same first screen
    honest="If your child doesn't need therapy, Dr. Tanu will tell you honestly",
    title="Speech Delay Treatment for Late Talkers in Noida | Vocalzz",
    desc="Child not talking yet at 2 or 3? Speech delay treatment for late talkers in Sector 137, Noida. First consultation with Dr. Tanu Garg. ★4.9 (130 reviews). Same-day or next-day appointments.",
    h1='<span class="c1">Child Not Talking Yet?</span> <span class="c2">Speech Delay Treatment in Noida, Sector 137</span>',
    lead="Is your 2- or 3-year-old not talking yet, or saying only a few words? Children learn to talk here through play, songs and picture cards, and you get easy play ideas to try at home after every visit.",
    wa_text="Hi Vocalzz, my child is not talking yet. Age: ",
    cb="late_talker", photo="flashcards", photo_alt="Picture books and flashcards in a play-based speech therapy session at Vocalzz, Sector 137, Noida",
    caption="Picture cards and play in a session at Sector 137 · CCTV-equipped clinic",
    worries=[("🤐 No words yet", "Hi Vocalzz, my child is not saying any words yet. Age: "), ("🔤 A few words, no sentences", "Hi Vocalzz, my child says a few words but no sentences. Age: "),
             ("👂 Understands but doesn't speak", "Hi Vocalzz, my child understands but doesn't speak much. Age: "), ("🗣️ Speech hard to understand", "Hi Vocalzz, my child's speech is hard to understand. Age: ")]),
  "occupational-therapy": dict(
    honest="If therapy isn't needed, Dr. Tanu will tell you honestly",
    title="Occupational Therapy & Occupational Therapist in Noida, Sector 137 | Vocalzz",
    desc="Occupational therapy in Sector 137, Noida for children and adults: handwriting, sensory needs, attention, daily skills and after a stroke. ★4.9 (130 reviews). Same-day or next-day appointments.",
    h1='<span class="c1">Occupational Therapy</span> <span class="c2">in Noida, Sector 137</span>',
    lead="Our occupational therapist helps children with handwriting, sensory needs, attention and daily skills, and adults get back to everyday tasks after a stroke.",
    wa_text="Hi Vocalzz, I'd like to know about occupational therapy. Age: ",
    proof='<span class="st">★ 4.9 on Google · 130 reviews</span><br><b>Every first consultation is with Dr. Tanu Garg herself</b> · RCI registered · 10+ years, previously at BL Kapoor Hospital &amp; Fortis Noida',
    cb="ot", photo="sensory-room", photo_alt="The sensory and occupational therapy room at Vocalzz, Sector 137, Noida",
    caption="Our sensory / OT room at Logix Blossom County, Sector 137 · CCTV-equipped clinic",
    worries=[("✏️ Handwriting & pencil grip", "Hi Vocalzz, my child finds handwriting / holding a pencil hard. Age: "), ("🎧 Sensory (noise, touch)", "Hi Vocalzz, my child gets upset with noise, touch or busy places. Age: "),
             ("🪑 Attention & sitting", "Hi Vocalzz, my child finds it hard to sit and pay attention. Age: "), ("🧓 Adult after a stroke", "Hi Vocalzz, I'd like occupational therapy for an adult after a stroke. Age: ")]),
}

MARK = "<!-- first-screen v2 (2 Jan 2027) -->"

def transform(slug, s, live):
    p = PAGES[slug]
    if MARK in s:
        return s  # already applied
    rv = re.search(r'<div class="reviews".*?Read all [^<]*</a></div>', s[s.index('<section class="lp-hero"'):], flags=re.S)
    rv = rv.group(0) if rv else ""
    # keep the live page's call-back key (data-cb) so call-back requests are labelled the same way
    m = re.search(r'data-cb="([^"]+)"', s)
    if m: p = dict(p, cb=m.group(1))
    a = s.index('<section class="lp-hero"'); b = s.index("</section>", a) + len("</section>")
    new = hero(p["h1"], p.get("proof", PROOF), p["lead"], p["wa_text"], p["cb"], p["photo"], p["photo_alt"], p["caption"], p["worries"], p["honest"])
    new = new.replace("</figure>\n</section>", "</figure>\n" + rv + "\n</section>", 1)
    s = s[:a] + MARK + CSS + new + s[b:]
    s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(p['title'])}</title>", s, count=1, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(p["desc"]), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(p["title"]), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(p["desc"]), s, count=1)
    if live:
        return s
    # test page: keep it out of Google search, point search engines at the live page
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://vocalzz.com/{slug}/">', s, count=1)
    s = s.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1) if 'name="robots"' not in s else s
    return s

def _face(out: Path):
    import shutil  # small face crop of Dr. Tanu for the proof row (made 2 Jan 2027 from photos/lp/dr-tanu-1200.webp)
    (out / "photos" / "lp").mkdir(parents=True, exist_ok=True)
    shutil.copy(Path(__file__).resolve().parent / "assets" / "dr-tanu-face-176.webp", out / "photos" / "lp" / "dr-tanu-face-176.webp")

def build(slug, out_dir: Path):
    s = transform(slug, (PUB / slug / "index.html").read_text(), live=False)
    d = out_dir / f"{slug}-b"; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(s)
    return d

def apply_live(root: Path):
    """Owner, 2 Jan 2027: new first screen goes straight onto the live Child Speech, OT and Late Talkers pages."""
    _face(root)
    for slug in PAGES:
        f = root / slug / "index.html"
        f.write_text(transform(slug, f.read_text(), live=True))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--live":
        apply_live(PUB); print("Live pages updated:", ", ".join(PAGES))
    else:
        out = Path(sys.argv[1]) if len(sys.argv) > 1 else PUB
        _face(out)
        for slug in PAGES:
            print(build(slug, out))
