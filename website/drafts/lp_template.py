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
.lp .fee-line{margin:14px 0 0;font-weight:800;font-size:1.02rem;background:#fff;border:2px solid #1e6fd9;color:#0b1220;border-radius:14px;padding:10px 14px;display:inline-block}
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


CCTV = "📹 CCTV-equipped clinic"  # owner, 10 Dec 2026: clinic is CCTV-equipped (not on the Greater Noida comparison page)
TRUST = ["★ 4.9 on Google · 130 reviews", "Dr. Tanu Garg · BASLP · RCI registered", "Logix Blossom County, Sector 137", "Hindi & English"]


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


FEE = "Consultation ₹399 (fully adjusted if you take a therapy package) · Therapy from ₹600 per session"  # owner, 7 Dec 2026: same for everyone
HOME_FEE = "Consultation ₹399 (fully adjusted in your package) · Home visit fees shared on WhatsApp"


def hero(tag, h1_html, lead, wa_text, photo, alt, fee=FEE, cb=None):
    wa = bp.esc(bp.wa(wa_text))
    return f"""<section class="lp-hero"><div>
<span class="lp-tag">{tag}</span><h1>{h1_html}</h1><p class="lead">{bp.esc(lead)}</p>
<div class="cta-row"><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">💬 WhatsApp us</a><a class="btn btn-ghost" href="{bp.TEL}">📞 Call +91 99106 71188</a>{f'<button type="button" class="btn btn-cb" data-cb="{cb}">📞 Request a call back</button>' if cb else ""}</div>
{f'<p class="fee-line">💰 {bp.esc(fee)}</p>' if fee else ""}
<ul class="lp-trust">{"".join(f"<li>{bp.esc(t)}</li>" for t in (TRUST + [CCTV] if cb else TRUST))}</ul>{("\n" + bp.reviews_html(["anjali"] if cb == "stammering" else ["lalit", "anjali"])) if cb else ""}</div>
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
{hero("🎈 Little words start with play!", '<span class="c1">Child Not Talking Yet?</span> <span class="c2">Speech Delay Therapy</span> <span class="c3">in Noida</span>',
      "Is your 2- or 3-year-old not talking yet? At Vocalzz in Sector 137, Noida, children learn to talk through games, songs, picture cards and play, with an RCI-registered speech therapist who keeps every visit playful. You get easy play ideas to try at home too.",
      wa_text, "flashcards", "A therapist playing a picture-card game with a child at Vocalzz", cb="late_talker")}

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
{hero("Speak with more ease and confidence", "Stammering &amp; Stuttering Treatment in Noida",
      "Stammering is common and it's nobody's fault. With an RCI-registered speech therapist, children, teens and adults learn practical ways to speak more easily, and practise for real situations like class, phone calls and interviews. At our Sector 137 clinic or online.",
      wa_text, "waiting-room", "The calm waiting area at Vocalzz, Sector 137", cb="stammering")}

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


def _svc(slug):
    return {x["slug"]: x for x in bp.SERVICES}[slug]


def _room(items):
    return '<div class="lp-room">' + "".join(
        f'<figure>{img(n, a, sizes="(min-width:800px) 33vw, 50vw")}<figcaption>{c}</figcaption></figure>' for n, a, c in items) + "</div>"


def _cards(items, cls="lp-cards"):
    return f'<div class="{cls}">' + "".join(f"<div><b>{t}</b>{d}</div>" for t, d in items) + "</div>"


# ------------------------------------------------------------------ Child speech (playful)
CS_FAQS = [("Mera bachcha bolta hai par saaf nahi bolta. Kya speech therapy se madad milegi?",
            "Often, yes. Unclear speech is one of the most common reasons families come to us. An assessment shows which sounds are hard and why, and we give you simple practice for home. Every child is different.")] + []


def child_speech():
    wa_text = "Hi Vocalzz, I'd like to know about speech therapy for my child. Age: "
    s = _svc("speech-language-therapy")
    worries = [
        ("🧸 Not talking much yet", 'Fewer words than other children, or not joining words. <a href="/child-not-talking/">Take the 2-tap check →</a>'),
        ("🗣️ Speech is hard to understand", "Mixing up sounds (\"tat\" for \"cat\"), or family needs to translate for others."),
        ("🧩 Autism or social communication", "Understanding, gestures, play, eye contact and back-and-forth conversation."),
        ("💬 Stammering", 'Repeating sounds, stretching them or getting stuck. <a href="/stammering-therapy/">Stammering page →</a>'),
        ("👂 Understanding &amp; following instructions", "Finds it hard to understand questions or follow simple directions."),
        ("🍽️ Chewing or swallowing", "Difficulty with chewing, drinking or swallowing safely."),
    ]
    return f"""<style>{BASE}{THEMES["playful"]}.lp-worry{{display:grid;gap:12px}}@media (min-width:800px){{.lp-worry{{grid-template-columns:repeat(3,1fr)}}}}.lp-worry div{{background:#fff;border:2px solid var(--line);border-radius:20px;padding:16px}}.lp-worry b{{display:block;margin-bottom:4px;color:var(--ink2)}}</style><div class="lp">
{FLAG.format("Child speech (playful style)") if PREVIEW else ""}
{hero("🗣️ Helping little voices grow", '<span class="c1">Speech Therapy</span> <span class="c2">in Noida,</span> <span class="c3">Sector 137</span>',
      "Speech therapy for children near you in Sector 137, Noida: late talking, unclear speech, autism or stammering. Our RCI-registered speech therapist works through play, at our clinic, at home or online, and every visit ends with simple practice ideas for home.",
      wa_text, "play-room", "The colourful Vocalzz play room", cb="speech")}

<section class="lp-sec"><h2>Which sounds like your child?</h2><p class="lp-sub">Tap the one closest to your worry. You don't need a diagnosis to ask.</p>
<div class="lp-worry">{"".join(f"<div><b>{t}</b>{d}</div>" for t, d in worries)}</div></section>

<section class="lp-sec"><h2>🏠 3 things to try at home this week</h2>{_cards([
    ("Say it back, the right way", "If your child says \"tat\", smile and say \"Yes, a cat!\" No need to correct them."),
    ("Give choices", "\"Milk or juice?\" gives your child the words and a reason to use them."),
    ("Face-to-face time", "Get down to their level and play together for 10 minutes a day, screens off."),
])}</section>

<section class="lp-sec"><h2>📸 Where your child will play and learn</h2>{_room([
    ("sensory-room", "The Vocalzz sensory room", "Sensory room 🤸"),
    ("flashcards", "Picture-card play at Vocalzz", "Picture-card games 🥕"),
    ("waiting-room", "The Vocalzz waiting area", "Comfy waiting area 🛋️"),
])}</section>

{doc_card("Dr. Tanu leads speech therapy at Vocalzz and has helped children talk more clearly for over 10 years, planning together with our occupational therapists and special educator when a child needs more than one kind of support.")}
{steps([("Message us 👋", "Share your child's age and what you've noticed on WhatsApp."),
        ("Play-based assessment 🎲", "We play with your child to understand how they speak, understand and communicate."),
        ("Clear plan 🌱", "Goals in plain words, sessions that suit you, and home practice after every visit.")])}

<section class="lp-sec"><h2>🤔 Parents often ask</h2>{bp.faq_html(CS_FAQS + s["faqs"])}</section>
{end("Let's help your child find their words 🌈", "Send us your child's age and your main worry. We reply on WhatsApp 7 days a week.", wa_text)}
</div>"""


# ------------------------------------------------------------------ Greater Noida (playful)
def greater_noida():
    wa_text = "Hi Vocalzz, we live in Greater Noida. Child's age and concern: "
    s = _svc("speech-therapy-greater-noida")
    return f"""<style>{BASE}{THEMES["playful"]}</style><div class="lp">
{FLAG.format("Greater Noida (playful style)") if PREVIEW else ""}
{hero("📍 For Greater Noida &amp; Greater Noida West families", '<span class="c1">Speech therapy</span> <span class="c2">that fits</span> <span class="c3">your family</span>',
      "Come to our Sector 137 clinic right next to the Noida–Greater Noida Expressway, have therapy at home in some areas, or join online. Same RCI-registered speech therapist, same home practice plan.",
      wa_text, "sensory-room", "The Vocalzz sensory room")}

<section class="lp-sec"><h2>3 ways to get therapy</h2>{_cards([
    ("🏥 At our clinic", "Sector 137, next to the Noida–Greater Noida Expressway. Play room, sensory room and therapy rooms. Mon–Sat, 10 am–8 pm, by appointment."),
    ("🏠 At your home", "Speech therapy and OT home sessions in some parts of Greater Noida, depending on therapist availability. WhatsApp us your sector or society."),
    ("💻 Online", "Live online sessions with a parent joining, plus practice activities between sessions."),
])}<p class="lp-note" style="text-align:center">Many families mix them: assessment at the clinic, then some sessions at home or online.</p></section>

<section class="lp-sec"><h2>🚗 Getting to the clinic</h2>{_cards([
    ("📍 Where", "Tower E-004, Logix Blossom County, Sector 137, Noida 201304."),
    ("🛣️ From Greater Noida", "Straight up the Noida–Greater Noida Expressway; Sector 137 is right beside it. Allow a little extra time for your first visit."),
    ("⏰ Easy timings", "We can suggest session times that avoid the busiest traffic hours."),
])}</section>

<section class="lp-sec"><h2>📸 Inside our clinic</h2>{_room([
    ("play-room", "The colourful Vocalzz play room", "Play room 🌈"),
    ("flashcards", "Picture-card play at Vocalzz", "Picture-card games 🥕"),
    ("waiting-room", "The Vocalzz waiting area", "Waiting area 🛋️"),
])}</section>

{doc_card("Dr. Tanu works with many families from Greater Noida and Greater Noida West, at the clinic and online, with a plan that fits around school and work.")}
{steps([("Tell us your area 👋", "Share your sector or society, your child's age and your concern on WhatsApp."),
        ("Choose how 🗺️", "Clinic, home or online: we'll tell you what's possible for your area."),
        ("Start with an assessment 🌱", "Then a clear plan and home practice after every session.")])}

<section class="lp-sec"><h2>🤔 Families often ask</h2>{bp.faq_html(s["faqs"])}</section>
{end("Greater Noida, we're close by 🌈", "Tell us your area, your child's age and your concern. We reply on WhatsApp 7 days a week.", wa_text)}
</div>"""


# ------------------------------------------------------------------ Therapy at home (playful)
def home_therapy():
    wa_text = "Hi Vocalzz, I'd like to know about therapy at home. My area: "
    s = _svc("therapy-at-home")
    return f"""<style>{BASE}{THEMES["playful"]}.lp-vs{{display:grid;gap:14px}}@media (min-width:800px){{.lp-vs{{grid-template-columns:1fr 1fr}}}}.lp-vs div{{border-radius:20px;padding:18px 20px;border:2px solid var(--line);background:#fff}}.lp-vs h3{{margin-top:0}}.lp-vs ul{{margin:0;padding-left:1.1em}}</style><div class="lp">
{FLAG.format("Therapy at home (playful style)") if PREVIEW else ""}
{hero("🏠 Therapy in your own home", '<span class="c1">Speech Therapy &amp; Occupational Therapy</span> <span class="c2">at Home</span> <span class="c3">in Noida</span>',
      "Speech therapist and occupational therapist home visits in parts of Noida and Greater Noida. When coming to the clinic is hard, our therapists come to you. Your child practises with their own toys and routines, and you learn alongside.",
      wa_text, "flashcards", "A therapist playing a picture-card game with a child", fee=HOME_FEE, cb="home")}

<section class="lp-sec"><h2>What a home session looks like</h2>{steps([
    ("Settle in 🧸", "Our therapist starts with your child's own toys and a favourite activity."),
    ("Practise through play 🎲", "Speech or OT goals woven into games, mealtime or daily routines at home."),
    ("Your turn 🏠", "We show you exactly what to practise until the next visit.")]).replace("<h2>Your first visit</h2>", "")}</section>

<section class="lp-sec"><h2>Home or clinic?</h2><div class="lp-vs">
<div><h3>🏠 Home sessions suit</h3><ul><li>Very young children, or those who find new places hard</li><li>Families with a busy schedule or long travel</li><li>Practising in real routines: meals, bath, play</li></ul></div>
<div><h3>🏥 Clinic sessions suit</h3><ul><li>Sensory room and specialist equipment for OT</li><li>A fresh setting with fewer distractions</li><li>Combining speech, OT and special education in one visit</li></ul></div>
</div><p class="lp-note" style="text-align:center">Many families mix both. We'll suggest what fits after the assessment.</p></section>

<section class="lp-sec"><h2>📍 Where we visit</h2>{_cards([
    ("Noida", "Many sectors near Sector 137 and the Expressway."),
    ("Greater Noida &amp; Greater Noida West", "Some areas, depending on therapist availability."),
    ("Not sure?", "WhatsApp us your sector or society name and we'll tell you straight away."),
])}</section>

{doc_card("Home sessions are planned with Dr. Tanu, so goals stay the same whether your child is seen at home, at the clinic or online.")}
<section class="lp-sec"><h2>📸 Our clinic, if you'd like to visit too</h2>{_room([
    ("play-room", "The Vocalzz play room", "Play room 🌈"),
    ("sensory-room", "The Vocalzz sensory room", "Sensory room 🤸"),
    ("waiting-room", "The Vocalzz waiting area", "Waiting area 🛋️"),
])}</section>

<section class="lp-sec"><h2>🤔 Parents often ask</h2>{bp.faq_html(s["faqs"])}</section>
{end("Let's bring therapy home 🏠", "Send us your area, your child's age and what you need. We reply on WhatsApp 7 days a week.", wa_text)}
</div>"""


# ------------------------------------------------------------------ Online stammering for adults (calm) — owner 3 Dec
# Fees approved by owner 3 Dec: ₹13,500 / 15 × 30-min online sessions; ₹12,000 if paid in full upfront.
ONLINE_LIVE = False  # flip to True when the owner approves the preview → page goes live at /online-stammering-therapy/
OS_SLUG = "online-stammering-therapy"
OS_TITLE = "Online Stammering Therapy for Adults | Hindi & English | Vocalzz Speech & Audio"
OS_DESC = ("Online stammering (हकलाना) therapy for working adults anywhere in India: 30-minute one-to-one sessions on Zoom or "
           "Google Meet, evening and weekend slots, Hindi or English. 15 sessions ₹13,500, or ₹12,000 paid upfront.")
OS_FAQS = [
    ("Does online stammering therapy work as well as coming to the clinic?",
     "For many adults, yes. Much of the work is practising techniques and using them in real situations, and doing that from your own home or office is part of the therapy. After the first consultation we'll tell you honestly whether online suits you."),
    ("Will I stop stammering completely?",
     "No honest therapist can promise that. Therapy can help many adults speak more easily, stammer with less struggle and feel more in control in interviews, meetings and calls. Every person is different."),
    ("Interview ke liye prepare karna hai. Kya practice interview bhi ho sakta hai?",
     "Yes. We practise your self-introduction, common interview questions and phone or video rounds in sessions, step by step, once the basic techniques feel comfortable."),
    ("What do I need for the sessions?",
     "A laptop or phone with a camera, earphones, a quiet place and a stable internet connection. Sessions are on Zoom or Google Meet; we send the link before each session."),
    ("Can the 15 sessions fit around my job?",
     "Yes. Evening and weekend slots are available, and the 15 sessions can be spread out to suit your schedule (within about 6 months)."),
    ("Can sessions be in Hindi?",
     "Yes. Sessions are in Hindi or English, whichever you're more comfortable with."),
]


def online_stammering():
    # Every WhatsApp button on this page starts with "[Online Stammering Programme]" so these chats stand out in the
    # inbox (owner, 3 Dec: these are working professionals on the ₹900/session online programme, not the ₹600 clinic rate).
    wa_text = "[Online Stammering Programme] Hi Vocalzz, I'm a working professional and would like to know about online stammering therapy. My city: "
    wa_upfront = "[Online Stammering Programme] Hi Vocalzz, I'd like to join the 15-session online programme. My city: "
    return f"""<style>{BASE}{THEMES["calm"]}
.lp-fee{{display:grid;gap:14px}}@media (min-width:800px){{.lp-fee{{grid-template-columns:1fr 1fr}}}}
.lp-fee div{{border-radius:20px;padding:20px 22px;border:1px solid var(--line);background:#fff}}
.lp-fee div.hl{{border:2px solid #2f6fb3;background:#eef4fb}}
.lp-fee .amt{{font-family:var(--font-head);font-size:2.2rem;font-weight:700;color:var(--ink2);line-height:1.1;margin:.2em 0}}
.lp-fee .per{{color:var(--muted);font-weight:700}}
.lp-fee .tag{{display:inline-block;background:#2f6fb3;color:#fff;border-radius:999px;padding:3px 12px;font-size:.85rem;font-weight:800}}
</style><div class="lp">
{FLAG.format("Online stammering for adults (calm style)") if PREVIEW else ""}
{hero("Online · For working adults · Hindi &amp; English", "Speak with more ease in interviews, meetings and calls",
      "Online stammering (हकलाना) therapy from anywhere in India. One-to-one 30-minute sessions on Zoom or Google Meet with an RCI-registered speech therapist, with evening and weekend slots that fit around your job.",
      wa_text, "waiting-room", "The calm consultation area at Vocalzz", fee="Online programme: 15 sessions ₹13,500 · ₹12,000 if paid upfront")}

<section class="lp-sec"><h2>Built around your working day</h2><div class="lp-real">
<div><b>🌙 Evenings &amp; weekends</b>Book slots after office hours or on weekends.</div>
<div><b>⏱ 30-minute sessions</b>Short, focused sessions with practice to do between them.</div>
<div><b>💻 Zoom or Google Meet</b>Join from home or a quiet room at work. We send the link.</div>
<div><b>🗣 Hindi or English</b>Whichever you're more comfortable speaking in.</div>
</div></section>

<section class="lp-sec"><h2>Practice for the moments that matter</h2><p class="lp-sub">We start with techniques in calm conversation, then use them step by step in the situations you find hardest.</p>
<div class="lp-vs">
<div><h3>At work</h3><ul><li>Introducing yourself and speaking up in meetings and stand-ups</li><li>Phone and video calls, including with clients</li><li>Presentations and demos</li></ul></div>
<div class="hl"><h3>For interviews</h3><ul><li>Your self-introduction ("Tell me about yourself")</li><li>Common HR and technical-round questions, practised aloud</li><li>Phone and video interview rounds</li></ul></div>
</div><p class="lp-note">General information, not a diagnosis or a guarantee. Every person is different.</p></section>

<section class="lp-sec" id="fees"><h2>Fees</h2><div class="lp-fee">
<div><b>15-session programme</b><p class="amt">₹13,500</p><p class="per">₹900 per session · pay as you go</p></div>
<div class="hl"><span class="tag">Pay upfront and save ₹1,500</span><b style="display:block;margin-top:8px">15 sessions, paid in full</b><p class="amt">₹12,000</p><p class="per">₹800 per session</p></div>
</div><p class="lp-note">Sessions are 30 minutes, one-to-one, online. The 15 sessions can be spread to suit your schedule. Message us for the first consultation fee and available slots.</p>
<p style="margin-top:14px"><a class="btn btn-wa" href="{bp.esc(bp.wa(wa_upfront))}" target="_blank" rel="noopener">💬 Ask about the programme on WhatsApp</a></p></section>

{doc_card("Dr. Tanu and the Vocalzz speech therapists work with teens and adults who stammer, using practical techniques and real-life practice. They don't promise a cure; they focus on what helps you speak more easily at work and in daily life.")}

<section class="lp-sec"><h2>How it works</h2><div class="lp-steps">
<div><i>1</i><b>Message us</b>Tell us your city and what feels hardest when speaking: interviews, calls, meetings or something else.</div>
<div><i>2</i><b>Online consultation</b>A relaxed video call to understand your stammer, the situations that matter most and your goals.</div>
<div><i>3</i><b>Your 15-session plan</b>Techniques, practice between sessions and real-situation practice, reviewed with you as you go.</div>
</div></section>

<section class="lp-sec"><h2>Questions people ask</h2>{bp.faq_html(OS_FAQS)}</section>
{end("Take the first step today", "Send us your city and your main concern. We reply on WhatsApp 7 days a week.", wa_text)}
</div>"""


def build_online_stammering():
    schema = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": "Online stammering therapy for adults",
               "url": f"{bp.SITE}/{OS_SLUG}/", "about": {"@type": "MedicalTherapy", "name": "Stammering therapy"},
               "provider": bp.CLINIC, "inLanguage": "en-IN"}, bp.faq_schema(OS_FAQS)]
    bp.page(f"/{OS_SLUG}/", OS_TITLE, OS_DESC,
            [("Home", "/"), ("Stammering Therapy", "/stammering-therapy/"), ("Online for adults", f"/{OS_SLUG}/")],
            online_stammering(), schema)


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
        build_online_stammering()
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
    for slug, body, faqs in [("child-not-talking", late_talkers(), LT_FAQS), ("stammering-therapy", stammering(), ST_FAQS),
                             ("speech-language-therapy", child_speech(), CS_FAQS + _svc("speech-language-therapy")["faqs"]),
                             ("speech-therapy-greater-noida", greater_noida(), _svc("speech-therapy-greater-noida")["faqs"]),
                             ("therapy-at-home", home_therapy(), _svc("therapy-at-home")["faqs"])]:
        s = svc[slug]
        schema = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": s["h1"], "url": f"{bp.SITE}/{slug}/",
                   "about": {"@type": "MedicalTherapy", "name": s["name"]}, "provider": bp.CLINIC, "inLanguage": "en-IN"},
                  bp.faq_schema(faqs)]
        bp.page(f"/{slug}/", s["title"], s["desc"], [("Home", "/"), ("Services", "/services/"), (s["name"], f"/{slug}/")], body, schema,
                # owner, 10 Dec 2026: Greater Noida page left exactly as it was (comparison page), incl. the old floating buttons
                body_class="keep-floats" if slug == "speech-therapy-greater-noida" else "")
    if ONLINE_LIVE:
        build_online_stammering()


if __name__ == "__main__":
    build(Path(sys.argv[1]))
