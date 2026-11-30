"""PREVIEW ONLY (not published): one shared landing page template with two themes.

  playful = children's pages (Late Talkers, OT, Child Speech, Home Therapy)
  calm    = teen/adult pages (Stammering, Adults, Voice)

Shared blocks: hero, trust strip (4.9★ · BASLP · RCI · Sector 137), unique section(s), Meet Dr. Tanu,
first visit in 3 steps, FAQs, WhatsApp close. Each page supplies its own unique section, photo and FAQs.
No review quotes (owner hasn't approved any). Photos: drafts/photos/ (no child faces).

Run:  python3 drafts/lp_template.py <output_dir>
  → <out>/lp-late-talkers/ and <out>/lp-stammering/  (+ copies photos to <out>/photos/lp/)
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build_pages as bp  # noqa: E402

PHOTOS = Path(__file__).resolve().parent / "photos"
PREVIEW = True
FLAG = '<p class="lp-flag">PREVIEW ONLY · {} · Not live.</p>'

BASE = """
.lp{--ink2:#1f2547}
.lp h1,.lp h2,.lp h3{color:var(--ink2)}
.lp-hero{border-radius:32px;padding:26px 20px 30px;margin-top:10px;display:grid;gap:22px;align-items:center}
@media (min-width:900px){.lp-hero{grid-template-columns:1.1fr .9fr;padding:40px}}
.lp-hero h1{font-size:clamp(2rem,4.6vw,3rem);line-height:1.08;margin:.25em 0}
.lp-hero img{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;display:block}
.lp-trust{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;padding:0;list-style:none}
.lp-trust li{background:#fff;border-radius:999px;padding:6px 12px;font-weight:800;font-size:.9rem;color:var(--ink2)}
.lp-sec{margin:40px 0}.lp-sec h2{font-size:clamp(1.6rem,3.6vw,2.2rem)}
.lp-sub{color:#5a5f78;margin-top:-4px}
.lp-cards{display:grid;gap:14px}@media (min-width:800px){.lp-cards{grid-template-columns:repeat(3,1fr)}}
.lp-cards div{background:#fff;border:1px solid var(--line);border-radius:22px;padding:16px 18px}
.lp-cards b{display:block;font-size:1.08rem;margin-bottom:4px;color:var(--ink2)}
.lp-doc{display:grid;gap:18px;align-items:center;border-radius:28px;padding:18px}
@media (min-width:720px){.lp-doc{grid-template-columns:230px 1fr}}
.lp-doc img{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;display:block}
.lp-doc ul{margin:.4em 0 0;padding-left:1.1em}
.lp-steps{display:grid;gap:14px}@media (min-width:800px){.lp-steps{grid-template-columns:repeat(3,1fr)}}
.lp-steps div{position:relative;background:#fff;border:2px solid var(--line);border-radius:22px;padding:20px 16px 16px}
.lp-steps i{position:absolute;top:-15px;left:16px;font-style:normal;color:#fff;font-weight:900;border-radius:999px;width:32px;height:32px;display:grid;place-items:center}
.lp-steps b{display:block;margin-bottom:4px;color:var(--ink2)}
.lp-end{text-align:center;border-radius:32px;padding:30px 18px}
.lp-note{color:#6b6f88;font-size:.9rem}
.lp-flag{background:#fff3cd;color:#664d03;border:1px solid #ffe69c;border-radius:12px;padding:8px 12px;font-size:.9rem;margin:8px 0 0}
"""

THEMES = {
    "playful": """
.lp-hero{background:radial-gradient(circle at 12% 18%,#fff6c9 0 17%,transparent 18%),radial-gradient(circle at 92% 85%,#d9f6ec 0 22%,transparent 23%),linear-gradient(160deg,#fff1e6,#e9f4ff)}
.lp-hero h1 .c1{color:#ff7a6b}.lp-hero h1 .c2{color:#2f8fe8}.lp-hero h1 .c3{color:#22b98a}
.lp-tag{display:inline-block;background:#ffd23f;color:var(--ink2);font-weight:900;border-radius:999px;padding:6px 14px;transform:rotate(-2deg)}
.lp-hero figure{margin:0;transform:rotate(2deg)}.lp-hero img{border-radius:26px;border:8px solid #fff;box-shadow:0 14px 30px rgba(31,37,71,.18)}
.lp .btn-wa{background:#ff7a6b;box-shadow:0 7px 0 #d85a4c;border-radius:999px}.lp .btn-wa:hover{background:#ff8b7e}
.lp .btn-ghost{border-radius:999px;border-color:var(--ink2);color:var(--ink2)}
.lp-trust li{border:2px dashed #9b7bff}
.lp-sec h2{text-align:center}.lp-sub{text-align:center}
.lp-cards div:nth-child(1){background:#fff1c2;border:0}.lp-cards div:nth-child(2){background:#ffe0dc;border:0}.lp-cards div:nth-child(3){background:#d6f5ea;border:0}
.lp-doc{background:linear-gradient(135deg,#e9f4ff,#fff1e6)}.lp-doc img{border-radius:50%;border:6px solid #fff}
.lp-steps i{background:#9b7bff}
.lp-end{background:linear-gradient(160deg,#fff1c2,#ffe0dc)}
.lp-quiz{max-width:680px;margin:0 auto;background:#fff;border-radius:28px;padding:20px;border:4px solid #4fb3ff;box-shadow:0 10px 0 #cfe8ff}
.lp-quiz h3{text-align:center;margin:0 0 12px}
.lp-ages{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.lp-ages button,.lp-signs button{all:unset;cursor:pointer;text-align:center;border-radius:20px;padding:14px 10px;font-weight:800;color:var(--ink2);border:3px solid transparent}
.lp-ages button:nth-child(1){background:#fff1c2}.lp-ages button:nth-child(2){background:#ffe0dc}.lp-ages button:nth-child(3){background:#d6f5ea}.lp-ages button:nth-child(4){background:#e6dfff}
.lp-ages b{display:block;font-size:2rem}
.lp-signs{display:grid;gap:8px}.lp-signs button{text-align:left;background:#f3f7ff}
.lp-signs button.sel,.lp-ages button:hover,.lp-signs button:hover{border-color:#4fb3ff}.lp-signs button.sel::before{content:"✅ "}
.lp-q{display:none}.lp-q.on{display:block}
.lp-res{background:#fff6c9;border-radius:16px;padding:14px;font-weight:700;margin-bottom:12px;text-align:center}
.lp-room{display:grid;gap:12px;grid-template-columns:repeat(2,1fr)}@media (min-width:800px){.lp-room{grid-template-columns:repeat(3,1fr)}}
.lp-room figure{margin:0;background:#fff;padding:8px 8px 12px;border-radius:14px;box-shadow:0 8px 18px rgba(31,37,71,.12)}
.lp-room figure:nth-child(odd){transform:rotate(-1.5deg)}.lp-room figure:nth-child(even){transform:rotate(1.5deg)}
.lp-room img{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:8px;display:block}
.lp-room figcaption{text-align:center;font-weight:800;color:var(--ink2);margin-top:6px}
""",
    "calm": """
.lp{--deep:#0f2a4a}
.lp-hero{background:linear-gradient(150deg,#0f2a4a,#1e4d7a);color:#fff}
.lp-hero h1,.lp-hero .lead{color:#fff}.lp-hero .lead{color:#d7e4f3}
.lp-tag{display:inline-block;background:rgba(255,255,255,.14);color:#cfe4ff;font-weight:800;border-radius:999px;padding:6px 14px;border:1px solid rgba(255,255,255,.25)}
.lp-hero figure{margin:0}.lp-hero img{border-radius:22px}
.lp-hero .btn-ghost{color:#fff;border-color:#fff}
.lp-trust li{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.25)}
.lp-doc{background:#eef4fb}.lp-doc img{border-radius:18px}
.lp-steps i{background:var(--deep)}
.lp-end{background:#eef4fb}
.lp-vs{display:grid;gap:14px}@media (min-width:800px){.lp-vs{grid-template-columns:1fr 1fr}}
.lp-vs div{border-radius:20px;padding:18px 20px;border:1px solid var(--line);background:#fff}
.lp-vs div.hl{border:2px solid #2f6fb3;background:#eef4fb}
.lp-vs h3{margin-top:0}.lp-vs ul{margin:0;padding-left:1.1em}
.lp-real{display:grid;gap:12px;grid-template-columns:repeat(2,1fr)}@media (min-width:800px){.lp-real{grid-template-columns:repeat(4,1fr)}}
.lp-real div{background:#fff;border:1px solid var(--line);border-left:5px solid #2f6fb3;border-radius:14px;padding:14px}
.lp-real b{display:block;color:var(--ink2);margin-bottom:4px}
""",
}


LT_FAQS = [
    ("Mera 2 saal ka baccha nahi bolta. Kya yeh normal hai?", "Children grow at different speeds, but most 2 year olds use many single words and are starting to join two. If yours isn't, a play-based assessment helps you understand why and what to do next."),
    ("Will my child enjoy it?", "Sessions are built around games, toys and songs, so most children see it as play time. We go at your child's pace."),
    ("Is screen time the reason?", "Too much screen time can mean fewer chances to talk and play together. Reducing it often helps, but there's usually more than one reason, so we start with an assessment."),
    ("Do you offer home or online sessions?", "Yes: home sessions in parts of Noida and Greater Noida (depending on therapist availability), and online sessions with a parent joining."),
]
ST_FAQS = [
    ("Can stammering (हकलाना) be cured?", "There is no honest guarantee of a cure. Therapy can help many children and adults speak more easily, stammer with less struggle, and feel more confident in daily life."),
    ("Main thoda hakla ta hoon, important baat karte waqt zyada atakta hoon. Confidence kaise aayega?", "That's very common. Practising techniques in calm situations first, then in harder ones like calls or meetings, often builds confidence step by step. We plan this with you."),
    ("Is online stammering therapy possible?", "Yes. Many teens and adults practise well online, because practising at home or at work is part of the therapy. Children usually need a parent to join."),
    ("What should parents do when their child stammers?", "Stay calm, keep eye contact and let them finish without completing words for them. Avoid saying \"slow down\". We'll give you specific tips after the assessment."),
]


def img(name, alt, sizes="(min-width: 900px) 480px, 100vw", lazy=True):
    return (f'<img src="/photos/lp/{name}-1200.webp" srcset="/photos/lp/{name}-640.webp 640w, /photos/lp/{name}-1200.webp 1200w" '
            f'sizes="{sizes}" width="1200" height="1200" {"loading=\"lazy\" " if lazy else "fetchpriority=\"high\" "}decoding="async" alt="{bp.esc(alt)}">')


TRUST = ["★ 4.9 on Google · 129 reviews", "Dr. Tanu Garg · BASLP · RCI registered", "Logix Blossom County, Sector 137", "Hindi & English"]


def doc_card(intro):
    return f"""<section class="lp-sec"><h2>Meet Dr. Tanu Garg</h2>
<div class="lp-doc">{img("dr-tanu", "Dr. Tanu Garg at her desk at Vocalzz", sizes="230px")}
<div><p style="margin:0 0 .4em">{intro}</p><ul>
<li>BASLP (Bachelor in Audiology and Speech-Language Pathology), RCI registered</li>
<li>10+ years' experience, previously at Fortis Noida and BL Kapoor Hospital</li>
<li>Sessions in Hindi and English</li></ul></div></div></section>"""


def steps(items):
    return '<section class="lp-sec"><h2>Your first visit</h2><div class="lp-steps">' + "".join(
        f'<div><i>{i + 1}</i><b>{bp.esc(t)}</b>{bp.esc(d)}</div>' for i, (t, d) in enumerate(items)) + "</div></section>"


def hero(tag, h1_html, lead, wa_text, photo, alt):
    wa = bp.esc(bp.wa(wa_text))
    return f"""<section class="lp-hero"><div>
<span class="lp-tag">{tag}</span><h1>{h1_html}</h1><p class="lead">{bp.esc(lead)}</p>
<div class="cta-row"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">💬 WhatsApp us</a><a class="btn btn-ghost" href="{bp.TEL}">📞 Call +91 99106 71188</a></div>
<ul class="lp-trust">{"".join(f"<li>{bp.esc(t)}</li>" for t in TRUST)}</ul></div>
<figure>{img(photo, alt, lazy=False)}</figure></section>"""


def end(title, line, wa_text):
    return f"""<section class="lp-end"><h2 style="margin-top:0">{bp.esc(title)}</h2><p>{bp.esc(line)}</p>
<a class="btn btn-wa" href="{bp.esc(bp.wa(wa_text))}" target="_blank" rel="noopener">💬 WhatsApp us 7 days a week</a>
<p class="lp-note" style="margin:12px 0 0">Tower E-004, Logix Blossom County, Sector 137, Noida · Clinic visits Mon–Sat, 10 am–8 pm</p></section>"""


# ------------------------------------------------------------------ Late Talkers (playful)
def late_talkers():
    wa_text = "Hi Vocalzz, my child isn't talking much yet. Child's age: "
    ages = [("🍼", "Under 18 months"), ("🧸", "18 months – 2 years"), ("🎈", "2 – 3 years"), ("🎒", "Older than 3")]
    signs = ["Says no words yet, or very few", "Doesn't point to show you things", "Doesn't join two words (\"more milk\", \"papa go\")",
             "Uses gestures or pulls you instead of words", "Family finds their speech hard to understand", "Stopped using words they used to say"]
    return f"""<style>{BASE}{THEMES["playful"]}</style><div class="lp">
{FLAG.format("Late Talkers pilot (playful style)") if PREVIEW else ""}
{hero("🎈 Play · Talk · Grow", '<span class="c1">Little words</span> <span class="c2">start</span> <span class="c3">with play!</span>',
      "Is your toddler taking a little longer to talk? At Vocalzz, children learn to talk through games, songs, picture cards and play, with an RCI-registered speech therapist who keeps every visit playful. You get easy play ideas to try at home too.",
      wa_text, "flashcards", "A therapist playing a picture-card game with a child at Vocalzz")}

<section class="lp-sec"><h2>🎯 Quick check for parents</h2><p class="lp-sub">Two taps. Not a diagnosis, just a friendly first step.</p>
<div class="lp-quiz" id="lq">
<div class="lp-q on" data-step="1"><h3>How old is your little one?</h3><div class="lp-ages">{"".join(f'<button type="button" data-age="{bp.esc(a)}"><b>{e}</b>{bp.esc(a)}</button>' for e, a in ages)}</div></div>
<div class="lp-q" data-step="2"><h3>Does any of this sound familiar?</h3><div class="lp-signs">{"".join(f'<button type="button" data-sign="{bp.esc(s)}">{bp.esc(s)}</button>' for s in signs)}</div>
<p style="text-align:center;margin:14px 0 0"><button type="button" class="btn btn-wa" id="lq-next">Show my next step ✨</button></p></div>
<div class="lp-q" data-step="3"><div class="lp-res" id="lq-res"></div><p style="text-align:center;margin:0"><a class="btn btn-wa" id="lq-wa" href="{bp.esc(bp.wa(wa_text))}" target="_blank" rel="noopener">💬 Send to our therapist</a></p>
<p class="lp-note" style="text-align:center;margin:10px 0 0">Every child is different and grows at their own pace.</p></div>
</div></section>

<section class="lp-sec"><h2>🧩 How we learn through play</h2><div class="lp-cards">
<div><b>🎵 Songs &amp; rhymes</b>Fun sounds and words your child wants to copy.</div>
<div><b>🧸 Toys &amp; picture cards</b>First words through games your child already loves.</div>
<div><b>🏠 Play plan for home</b>Simple activities for meals, bath and bedtime, after every session.</div>
</div></section>

<section class="lp-sec"><h2>📸 A peek inside</h2><div class="lp-room">
<figure>{img("play-room", "The colourful Vocalzz play room", sizes="(min-width:800px) 25vw, 50vw")}<figcaption>Our play room 🌈</figcaption></figure>
<figure>{img("sensory-room", "The Vocalzz sensory room", sizes="(min-width:800px) 25vw, 50vw")}<figcaption>Sensory room 🤸</figcaption></figure>
<figure>{img("waiting-room", "The Vocalzz waiting area", sizes="(min-width:800px) 25vw, 50vw")}<figcaption>Comfy waiting area 🛋️</figcaption></figure>
</div></section>

{doc_card("Dr. Tanu has spent over 10 years helping little ones find their first words, with sessions built around play so children enjoy coming back.")}
{steps([("Say hello 👋", "Tell us your child's age and what you've noticed on WhatsApp. We'll find a time that suits you."),
        ("Play together 🎲", "Your child plays while our therapist gently observes how they understand and communicate."),
        ("Your play plan 🌱", "Simple goals in plain words, and fun activities to try at home from day one.")])}

<section class="lp-sec"><h2>🤔 Parents often ask</h2>{bp.faq_html(LT_FAQS)}</section>
{end("Let's play, talk and grow together 🌈", "Send us your child's age and what you've noticed. We reply on WhatsApp 7 days a week.", wa_text)}
</div>
<script>
(function () {{
  var box = document.getElementById("lq"), age = "", picked = [];
  function show(n) {{ box.querySelectorAll(".lp-q").forEach(function (q) {{ q.classList.toggle("on", q.dataset.step == n); }}); }}
  box.querySelectorAll("[data-age]").forEach(function (b) {{ b.onclick = function () {{ age = b.dataset.age; show(2); }}; }});
  box.querySelectorAll("[data-sign]").forEach(function (b) {{ b.onclick = function () {{ b.classList.toggle("sel");
    var s = b.dataset.sign, i = picked.indexOf(s); if (i < 0) picked.push(s); else picked.splice(i, 1); }}; }});
  document.getElementById("lq-next").onclick = function () {{
    var n = picked.length;
    document.getElementById("lq-res").textContent = n === 0 ? "Lovely! If you're still unsure, a friendly chat can put your mind at rest. 😊"
      : n === 1 ? "You picked 1 sign. A quick chat with our speech therapist is a great next step. 🌱"
      : "You picked " + n + " signs. A play-based assessment can show what will help your child most. 🌈";
    document.getElementById("lq-wa").href = "{bp.WA}?text=" + encodeURIComponent("Hi Vocalzz, my child is " + age + ". Signs I noticed: " + (picked.join("; ") || "none") + ".");
    show(3);
  }};
}})();
</script>"""


# ------------------------------------------------------------------ Stammering (calm)
def stammering():
    wa_text = "Hi Vocalzz, I'd like to know about stammering therapy. Age: "
    return f"""<style>{BASE}{THEMES["calm"]}</style><div class="lp">
{FLAG.format("Stammering pilot (calm style)") if PREVIEW else ""}
{hero("Stammering · Stuttering · हकलाना", "Speak with more ease and confidence",
      "Stammering is common and it's nobody's fault. With an RCI-registered speech therapist, children, teens and adults learn practical ways to speak more easily, and practise for real situations like class, phone calls and interviews. At our Sector 137 clinic or online.",
      wa_text, "waiting-room", "The calm waiting area at Vocalzz, Sector 137")}

<section class="lp-sec"><h2>Is it a phase, or time for advice?</h2><p class="lp-sub">Many young children repeat words while their language grows quickly. Here's a simple guide.</p>
<div class="lp-vs">
<div><h3>Often a passing phase</h3><ul><li>Easy, relaxed repeating of whole words ("I-I-I want")</li><li>Started recently, comes and goes</li><li>Your child doesn't seem bothered</li></ul></div>
<div class="hl"><h3>Worth getting an assessment</h3><ul><li>It has lasted more than about 6 months</li><li>Getting stuck, tension, or blinking while speaking</li><li>Avoiding talking, or getting upset about it</li><li>Someone in the family stammers, or the person is a teen or adult</li></ul></div>
</div><p class="lp-note">This is general guidance, not a diagnosis. Every person is different.</p></section>

<section class="lp-sec"><h2>Practice for real life</h2><div class="lp-real">
<div><b>📞 Phone calls</b>Ordering food, calling a doctor, answering unknown numbers.</div>
<div><b>🎓 Class &amp; viva</b>Answering in class, reading aloud, presentations.</div>
<div><b>💼 Interviews &amp; meetings</b>Introducing yourself, speaking up at work.</div>
<div><b>👨‍👩‍👧 Parents of young children</b>Simple ways to respond at home, practised step by step.</div>
</div></section>

{doc_card("Dr. Tanu works with children, teens and adults who stammer, using practical techniques and real-life practice. She doesn't promise a cure; she focuses on what helps you speak more easily in daily life.")}
{steps([("Message us", "Tell us the person's age and what feels hardest when speaking. Teens and adults can message for themselves."),
        ("Assessment", "A relaxed conversation to understand the stammer, the situations that are hardest, and your goals."),
        ("Your practice plan", "Techniques to practise between sessions, at the clinic or online, reviewed with you regularly.")])}

<section class="lp-sec"><h2>Questions people ask</h2>{bp.faq_html(ST_FAQS)}</section>
{end("Take the first step", "Send us the age and your main concern. We reply on WhatsApp 7 days a week.", wa_text)}
</div>"""


def build(out: Path):
    (out / "photos" / "lp").mkdir(parents=True, exist_ok=True)
    for f in PHOTOS.glob("*.webp"):
        shutil.copy(f, out / "photos" / "lp" / f.name)
    old = bp.ROOT
    bp.ROOT = out
    try:
        bp.page("/lp-late-talkers/", "Late Talkers pilot | Vocalzz Speech & Audio", "Preview",
                [("Home", "/"), ("Child Not Talking Yet?", "/child-not-talking/")], late_talkers(), [])
        bp.page("/lp-stammering/", "Stammering pilot | Vocalzz Speech & Audio", "Preview",
                [("Home", "/"), ("Stammering Therapy", "/stammering-therapy/")], stammering(), [])
    finally:
        bp.ROOT = old


def build_live():
    """Publish: overwrite /child-not-talking/ and /stammering-therapy/ in public/ (same URLs as before)."""
    global PREVIEW
    PREVIEW = False
    dst = bp.ROOT / "photos" / "lp"
    dst.mkdir(parents=True, exist_ok=True)
    for f in PHOTOS.glob("*.webp"):
        shutil.copy(f, dst / f.name)
    svc = {s["slug"]: s for s in bp.SERVICES}
    for slug, body, faqs in [("child-not-talking", late_talkers(), LT_FAQS), ("stammering-therapy", stammering(), ST_FAQS)]:
        s = svc[slug]
        schema = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": s["h1"], "url": f"{bp.SITE}/{slug}/",
                   "about": {"@type": "MedicalTherapy", "name": s["name"]}, "provider": bp.CLINIC, "inLanguage": "en-IN"},
                  bp.faq_schema(faqs)]
        bp.page(f"/{slug}/", s["title"], s["desc"], [("Home", "/"), ("Services", "/services/"), (s["name"], f"/{slug}/")], body, schema)


if __name__ == "__main__":
    build(Path(sys.argv[1]))
