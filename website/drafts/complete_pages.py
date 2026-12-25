"""LIVE since 21 Dec 2026 (owner: "make every single page go live today"): "complete" landing pages + new autism page.
build_pages.py calls write(ROOT, preview=False) after lp_template.build_live(), so a normal rebuild keeps them.

Owner's brief: every page people land on (speech, late talkers, stammering, voice, adults, OT, special education, home
therapy, autism) should feel like a complete website on its own: team, photos, trust/RCI strip, reviews, fees, services,
FAQ, visit details, so nobody needs to open another page. Plus an autism guide on the speech page and a separate
autism page.

Rules kept: no behaviour therapist claims, and ABA is not mentioned at all, neither offered nor denied (owner, 21 Dec: team =
speech, OT, special educator); no cure or timeline
promises; no hearing in paid-ad pages; CCTV wording "CCTV-equipped clinic"; WhatsApp first, call second; only the 4
owner-approved review quotes. Greater Noida page is left as it is (owner, 10 Dec).

Was planned as an old-vs-new page test after 10 Jan; the owner chose to put all 9 pages live on 21 Dec instead.
Exception (owner, 21 Dec): the NEW autism page is live now (it replaced the closed behavioural therapy page), built with
--live-autism. Dr. Tanu checked all clinical texts on 21 Dec.

Run:  python3 drafts/complete_pages.py <output_dir>     → preview site in <output_dir> (noindex, no Google tag)
      python3 drafts/complete_pages.py --live-autism     → writes the live /autism-therapy/ page into public/
"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import build_pages as bp  # noqa: E402
import lp_template as lt  # noqa: E402

lt.PREVIEW = False  # we add our own preview banner
FLAG = '<p class="lp-flag">PREVIEW ONLY · complete page draft, 21 Dec 2026 · Not live. Dr. Tanu to check clinical text.</p>'
PACKAGE = "Consultation ₹399 (fully adjusted if you take a therapy package) · Therapy starting from ₹633 per session"  # owner, 21 Dec 2026: never the ₹9,500 package; "starting from ₹633" is fine

# ------------------------------------------------------------------ shared CSS for the new blocks
KIT_CSS = """<style>
.kit-cred{display:grid;gap:10px;grid-template-columns:repeat(2,1fr);margin:18px 0 6px;padding:0;list-style:none}
@media (min-width:900px){.kit-cred{grid-template-columns:repeat(4,1fr)}}
.kit-cred li{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px;font-size:.92rem;color:#3b4060}
.kit-cred b{display:block;color:var(--ink2);font-size:1rem}
.kit-nav{display:flex;gap:8px;overflow-x:auto;padding:10px 2px;margin:6px 0 0;scrollbar-width:none}
.kit-nav a{flex:0 0 auto;background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-weight:800;font-size:.9rem;color:var(--ink2);text-decoration:none}
.kit-why{display:grid;gap:12px}@media (min-width:800px){.kit-why{grid-template-columns:repeat(3,1fr)}}
.kit-why div{background:#fff;border:1px solid var(--line);border-radius:20px;padding:16px}
.kit-why b{display:block;color:var(--ink2);margin-bottom:4px;font-size:1.05rem}
.kit-team{display:grid;gap:12px;max-width:420px;margin:0 auto}
.kit-team article{background:#fff;border:1px solid var(--line);border-radius:20px;padding:14px;text-align:center}
.kit-team .av{width:140px;height:140px;border-radius:50%;margin:0 auto 8px;overflow:hidden;display:grid;place-items:center;background:#e9f4ff;font-weight:900;font-size:1.6rem;color:#1e6fd9}
.kit-team .av img{width:100%;height:100%;object-fit:cover}
.kit-team h3{margin:.2em 0;font-size:1.05rem}.kit-team p{margin:0;font-size:.9rem;color:#5a5f78}
.kit-chart{max-width:560px;margin:16px auto 0}.kit-chart img{width:100%;height:auto;border-radius:18px;display:block}
.kit-gal{display:grid;gap:12px;grid-template-columns:repeat(2,1fr)}@media (min-width:800px){.kit-gal{grid-template-columns:repeat(4,1fr)}}
.kit-gal figure{margin:0;background:#fff;padding:6px 6px 10px;border-radius:14px;box-shadow:0 6px 16px rgba(31,37,71,.10)}
.kit-gal img{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:9px;display:block}
.kit-gal figcaption{text-align:center;font-weight:800;color:var(--ink2);font-size:.9rem;margin-top:6px}
.kit-svc{display:grid;gap:12px;grid-template-columns:repeat(2,1fr)}@media (min-width:800px){.kit-svc{grid-template-columns:repeat(4,1fr)}}
.kit-svc a{display:block;background:#fff;border:2px solid var(--line);border-radius:18px;padding:14px;color:var(--ink2);text-decoration:none}
.kit-svc a:hover{border-color:#2f8fe8}.kit-svc b{display:block;margin-bottom:3px}.kit-svc span{display:block;color:#5a5f78;font-size:.9rem}
.kit-fees{display:grid;gap:12px}@media (min-width:800px){.kit-fees{grid-template-columns:repeat(3,1fr)}}
.kit-fees div{background:#fff;border:2px solid #1e6fd9;border-radius:20px;padding:16px;text-align:center}
.kit-fees strong{display:block;font-size:1.7rem;color:#0b1220}.kit-fees span{color:#5a5f78;font-size:.92rem}
.kit-rv{display:grid;gap:12px}@media (min-width:800px){.kit-rv{grid-template-columns:repeat(2,1fr)}}
.kit-rv .rv{max-width:none}
.kit-visit{display:grid;gap:14px;background:#fff;border:1px solid var(--line);border-radius:24px;padding:18px}
@media (min-width:800px){.kit-visit{grid-template-columns:1fr 1fr}}
.kit-visit ul{margin:0;padding-left:1.1em}.kit-visit li{margin:.3em 0}
.kit-art{background:#fff;border:1px solid var(--line);border-radius:24px;padding:20px 20px 8px;max-width:860px;margin:0 auto}
.kit-art h3{margin:1.1em 0 .3em;color:var(--ink2)}.kit-art p,.kit-art li{line-height:1.65}
.kit-art .by{color:#5a5f78;font-size:.9rem;margin-top:-4px}
.kit-signs{display:grid;gap:10px}@media (min-width:800px){.kit-signs{grid-template-columns:repeat(2,1fr)}}
.kit-signs div{background:#fff;border:1px solid var(--line);border-left:5px solid #9b7bff;border-radius:14px;padding:12px 14px}
.kit-honest{background:#fff8e6;border:1px solid #ffe2a8;border-radius:18px;padding:14px 16px;max-width:860px;margin:14px auto 0}
</style>"""


def pic(folder, name, alt, sizes="(min-width:800px) 25vw, 50vw"):
    return (f'<img src="/photos/{folder}/{name}-640.webp" srcset="/photos/{folder}/{name}-640.webp 640w, /photos/{folder}/{name}-1200.webp 1200w" '
            f'sizes="{sizes}" width="640" height="640" loading="lazy" decoding="async" alt="{bp.esc(alt)}">')


# ------------------------------------------------------------------ trust / credentials strip
def cred_strip(adult=False, clinic_only=False):
    items = [("RCI registered", "Dr. Tanu Garg, BASLP"),
             ("10+ years", "Previously at BL Kapoor Hospital &amp; Fortis Noida"),
             ("★ 4.9 on Google", "From 130 family reviews"),
             ("📹 CCTV-equipped clinic", "Logix Blossom County, Sector 137"),
             ("One team, one plan", "Speech, OT &amp; special education" if not adult else "Speech, voice &amp; OT"),
             ("Home guidance", "Practice ideas after every session"),
             ("One-to-one sessions", "Face to face at our Sector 137 clinic") if clinic_only else
             ("Clinic, home or online", "Home visits in parts of Noida &amp; Greater Noida"),
             ("Hindi &amp; English", "WhatsApp us 7 days a week")]
    return '<ul class="kit-cred" aria-label="Why families trust Vocalzz">' + "".join(f"<li><b>{t}</b>{d}</li>" for t, d in items) + "</ul>"


def jump_nav(extra=None):
    items = (extra or []) + [("#team", "Our team"), ("#clinic", "Clinic photos"), ("#fees", "Fees"), ("#reviews", "Reviews"),
                             ("#services", "All therapies"), ("#faq", "FAQ"), ("#visit", "Visit us")]
    return '<nav class="kit-nav" aria-label="On this page">' + "".join(f'<a href="{h}">{t}</a>' for h, t in items) + "</nav>"


# ------------------------------------------------------------------ team
# owner, 21 Dec 2026: individual card for Dr. Tanu only; the whole team stays in the team chart below it
TEAM = [("dr-tanu", "Dr. Tanu Garg", "Founder · Speech-Language Therapist &amp; Audiologist · BASLP · RCI registered · 10+ years, previously at BL Kapoor Hospital &amp; Fortis Noida")]


def team_full(line):
    cards = ""
    for photo, name, role in TEAM:
        if photo == "dr-tanu":
            av = '<img src="/photos/lp/dr-tanu-640.webp" alt="" width="640" height="640" loading="lazy" decoding="async">'
        elif photo:
            av = f'<img src="/team/{photo}.webp" alt="" width="400" height="400" loading="lazy" decoding="async">'
        else:
            av = "".join(w[0] for w in name.split()[:2])
        cards += f'<article><div class="av" aria-hidden="true">{av}</div><h3>{name}</h3>{f"<p>{role}</p>" if role else ""}</article>'
    return f"""<section class="lp-sec" id="team"><h2>👩‍⚕️ Meet the team</h2><p class="lp-sub">{bp.esc(line)}</p>
<div class="kit-team">{cards}</div>
<div class="kit-chart"><img src="/photos/team-chart-1080.webp?v=4" srcset="/photos/team-chart-540.webp?v=4 540w, /photos/team-chart-1080.webp?v=4 1080w" sizes="(min-width: 600px) 560px, 100vw" width="1080" height="1015" loading="lazy" decoding="async" alt="The Vocalzz team chart: Dr. Tanu Garg, Minhaj Hashmi, Tanishk Kaushik, Javed Raza, Manu Agrawal and Parikshit"></div>
<p class="lp-note" style="text-align:center">Our therapists share notes and agree goals together, and after every session you get simple activities to practise at home.</p></section>"""


# ------------------------------------------------------------------ photos
# 22 Dec 2026: owner's own clinic photos (sorted and approved by the owner), in public/photos/clinic/
# Children's faces are never visible: blurred or left out. No location data in the files.
CLINIC = {
    "consultation-room": ("Dr. Tanu Garg's consultation room at Vocalzz, Sector 137, Noida", "Consultation room"),
    "consultation-room-doorway": ("The Vocalzz consultation room seen from the doorway", "Consultation room"),
    "reception": ("Vocalzz reception with the clinic's glass door and awards shelf", "Reception"),
    "dr-tanu-awards": ("Awards received by Dr. Tanu Garg, on display at the Vocalzz clinic", "Dr. Tanu's awards"),
    "kids-corner-rainbow": ("Rainbow-themed children's corner in the Vocalzz waiting area", "Children's corner"),
    "kids-corner-wide": ("Children's corner with poufs in the Vocalzz waiting area", "Children's corner"),
    "learning-charts-hindi-english": ("Hindi varnamala and numbers learning charts used in therapy at Vocalzz", "Hindi &amp; English charts"),
    "speech-therapy-room": ("Speech therapy room at Vocalzz with play mats and a child-sized therapy chair", "Speech therapy room"),
    "dr-tanu-oral-motor-activity": ("Dr. Tanu Garg guiding an oral-motor activity during a speech therapy session", "Oral-motor activity"),
    "dr-tanu-speech-session": ("Dr. Tanu Garg smiling during a speech therapy session with a child", "Dr. Tanu in a session"),
    "dr-tanu-speech-closeup": ("Dr. Tanu Garg focused on a speech therapy activity", "Speech therapy session"),
    "ot-balance-activity": ("An occupational therapist guiding a child on a balance activity with foam blocks", "OT balance activity"),
    "ot-room-session": ("A child on foam blocks during an occupational therapy session in the Vocalzz OT room", "OT session"),
    "ot-session-wide": ("An occupational therapy session in the Vocalzz sensory and OT room", "OT session"),
    "ot-hands-on-guidance": ("An occupational therapist giving hands-on guidance during a balance activity", "Hands-on guidance"),
    "ot-reach-activity": ("An occupational therapist supporting a child reaching for a block beside the soft ramp", "Balance and reaching"),
    "fine-motor-materials": ("Fine motor materials at Vocalzz: sensory bins, bean bags and wooden peg sorters", "Fine motor materials"),
    "balance-cones-domes": ("Cones and spiky balance domes in the Vocalzz OT room", "Balance equipment"),
    "stacking-rings": ("Rainbow stacking rings, cones and a foam roller in the Vocalzz OT room", "Stacking rings"),
    "weighted-vest": ("A weighted vest and hurdles in the Vocalzz OT room", "Weighted vest"),
    "rings-wall-rod": ("Coloured rings on a wall rod in the Vocalzz OT room", "Coloured rings"),
    "rings-wall-rod-bright": ("Bright play rings used in occupational therapy activities", "Play rings"),
    "foam-ramp-steps": ("Soft foam ramp and steps in the Vocalzz OT room", "Ramp and steps"),
    "ot-room-low-angle": ("The Vocalzz OT room with gym balls, a tyre, swings and a soft ramp", "OT room"),
    "ot-room": ("The Vocalzz sensory and occupational therapy room, Sector 137, Noida", "Sensory &amp; OT room"),
    "climbing-wall": ("Children's climbing wall in the Vocalzz OT room", "Climbing wall"),
    "climbing-wall-gym-balls": ("Climbing wall, gym balls and ramp in the Vocalzz OT room", "Climbing wall"),
    "ot-room-swings": ("The OT room with bolster swing, tyre swing, lycra hammock and wall ladder", "Swings &amp; ladder"),
    "sensory-swings": ("Sensory swings at Vocalzz: tyre swing, bolster swing and lycra hammock", "Sensory swings"),
    "cctv-camera": ("A CCTV camera in a Vocalzz therapy room", "CCTV-equipped clinic"),
    "bolster-swing": ("Bolster swing with the climbing wall behind it in the Vocalzz OT room", "Bolster swing"),
}
GAL = {  # which photos each page shows, in order (proposed 22 Dec 2026; the page's top photo is left out so it isn't shown twice)
    "speech": ["speech-therapy-room", "dr-tanu-oral-motor-activity", "dr-tanu-speech-closeup", "consultation-room", "learning-charts-hindi-english", "reception", "kids-corner-rainbow", "ot-room", "dr-tanu-awards", "cctv-camera"],
    "late": ["dr-tanu-speech-session", "dr-tanu-oral-motor-activity", "speech-therapy-room", "learning-charts-hindi-english", "kids-corner-rainbow", "ot-room-session", "reception", "dr-tanu-awards", "cctv-camera"],
    "stammer": ["dr-tanu-speech-session", "speech-therapy-room", "dr-tanu-speech-closeup", "reception", "consultation-room-doorway", "dr-tanu-awards", "cctv-camera"],
    "adults": ["consultation-room", "consultation-room-doorway", "reception", "speech-therapy-room", "ot-room-low-angle", "dr-tanu-awards", "cctv-camera"],
    "voice": ["consultation-room-doorway", "reception", "speech-therapy-room", "dr-tanu-awards", "cctv-camera"],
    "ot": ["ot-balance-activity", "ot-room", "ot-room-session", "climbing-wall", "sensory-swings", "ot-session-wide", "ot-hands-on-guidance", "ot-reach-activity", "ot-room-swings", "bolster-swing", "ot-room-low-angle", "foam-ramp-steps", "fine-motor-materials", "balance-cones-domes", "stacking-rings", "weighted-vest", "rings-wall-rod-bright", "rings-wall-rod", "cctv-camera"],
    "sped": ["learning-charts-hindi-english", "fine-motor-materials", "consultation-room", "kids-corner-rainbow", "speech-therapy-room", "dr-tanu-speech-session", "reception", "dr-tanu-awards", "cctv-camera"],
    "home": ["dr-tanu-speech-session", "ot-balance-activity", "fine-motor-materials", "learning-charts-hindi-english", "speech-therapy-room", "ot-room", "reception", "dr-tanu-awards"],
    "gn": ["reception", "speech-therapy-room", "dr-tanu-oral-motor-activity", "kids-corner-rainbow", "ot-room", "consultation-room", "dr-tanu-awards", "cctv-camera"],
    "autism": ["ot-room-session", "ot-balance-activity", "ot-room", "climbing-wall", "sensory-swings", "kids-corner-rainbow", "speech-therapy-room", "stacking-rings", "cctv-camera", "reception", "dr-tanu-awards"],
}


def gallery(current, adult=False):
    names = GAL.get(current) or GAL["adults" if adult else "speech"]
    figs = "".join(f"<figure>{pic('clinic', n, CLINIC[n][0])}<figcaption>{CLINIC[n][1]}</figcaption></figure>" for n in names)
    return f"""<section class="lp-sec" id="clinic"><h2>📸 Inside our clinic</h2><p class="lp-sub">Tower E-004, Logix Blossom County, Sector 137, Noida. A CCTV-equipped clinic.</p><div class="kit-gal">{figs}</div></section>"""


# ------------------------------------------------------------------ why us, fees, reviews, services, visit
def why_us(adult=False, clinic_only=False):
    who = "you" if adult else "your child"
    items = [("🤝 One team, one plan", f"Speech therapy, occupational therapy and special education in one clinic. Therapists plan together around {who}."),
             ("🏠 Practice for home", "After every session you get simple activities to practise at home, because practice between visits matters."),
             ("🎓 Qualified lead therapist", "Dr. Tanu Garg: BASLP, RCI registered, 10+ years, previously at BL Kapoor Hospital and Fortis Noida."),
             ("📍 Easy to reach", "Inside Logix Blossom County, Sector 137, beside the Noida–Greater Noida Expressway."),
             ("🏥 One-to-one at our clinic", "Autism support works best face to face, so every session is one-to-one at our clinic in Sector 137, with our sensory room and therapy rooms.") if clinic_only else
             ("💻 Clinic, home or online", "Clinic sessions, home sessions of speech and OT in parts of Noida and Greater Noida, or online."),
             ("🙏 Honest advice", "Every person is different. We don't promise cures or timelines; we set realistic goals and review them with you.")]
    return '<section class="lp-sec"><h2>💛 Why families choose Vocalzz</h2><div class="kit-why">' + "".join(
        f"<div><b>{t}</b>{d}</div>" for t, d in items) + "</div></section>"


def fees(home=False, clinic_only=False):
    # owner, 21 Dec 2026: third box = home AND online sessions on every page
    third = ("Home &amp; online sessions", "Available", "Home visit fees shared on WhatsApp; depends on your area") if home else \
            ("Home &amp; online sessions", "Available", "Home visits in parts of Noida &amp; Greater Noida. Ask us on WhatsApp")
    if clinic_only:  # owner, 21 Dec 2026: autism = one-to-one sessions at the clinic, never home/online
        third = ("One-to-one sessions", "At our clinic", "Face to face in Sector 137, Noida. Ask us on WhatsApp for times")
    return f"""<section class="lp-sec" id="fees"><h2>💰 Clear fees</h2><p class="lp-sub">No hidden charges. We tell you everything before you start.</p>
<div class="kit-fees"><div><span>First consultation</span><strong>₹399</strong><span>Fully adjusted if you take a package</span></div>
<div><span>Therapy sessions</span><strong>From ₹633</strong><span>Per session. We explain the plan and fees before you start</span></div>
<div><span>{third[0]}</span><strong style="font-size:1.25rem">{third[1]}</strong><span>{third[2]}</span></div></div></section>"""


def reviews(adult=False, exclude=()):
    keys = [k for k in (["anjali", "murtaza"] if adult else ["lalit", "abuzar", "anjali", "murtaza"]) if k not in exclude]
    items = "".join(f'<figure class="rv"><blockquote>“{bp.esc(bp.REVIEWS[k][1])}”</blockquote><figcaption><span class="rv-stars" aria-label="5 out of 5 stars">★★★★★</span> '
                    f'{bp.esc(bp.REVIEWS[k][0])} · Google review</figcaption></figure>' for k in keys)
    return f"""<section class="lp-sec" id="reviews"><h2>⭐ 4.9 on Google from 130 reviews</h2><p class="lp-sub">What families say about us on Google.</p>
{f'<div class="kit-rv">{items}</div>' if items else ""}<p style="text-align:center;margin-top:14px"><a class="rv-all" href="{bp.GOOGLE_REVIEWS_URL}" target="_blank" rel="noopener">Read all 130 reviews on Google →</a></p></section>"""


SVC = {
    "speech": ("🗣️ Speech therapy", "Late talking, unclear speech, autism, stammering", "/speech-language-therapy/"),
    "late": ("🧸 Late talkers", "Not talking yet, or very few words", "/child-not-talking/"),
    "autism": ("🧩 Autism support", "Speech, OT &amp; special education, one plan", "/autism-therapy/"),
    "stammer": ("💬 Stammering", "Children, teens and adults", "/stammering-therapy/"),
    "ot": ("🤸 Occupational therapy", "Sensory, fine motor, handwriting, daily skills", "/occupational-therapy/"),
    "sped": ("📚 Special education", "Learning difficulties, dyslexia, school support", "/special-education/"),
    "home": ("🏠 Therapy at home", "Speech &amp; OT home visits in parts of Noida", "/therapy-at-home/"),
    "adults": ("👩‍💼 Adult speech therapy", "After a stroke, unclear speech, confidence", "/speech-therapy-adults/"),
    "voice": ("🎤 Voice therapy", "Hoarse, tired or strained voice", "/voice-therapy/"),
}


def services(current, adult=False):
    # owner, 21 Dec 2026: autism support is the FIRST block on every page, the autism page included
    order = ["autism", "adults", "voice", "stammer", "speech", "ot", "home", "late", "sped"] if adult else \
            ["autism", "speech", "late", "stammer", "ot", "sped", "home", "adults", "voice"]
    cards = "".join(f'<a href="{SVC[k][2]}"><b>{SVC[k][0]}</b><span>{SVC[k][1]}</span></a>' for k in order if k == "autism" or k != current)
    return f"""<section class="lp-sec" id="services"><h2>🏠 Every therapy under one roof</h2><p class="lp-sub">If more than one kind of support is needed, it's all here, planned by one team.</p><div class="kit-svc">{cards}</div></section>"""


def visit():
    return f"""<section class="lp-sec" id="visit"><h2>📍 Visit us</h2><div class="kit-visit">
<div><h3 style="margin-top:0">Vocalzz Speech &amp; Audio</h3><ul>
<li>Tower E-004, Logix Blossom County, Sector 137, Noida, Uttar Pradesh 201304</li>
<li>Clinic visits Monday to Saturday, 10 am to 8 pm, by appointment</li>
<li>WhatsApp and calls answered 7 days a week</li>
<li>Email: <a href="mailto:contactus@vocalzz.com">contactus@vocalzz.com</a></li></ul></div>
<div><p style="margin-top:0">Right beside the Noida–Greater Noida Expressway, easy to reach from Noida, Greater Noida and Greater Noida West.</p>
<div class="cta-row"><a class="btn btn-wa" href="{bp.esc(bp.wa('Hi Vocalzz, I would like to book a consultation.'))}" target="_blank" rel="noopener">💬 WhatsApp us</a>
<a class="btn btn-ghost" href="{bp.TEL}">📞 Call +91 99106 71188</a>
<a class="btn btn-ghost" href="{bp.GOOGLE_REVIEWS_URL}" target="_blank" rel="noopener">🗺️ Directions</a></div></div></div></section>"""


def kit_tail(current, adult=False, home=False, clinic_only=False, team_line="Speech therapy, occupational therapy and special education in one clinic, so your child gets one joined-up plan.", shown=()):
    return why_us(adult, clinic_only) + team_full(team_line) + gallery(current, adult) + reviews(adult, shown) + fees(home, clinic_only) + services(current, adult)


def _shown(body):
    """Review quotes already in the hero, so the reviews section doesn't repeat them."""
    return {k for k, (name, _) in bp.REVIEWS.items() if bp.esc(name) + " · Google review" in body}


def faq_sec(faqs, title="🤔 Questions families ask"):
    return f'<section class="lp-sec" id="faq"><h2>{title}</h2>{bp.faq_html(faqs)}</section>'


# ------------------------------------------------------------------ autism content
AUTISM_SIGNS = ["Not responding to their name most of the time", "Little eye contact, or rarely pointing to show you things",
                "Few words for their age, or has stopped using words they used to say",
                "Repeats words or lines from videos (echolalia) rather than using them to ask for things",
                "Prefers playing alone, or plays with toys in the same way again and again (lining up, spinning)",
                "Very strong reactions to sounds, textures, food or changes in routine"]

AUTISM_FAQS = [
    ("Do I need an autism diagnosis before starting therapy?",
     "No. You can book an assessment without a diagnosis. A formal autism diagnosis is made by a developmental paediatrician or child psychologist; we can guide you on that, and therapy for communication and daily skills can start alongside."),
    ("Mera bachcha 2 saal ka hai aur nahi bolta. Kya yeh autism hai?",
     "Late talking on its own doesn't mean autism. Our team looks at communication, play and social interaction during the assessment, and explains what we see in simple words. We don't diagnose on WhatsApp."),
    ("Can therapy cure autism?",
     "Autism isn't an illness to be cured, and we never promise results or timelines. Therapy may help a child communicate, understand others, manage sensory needs and become more independent. Every child is different."),
    ("Which therapy will my child need?",
     "It depends on your child. Many autistic children work with our speech therapist and occupational therapist, and some also with our special educator. After the assessment we explain what we suggest and why."),
    ("Are sessions at the clinic, at home or online?",
     "Autism support works best face to face, so sessions are one-to-one at our clinic in Sector 137, Noida. After every session you get simple activities to practise at home."),
    ("What are the fees?",
     "The first consultation is ₹399, fully adjusted if you take a therapy package. Therapy starts from ₹633 per session; after the assessment we explain the suggested plan and its fees before you start."),
]


def autism_article(standalone=False):
    """Parent guide: speech therapy for autistic children (on the speech page; shorter intro on the autism page)."""
    head = "" if standalone else '<section class="lp-sec" id="autism"><h2>🧩 Speech therapy for autistic children: a guide for parents</h2><p class="lp-sub">If you are searching for speech therapy for an autistic child, start here.</p>'
    tail = "" if standalone else "</section>"
    tips_h = "3 things you can try at home this week" if standalone else "Home tips for autistic children"  # speech page already has its own "3 things to try at home" section
    return f"""{head}<article class="kit-art"><p class="by">By the Vocalzz therapy team, led by Dr. Tanu Garg (BASLP, RCI registered)</p>
<p>Many autistic children find communication hard in their own way. Some speak very few words, some talk a lot but find conversation difficult, and some repeat lines from videos. Speech therapy looks at how your child understands, communicates and plays, and builds from what they can already do.</p>
<h3>What speech therapy works on</h3><ul>
<li><b>Understanding:</b> following simple instructions, understanding words and routines.</li>
<li><b>Shared attention:</b> looking, pointing and showing, which come before many words.</li>
<li><b>Ways to communicate:</b> words, gestures and picture cards, so your child can ask for what they want and feel less frustrated.</li>
<li><b>Words and sentences:</b> first words, then joining words, at your child's pace.</li>
<li><b>Play and conversation:</b> turn-taking, back-and-forth play and simple conversation.</li>
<li><b>Echolalia:</b> repeated words are treated as a starting point, gently turned into useful language.</li></ul>
<h3>What a session looks like</h3>
<p>Sessions are built around play and your child's interests: toys, songs, picture cards, everyday routines. You are part of it. At the end of every session we show you one or two simple things to practise at home, at mealtime, bath time or play.</p>
<h3>Why the whole team matters</h3>
<p>Communication is easier when a child feels calm and regulated. Our <b>occupational therapist</b> works on sensory needs, attention and daily skills, and our <b>special educator</b> on learning readiness, routines and school skills. They plan together with the speech therapist, so your child works towards one shared set of goals.</p>
<h3>{tips_h}</h3><ul>
<li><b>Follow their lead:</b> join the play your child chooses, and name what they are doing in 1–2 words.</li>
<li><b>Pause and wait:</b> hold a favourite toy and wait a few seconds, giving your child a reason to look, point or say a word.</li>
<li><b>Show and say:</b> use a gesture or picture together with the word ("more", "open", "finished").</li></ul>
<h3>When to seek advice</h3>
<p>If you notice signs like little eye contact, not responding to their name, few words or very repetitive play, an assessment can help you understand your child. You don't need a diagnosis to book. Every child is different, and we don't promise cures or timelines; we set realistic goals with you and review them regularly.</p>
{"" if standalone else '<p><a class="btn btn-wa" href="/autism-therapy/">Read about autism support at Vocalzz →</a></p>'}
</article>{tail}"""


def autism_page():
    wa_text = "Hi Vocalzz, I'd like to know about autism support for my child. Child's age: "
    return f"""<style>{lt.BASE}{lt.THEMES["playful"]}</style>{KIT_CSS}<div class="lp">{FLAG}
{lt.hero("🧩 Every child communicates in their own way", '<span class="c1">Autism Therapy</span> <span class="c2">&amp; Early Support</span> <span class="c3">in Noida</span>',
         "An autism therapy centre in Sector 137, Noida: speech therapy, occupational therapy and special education for autistic children, under one roof. One team plans together around your child, and you get simple ideas to practise at home after every session. No diagnosis needed to book an assessment.",
         wa_text, "sensory-room", "The Vocalzz sensory room, Sector 137, Noida", fee=PACKAGE, cb="speech")}
{cred_strip(clinic_only=True)}
{jump_nav([("#signs", "Signs"), ("#how", "How we help"), ("#early", "Early support")])}

<section class="lp-sec" id="signs"><h2>👀 Signs parents often notice</h2><p class="lp-sub">These can have many reasons. They are not a diagnosis; they are a good reason to get advice.</p>
<div class="kit-signs">{"".join(f"<div>{bp.esc(s)}</div>" for s in AUTISM_SIGNS)}</div>
<p style="text-align:center;margin-top:16px"><a class="btn btn-wa" href="{bp.esc(bp.wa(wa_text))}" target="_blank" rel="noopener">💬 Tell us what you've noticed</a></p></section>

<section class="lp-sec" id="how"><h2>🤝 How our team helps</h2><p class="lp-sub">Three therapies, one shared plan for your child.</p>
<article class="kit-art">
<h3>🗣️ Speech therapy for autism</h3>
<p>Our speech therapist works on understanding, shared attention (looking, pointing, showing), ways to communicate such as gestures and picture cards, first words and sentences, and back-and-forth play and conversation. Sessions follow your child's interests, and you get simple practice ideas for home. <a href="/speech-language-therapy/#autism">Read our parent guide to speech therapy for autistic children →</a></p>
<h3>🤸 Occupational therapy for autism</h3>
<p>Many autistic children feel sounds, touch or movement more strongly than others. Our occupational therapist uses sensory integration activities in our sensory room, and works on attention and sitting for longer, fine motor skills, and daily living skills like eating, dressing and toileting.</p>
<h3>📚 Special education for autism</h3>
<p>Our special educator builds learning readiness: following routines with visual schedules, waiting and taking turns, early academics and school skills, at your child's own pace and planned with the therapists.</p>
</article></section>

<section class="lp-sec" id="early"><h2>🌱 Early intervention for autism</h2>
<article class="kit-art"><p>Getting support early is often helpful, because young children learn quickly through play and everyday routines, and parents get guidance from the start. You don't have to wait for a formal diagnosis: if you're worried, an assessment is a good first step. Every child is different, so we don't promise results or timelines; we set realistic goals with you and review them regularly.</p>
<h3>3 things you can try at home this week</h3><ul>
<li><b>Picture routine:</b> show 2–3 pictures of what happens next (bath, dinner, bed) so changes feel less sudden.</li>
<li><b>Quiet corner:</b> keep a calm space with fewer sounds and lights where your child can settle when things feel too much.</li>
<li><b>Choices with pictures:</b> hold up two options ("juice or milk?") and let your child point or reach, then say the word.</li></ul></article></section>

<section class="lp-sec" id="centre"><h2>📍 An autism therapy centre near you in Sector 137</h2>
<article class="kit-art"><p>Vocalzz is a therapy centre inside Logix Blossom County, Sector 137, Noida, beside the Noida–Greater Noida Expressway. Families come to us from across Noida, Greater Noida and Greater Noida West. Speech therapy, occupational therapy and special education for autistic children happen in one clinic, in one-to-one sessions, face to face.</p></article></section>

{lt.steps([("Say hello 👋", "Tell us your child's age and what you've noticed on WhatsApp. No diagnosis needed."),
           ("Play-based assessment 🎲", "Our team watches how your child plays, communicates, moves and responds, and listens to you."),
           ("One plan 🌱", "We suggest which therapies will help most, set realistic goals and show you what to practise at home.")])}
{kit_tail("autism", clinic_only=True, shown={"lalit", "anjali"})}
{faq_sec(AUTISM_FAQS)}
{visit()}
{lt.end("Let's understand your child together 🌈", "Send us your child's age and what you've noticed. We reply on WhatsApp 7 days a week.", wa_text, cb="speech")}
</div>"""


# ------------------------------------------------------------------ existing designed pages, completed
def _complete(body, current, adult=False, home=False, extra_nav=None, faq_markers=(), add_faqs=None, before_faq_extra=""):
    """Take an existing lp page body: drop its old team/roof blocks, add trust strip + jump menu after the hero, and the
    full kit (why us, team, photos, reviews, fees, services) before the FAQ; visit block before the closing box."""
    body = body.replace('<div class="lp">', KIT_CSS + '<div class="lp">' + FLAG, 1)
    i = body.index("</section>", body.index('class="lp-hero"')) + len("</section>")
    body = body[:i] + "\n" + cred_strip(adult) + jump_nav(extra_nav) + body[i:]
    faq_at = min(body.index(m) for m in faq_markers if m in body)
    body = body[:faq_at] + before_faq_extra + kit_tail(current, adult, home, shown=_shown(body)) + body[faq_at:].replace('<section class="lp-sec">', '<section class="lp-sec" id="faq">', 1)
    if add_faqs:
        body = body.replace('<div class="faq" style="margin:12px 0 0">', '<div class="faq" style="margin:12px 0 0">' + "".join(
            f"<details><summary>{bp.esc(q)}</summary><p>{bp.esc(a)}</p></details>" for q, a in add_faqs), 1)
    j = body.rindex('<section class="lp-end">')
    return body[:j] + visit() + body[j:]


# team_block / roof_block / doc photo strips from the 20 Dec draft are replaced by the fuller kit blocks
lt.team_block = lambda line: ""
lt.roof_block = lambda *a, **k: ""
FAQ_MARKERS = ('<section class="lp-sec"><h2>🤔', '<section class="lp-sec"><h2>Questions people ask')

LT_AUTISM_FAQ = [("Could it be autism?", "Late talking on its own doesn't mean autism. Our team looks at communication, play and social interaction during the assessment, and explains what we see in simple words. Read more on our autism support page: vocalzz.com/autism-therapy/")]
LT_AUTISM_BOX = """<section class="lp-sec"><div class="kit-honest"><b>🧩 Worried it could be autism?</b> Late talking on its own doesn't mean autism, but if you've also noticed little eye contact, not responding to their name or very repetitive play, tell us. Our speech therapist, occupational therapist and special educator assess together. <a href="/autism-therapy/">Autism support at Vocalzz →</a></div></section>"""


SPEECH_CENTRE = '''<section class="lp-sec"><h2>🏥 A speech therapy centre near you</h2><article class="kit-art"><p>Vocalzz is a speech therapy centre in Sector 137, Noida, for children and adults. Our child speech therapist sees late talkers, children with unclear speech, autistic children and children who stammer, and our team also works with adults after a stroke and with voice problems. Every visit starts from what you or your child can already do, and ends with simple practice for home. If you're looking for a speech therapist near you in Noida, Greater Noida or Greater Noida West, we're right beside the Expressway.</p></article></section>
'''

ADULT_SIGNPOST = """<section class="lp-sec"><div class="kit-honest">👩‍💼 Looking for a speech therapist in Noida for an adult (stammering, voice problems or after a stroke)? See <a href="/speech-therapy-adults/">speech therapy for adults →</a></div></section>
"""


TOTLA_TEXT = """<section class="lp-sec" id="totla"><h2>🗣️ Unclear speech or तुतलाना (totla bolna)</h2><article class="kit-art">
<p>Some children talk a lot but are hard to understand. They may say "tat" for "cat", or replace sounds like r, s or sh. In Hindi we often call this tutlana or totlapan; speech therapists call it a speech sound difficulty (misarticulation). A lisp, where "s" sounds like "th", is one type.</p>
<p><b>When to get it checked.</b> Many sounds settle with age. If by about 4 years people outside the family still find your child hard to understand, or a few sounds are still unclear after 5–6 years, an assessment can help.</p>
<p><b>What therapy looks like.</b> Play-based practice of one sound at a time, first on its own, then in words, sentences and conversation, with a few minutes of home practice we show you after every session. Every child is different, so we start with an assessment.</p>
<p><b>A tip for home.</b> Don't tease or make your child repeat again and again; just say the word back correctly, gently.</p>
<p><b>Not the same as stammering.</b> तुतलाना is about how sounds are made; stammering is about the flow of speech (getting stuck, repeating or stretching). <a href="/stammering-therapy/">Stammering therapy →</a> Adults with a lisp: see <a href="/speech-therapy-adults/">speech therapy for adults →</a></p>
</article></section>
"""

STAMMER_OR_TOTLA = """<section class="lp-sec"><div class="kit-honest"><b>🤔 Is it stammering or तुतलाना?</b><br>Stammering (हकलाना) is when speech gets stuck, or sounds repeat or stretch: "m-m-m-mummy". तुतलाना (totla bolna) is when sounds are said differently, like "tat" for "cat". Both can be helped by speech therapy. If the speech is unclear rather than stuck, see <a href="/speech-language-therapy/#totla">unclear speech in children →</a></div></section>
"""


def child_speech_complete():
    body = lt.child_speech().replace('("🧩 Autism or social communication"', '("🧩 Autism or social communication"')
    body = body.replace("Understanding, gestures, play, eye contact and back-and-forth conversation.",
                        'Understanding, gestures, play, eye contact and back-and-forth conversation. <a href="#autism">Read our autism guide ↓</a>')
    body = body.replace('Mixing up sounds ("tat" for "cat"), or family needs to translate for others.',
                        'Mixing up sounds ("tat" for "cat"), or family needs to translate for others. <a href="#totla">Read about तुतलाना ↓</a>', 1)
    # autism guide goes right after the "which sounds like your child" block
    k = body.index("</section>", body.index('class="lp-worry"')) + len("</section>")
    body = body[:k] + TOTLA_TEXT + autism_article() + body[k:]
    m = '<section class="lp-sec"><h2>🏠 3 things to try at home this week</h2>'
    body = body.replace(m, SPEECH_CENTRE + m, 1)
    w = body.rfind("<section", 0, body.index('class="lp-worry"'))  # just after the hero
    body = body[:w] + ADULT_SIGNPOST + body[w:]
    return _complete(body, "speech", extra_nav=[("#autism", "Autism guide")], faq_markers=FAQ_MARKERS,
                     add_faqs=[("Do you offer speech therapy for autistic children?", "Yes. Speech therapy for autistic children is a big part of our work, together with occupational therapy and special education when needed. See the autism guide on this page or our autism support page.")])


LATE_TEXT = '''<section class="lp-sec"><h2>🧸 Is my child a late talker?</h2><article class="kit-art"><p>A late talker is a toddler who understands a lot but says fewer words than most children their age. If your 2-year-old is not talking yet, or your 3-year-old uses only a few words, it's worth getting an assessment rather than waiting to see. Some children catch up on their own, many need a little help, and it's hard to tell which without an assessment. Speech delay treatment at Vocalzz is play-based: our speech therapist finds what your child can already do and builds words from there, and you get play ideas to use at home every day.</p></article></section>
'''


def late_complete():
    m = '<section class="lp-sec"><h2>🧩 How we learn through play</h2>'
    return _complete(lt.late_talkers().replace(m, LATE_TEXT + m, 1), "late", faq_markers=FAQ_MARKERS, add_faqs=LT_AUTISM_FAQ, before_faq_extra=LT_AUTISM_BOX)


STAMMER_TEXT = '''<section class="lp-sec"><h2>Stammering, stuttering or हकलाना?</h2><article class="kit-art"><p>Stammering and stuttering are two words for the same thing; in Hindi it's हकलाना (haklana). It can mean repeating sounds or words, stretching sounds, or getting stuck with no sound coming out. It isn't caused by nervousness or anything parents did. Stammering treatment and stuttering therapy at Vocalzz are practical: techniques to speak more easily, practised in the situations that matter to you. There is no honest promise of a cure; many people find speaking easier and feel more confident with practice.</p></article></section>
'''


def stammer_complete():
    m = '<section class="lp-sec"><h2>Practice for real life</h2>'
    return _complete(lt.stammering().replace(m, STAMMER_TEXT + STAMMER_OR_TOTLA + m, 1), "stammer", adult=True, faq_markers=FAQ_MARKERS)


HOME_TEXT = """<section class="lp-sec"><h2>🏠 Speech therapy at home and home occupational therapy</h2><article class="kit-art"><p>A speech therapist home visit, or occupational therapy at home, can suit children who settle better in their own space, families juggling a new baby or long work hours, and adults who find travelling hard after a stroke. The therapist brings activities, uses your child's own toys and daily routines, and shows you what to practise between visits. Home sessions are available in parts of Noida and Greater Noida, depending on your area and the therapist's timings, so send us your sector or society name and we'll tell you what's possible.</p></article></section>
"""


def home_complete():
    return _complete(lt.home_therapy(), "home", home=True, faq_markers=FAQ_MARKERS, before_faq_extra=HOME_TEXT)


# ------------------------------------------------------------------ plain service pages rebuilt in the designed style
GENERIC = {
    "speech-therapy-adults": dict(theme="calm", cur="adults", adult=True, cb="adult", photo="dr-tanu",
                                  tag="Clearer speech, more confidence", h1="Speech Therapy for Adults in Noida",
                                  alt="Dr. Tanu Garg at Vocalzz, Sector 137"),
    "voice-therapy": dict(theme="calm", cur="voice", adult=True, cb="adult", photo="waiting-room",
                          tag="For teachers, singers &amp; professionals", h1="Voice Therapy in Sector 137, Noida",
                          alt="The calm Vocalzz waiting room"),
    "occupational-therapy": dict(theme="playful", cur="ot", adult=False, cb="ot", photo="sensory-room",
                                 tag="🤸 Skills for everyday life", h1='<span class="c1">Occupational Therapist</span> <span class="c2">in Noida,</span> <span class="c3">Sector 137</span>',
                                 alt="The Vocalzz sensory and OT room"),
    "special-education": dict(theme="playful", cur="sped", adult=False, cb="other", photo="flashcards",
                              tag="📚 Learning at their own pace", h1='<span class="c1">Special Education</span> <span class="c2">in Sector 137,</span> <span class="c3">Noida</span>',
                              alt="Picture-card learning at Vocalzz"),
}
GEN_TIPS = {
    "speech-therapy-adults": ("👩‍⚕️ Working with an adult speech therapist", "Sessions are one-to-one with a speech therapist, at the clinic or online, planned around your goals at work and at home. Family members are welcome to join.",
        "Tips for family after a stroke", ["Give extra time to answer, and don't finish their sentences", "Use short, simple sentences and one question at a time",
        "Turn off the TV or music when talking", "Offer yes/no questions, pictures or writing when words are hard"]),
    "voice-therapy": ("🎤 Working with a voice therapist", "Our voice therapist looks at how you use your voice in daily life and teaches healthy voice use and guided exercises, at the clinic or online.",
        "Voice care tips", ["Sip water through the day", "Avoid shouting, and avoid whispering too, which also strains the voice",
        "Rest your voice between long talks or classes", "See an ENT doctor if hoarseness lasts more than 2–3 weeks"]),
    "occupational-therapy": ("🤸 Working with our occupational therapist", "Our occupational therapist uses play, the sensory room and everyday tasks, so skills carry over to home and school. You get activities to practise after every session.",
        "3 things to try at home", ["Play-dough, pegs and tearing paper build finger strength for writing", "Carrying, pushing and pulling (\"heavy work\") can help some children feel calm",
        "A picture routine for dressing or bath time helps a child do more by themselves"]),
    "special-education": ("📚 Working with our special educator", "Our special educator works one-on-one at your child's pace, using multisensory activities (seeing, hearing, touching, moving), and shares progress with you regularly.",
        "Signs your child may need learning support", ["Reading or spelling is much harder than for classmates", "Often mixes up letters or numbers after the early school years",
        "Finds it hard to remember maths facts or follow classwork", "Avoids homework or gets upset about school work"]),
}


def tips(slug):
    h, intro, th, items = GEN_TIPS[slug]
    return (f'<section class="lp-sec"><h2>{h}</h2><article class="kit-art"><p>{bp.esc(intro)}</p><h3>{bp.esc(th)}</h3><ul>'
            + "".join(f"<li>{bp.esc(i)}</li>" for i in items) + "</ul></article></section>")


OT_EXTRA = ("Working together with speech therapy and special education",
            "Many children need more than one kind of support. Our occupational therapist, speech therapist and special educator plan together, so your child works towards one shared set of goals.")


OT_DEEP = """<section class="lp-sec"><h2>🧠 Occupational therapy for children and adults in Noida</h2><article class="kit-art">
<p>Occupational therapy (OT) helps with the everyday "jobs" of life. For a child that means playing, eating, dressing, sitting in class and holding a pencil; for an adult it can mean getting back to dressing, cooking or writing after a stroke. Our occupational therapist, Tanishk Kaushik, sees children and adults at our Sector 137 clinic, which has a dedicated sensory and OT room.</p>
<h3>Sensory integration therapy</h3><p>Some children are very bothered by noise, touch, clothes or certain foods; others seek a lot of movement and find it hard to sit still. Sensory integration therapy uses play-based movement, balance, "heavy work" and textured activities to help a child respond more calmly. Our therapist explains what we notice and what you can try at home.</p>
<h3>Handwriting and fine motor skills</h3><p>If your child avoids colouring, holds the pencil very tightly, tires quickly when writing, or finds buttons and scissors hard, we first build hand strength, grip, control and sitting posture, then work on letters, size and spacing.</p>
<h3>Attention, routines and daily living skills</h3><p>Picture routines, step-by-step practice and small, reachable goals help children do more by themselves, from brushing teeth to packing a school bag.</p>
<h3>Occupational therapy for adults after a stroke</h3><p>After a stroke, everyday tasks can become hard. With the doctor's go-ahead, our occupational therapist works on hand and arm use, dressing, eating, writing and daily routines, and shows family members how to help safely at home.</p>
<h3>What happens at the first OT visit?</h3><p>We talk with you about daily life, watch your child play and move (or, for adults, how daily tasks are going), look at fine motor skills and sensory responses, and explain what we see in simple words. Then we agree goals together. You don't need a diagnosis to book. Home OT sessions are also possible in parts of Noida and Greater Noida, depending on therapist availability.</p>
<p>Not sure if your child needs OT? Read <a href="/blog/signs-child-needs-occupational-therapy/">8 signs your child may need occupational therapy</a>.</p>
</article></section>
"""

ADULT_DEEP = """<section class="lp-sec"><h2>🎤 Voice therapy, stammering and stroke support for adults</h2><article class="kit-art">
<h3>Voice therapist in Noida</h3><p>If your voice is often hoarse, tired by evening or strained when you talk, our voice therapist can help you use your voice in a healthier way, with guided exercises and simple daily habits. It is often useful for teachers, singers, call-centre staff and anyone who talks all day. If hoarseness has lasted more than 2–3 weeks, we'll also suggest seeing an ENT doctor. <a href="/voice-therapy/">More about voice therapy →</a></p>
<h3>Stammering in adults</h3><p>Practical techniques to speak more easily, practised for phone calls, meetings, interviews and introducing yourself, at the clinic or online. <a href="/stammering-therapy/">Stammering therapy →</a></p>
<h3>Lisp or unclear sounds in adults</h3><p>A lisp or a few unclear sounds can stay from childhood. Adults can still work on them, with practice built around work, calls and daily conversation.</p>
<h3>Speech therapy after a stroke (brain stroke or paralysis)</h3><p>After a brain stroke or a paralysis attack (लकवा), some people find it hard to find the right words, speak clearly, understand others, read, write or swallow. Speech therapy after a stroke works on these step by step, and family members learn how to help at home. It usually starts once the doctor says it's safe.</p>
<p><b>Aphasia: when words won't come.</b> The person may know what they want to say but can't find the words, or finds it hard to understand, read or write. Aphasia therapy uses everyday words, pictures, gestures and conversation practice, so they can talk with family again in whatever way works best.</p>
<p><b>Slurred speech (dysarthria).</b> If speech sounds slurred, slow or very soft after a stroke, the muscles used for speaking may be weak. Exercises for breathing, voice and clear speech can help, along with simple ways for family to understand better.</p>
<p><b>Swallowing difficulty (dysphagia).</b> Coughing while eating or drinking, food sticking, or a wet-sounding voice after meals can be signs of swallowing difficulty. Swallowing therapy includes exercises and advice on food and drink textures, alongside guidance from the patient's doctor.</p>
<p><b>Can't travel?</b> Speech therapy at home after a stroke is available in parts of Noida and Greater Noida, subject to therapist availability. <a href="/therapy-at-home/">Therapy at home →</a> Occupational therapy after a stroke, for hand use and daily activities, is also available. <a href="/occupational-therapy/">Occupational therapy →</a></p>
</article></section>
"""
VOICE_DEEP = """<section class="lp-sec"><h2>🗣️ Weak voice, vocal cord problems and nodules</h2><article class="kit-art">
<h3>Weak, breathy or soft voice</h3><p>If your voice has become weak or breathy, runs out quickly, or you have to strain to be heard, voice therapy works on breathing, voice placement and healthy voice habits, so speaking takes less effort.</p>
<h3>Vocal cord weakness or palsy</h3><p>If an ENT doctor has found that a vocal cord is weak or not moving well (vocal cord palsy or paralysis), voice therapy is often part of the plan. We choose exercises based on what the ENT has found and keep your doctor's advice at the centre.</p>
<h3>Vocal nodules and voice strain</h3><p>Nodules and similar changes on the vocal cords are often linked to heavy voice use. Voice therapy teaches you to use your voice with less strain at work and at home, alongside your ENT doctor's treatment.</p>
<h3>Vocal doctor or voice therapist?</h3><p>An ENT doctor examines the vocal cords and finds the cause. A voice therapist then helps you use your voice in a healthier way, and the two often work together.</p>
<p>If speech, and not only the voice, has changed after a stroke, see <a href="/speech-therapy-adults/">speech therapy after a stroke →</a></p>
</article></section>
"""
DEEP = {"occupational-therapy": OT_DEEP, "speech-therapy-adults": ADULT_DEEP, "voice-therapy": VOICE_DEEP}

# 22 Dec 2026 audit point 4: the special education page had only 29% text of its own. Behind OPT["sped_text"] until approved.
SPED_TEXT = """<section class="lp-sec"><h2>📖 Learning difficulties, dyslexia and school support</h2><article class="kit-art">
<p>Some children work hard but still find reading, spelling, writing or maths much harder than their classmates. This can be a learning difficulty such as dyslexia (reading and spelling), dysgraphia (handwriting and written work) or dyscalculia (numbers and maths). It is not about how clever or hardworking a child is; they simply need a different way in.</p>
<p>A formal diagnosis of a specific learning difficulty is made by a qualified professional, such as a clinical psychologist, after detailed testing. You don't need a diagnosis to start learning support with us. We first see how your child reads, writes, counts and pays attention, then plan from there.</p>
<h3>How our special educator helps</h3>
<ul><li>One-on-one sessions at your child's pace, never a crowded class</li>
<li>Multisensory learning: letters, sounds and numbers through seeing, hearing, touching and moving</li>
<li>Reading, spelling, handwriting, early maths and study skills, broken into small steps</li>
<li>Attention and organisation: starting work, staying on task and finishing it</li>
<li>School readiness for younger children: sitting, listening, colours, shapes and early letters</li>
<li>Planned with our speech therapist and occupational therapist when language, fine motor skills or attention also affect learning</li></ul>
<h3>Special education or tuition?</h3>
<p>Tuition helps a child finish school work. Special education works on the skills underneath, such as linking letters and sounds, memory and attention, using methods that suit how your child learns. Some children need both for a while.</p>
<p>After every session we tell you what we worked on and give you simple activities for homework time, so practice carries on at home. Every child is different, so we set realistic goals and review them with you.</p>
</article></section>
"""
SPED_FAQS = [("Do we need a dyslexia diagnosis before starting?",
              "No. You can start learning support without a diagnosis. If testing would help, we can guide you on where to get it, and support can start alongside."),
             ("Is special education only for children with special needs?",
              "No. Children in regular schools who find reading, writing or maths harder than their classmates can benefit too. Support is one-on-one and at their pace.")]

# 22 Dec 2026 audit point 3: Greater Noida page moves to the complete design, with "Greater Noida" in the heading. Behind OPT["gn_complete"].
GN_TEXT = """<section class="lp-sec"><h2>🏙️ Speech therapy near Greater Noida</h2><article class="kit-art">
<p>Many of our families come from Greater Noida and Greater Noida West (Noida Extension). Our clinic in Sector 137 sits right beside the Noida–Greater Noida Expressway, so you can reach us without driving through central Noida, and we can suggest session times that avoid the busiest traffic.</p>
<p>Parents from Greater Noida most often come to us when:</p>
<ul><li>their 2 or 3 year old is not talking yet, or their speech is hard to understand</li>
<li>they have noticed signs of autism and want speech therapy, OT and special education planned together (autism support is one-to-one at our clinic)</li>
<li>a child or teen stammers, or an adult has speech or voice difficulties</li>
<li>a child needs help with handwriting, sensory needs or attention (occupational therapy)</li></ul>
<p>Every child is different. After the first assessment we explain what we see in simple words and suggest a plan that fits your family's routine: at the clinic, at home in some areas, or online.</p>
</article></section>
"""
GN_META = dict(lt._svc("speech-therapy-greater-noida"), h1="Speech Therapy for Greater Noida & Greater Noida West")


def gn_complete():
    body = lt.greater_noida()
    old_h1 = '<span class="c1">Speech therapy</span> <span class="c2">that fits</span> <span class="c3">your family</span>'
    assert old_h1 in body
    body = body.replace(old_h1, '<span class="c1">Speech Therapy</span> <span class="c2">for Greater Noida</span> <span class="c3">&amp; Greater Noida West</span>', 1)
    m = '<section class="lp-sec"><h2>📸 Inside our clinic</h2>'
    body = body.replace(m, GN_TEXT + m, 1)
    return _complete(body, "gn", faq_markers=FAQ_MARKERS)


def generic_page(slug):
    s, g = lt._svc(slug), GENERIC[slug]
    extra_h, extra_p = OT_EXTRA if slug == "occupational-therapy" else s["extra"]
    wa_text = s["wa"]
    body = f"""<style>{lt.BASE}{lt.THEMES[g["theme"]]}</style><div class="lp">
{lt.hero(g["tag"], g["h1"], s["lead"], wa_text, g["photo"], g["alt"], fee=PACKAGE, cb=g["cb"])}
{f'<section class="lp-sec"><div class="kit-honest">💬 {bp.esc(s["note"])}</div></section>' if s.get("note") else ""}
<section class="lp-sec"><h2>Who it can help</h2><div class="kit-signs">{"".join(f"<div>✔️ {bp.esc(w)}</div>" for w in s["who"])}</div></section>
<section class="lp-sec"><h2>What we work on</h2><div class="kit-signs">{"".join(f"<div>{bp.esc(w)}</div>" for w in s["work"])}</div></section>
<section class="lp-sec"><div class="kit-honest"><b>{bp.esc(extra_h)}</b><br>{bp.esc(extra_p)}</div></section>
{DEEP.get(slug, "") or (SPED_TEXT if slug == "special-education" and OPT["sped_text"] else "")}{tips(slug)}
{lt.doc_card("Dr. Tanu Garg founded Vocalzz and leads a team that plans together, so " + ("adults get one clear plan for work and home." if g["adult"] else "every child gets one joined-up plan."))}
{lt.steps([("Message us 👋", "Tell us the age and your main concern on WhatsApp, or ask for a call back."),
           ("Assessment 🎲", "We listen, observe and understand strengths and needs."),
           ("Your plan 🌱", "Clear goals, sessions that suit you, and practice ideas after every session.")])}
<section class="lp-sec"><h2>🤔 Questions families ask</h2>{bp.faq_html(s["faqs"])}</section>
{lt.end("Take the first step", "Send us the age and your main concern. We reply on WhatsApp 7 days a week.", wa_text, cb=g["cb"])}
</div>"""
    if g["adult"]:  # a parent's quote about their child doesn't fit an adult page
        body = body.replace(bp.reviews_html(["lalit", "anjali"]), bp.reviews_html(["anjali", "murtaza"]))
    return _complete(body, g["cur"], adult=g["adult"], faq_markers=FAQ_MARKERS,
                     add_faqs=SPED_FAQS if slug == "special-education" and OPT["sped_text"] else None)


# ------------------------------------------------------------------ build
AUTISM_META = dict(title="Autism Therapy in Noida, Sector 137 | Vocalzz Speech & Audio",
                   desc="Autism therapy in Sector 137, Noida: speech therapy, OT and special education for autistic children, planned by one team, with parent guidance. Consultation ₹399.",
                   h1="Autism Therapy & Early Support in Noida", name="Autism Support")


def pages():
    out = [("autism-therapy", AUTISM_META, autism_page(), AUTISM_FAQS),
           ("speech-language-therapy", None, child_speech_complete(), None),
           ("child-not-talking", None, late_complete(), None),
           ("stammering-therapy", None, stammer_complete(), None),
           ("therapy-at-home", None, home_complete(), None)]
    out += [(slug, None, generic_page(slug), None) for slug in GENERIC]
    if OPT["gn_complete"]:
        out.append(("speech-therapy-greater-noida", GN_META, gn_complete(), None))
    return out


def _faqs_from(body):
    qs = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", body)
    import html as _h
    return [(_h.unescape(q), _h.unescape(a)) for q, a in qs]


OG_IMAGE = ('<meta property="og:image" content="https://vocalzz.com/photos/clinic.jpg">\n'
            '<meta property="og:image:alt" content="Vocalzz Speech &amp; Audio clinic, Sector 137, Noida">\n<meta name="twitter:card" content="summary_large_image">')
CLINIC_FULL = dict(bp.CLINIC, email="contactus@vocalzz.com", image="https://vocalzz.com/photos/clinic.jpg",
                   sameAs=["https://www.instagram.com/vocalzz_4u/", "https://maps.google.com/?cid=5557810347074861479"],
                   openingHoursSpecification=[{"@type": "OpeningHoursSpecification",
                                               "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                               "opens": "10:00", "closes": "20:00"}])


# Owner decisions pending (21 Dec 2026 audit, points 1, 2, 3, 4, 5, 6). All False = the version the owner has seen.
OPT = dict(merge_tanu=True, no_hero_chips=True, swipe_gallery=True, short_titles=True, dark_wa=True, reviewed_by=True,
           gn_complete=True, sped_text=True)  # 22 Dec audit points 3 + 4: approved by owner ("update both"), live 22 Dec  # all approved by owner, 21 Dec 2026 (reviewed_by: Dr. Tanu checked the texts)
SHORT = {  # titles <= 60 characters, descriptions <= 155 (point 4)
    "speech-language-therapy": ("Speech Therapy in Sector 137, Noida | Vocalzz Speech & Audio",
                                "Speech therapy in Sector 137, Noida for late talkers, autism, stammering, unclear speech and adults after stroke, with home practice after every session."),
    "child-not-talking": ("Child Not Talking? Speech Delay Therapy Noida | Vocalzz",
                          "Is your 2 or 3 year old not talking yet? Play-based speech therapy for late talkers in Sector 137, Noida, with simple activities to practise at home."),
    "stammering-therapy": ("Stammering (हकलाना) Therapy in Noida | Vocalzz",
                           "Stammering (stuttering, हकलाना) therapy in Sector 137, Noida and online for children, teens and adults: practical techniques and confidence."),
    "therapy-at-home": ("Speech & OT Therapy at Home in Noida | Vocalzz",
                        "Home sessions of speech therapy and occupational therapy in Noida and Greater Noida by the Vocalzz team. WhatsApp us to check your area."),
    "speech-therapy-adults": ("Speech Therapy for Adults in Noida | Vocalzz Speech & Audio",
                              "Speech therapy for adults in Sector 137, Noida and online: stammering, voice problems, and speech or swallowing difficulties after a stroke."),
    "voice-therapy": ("Voice Therapy in Sector 137, Noida | Vocalzz Speech & Audio",
                      "Voice therapy in Sector 137, Noida and online for a hoarse, tired or strained voice, with Dr. Tanu Garg, Speech-Language Therapist."),
    "occupational-therapy": ("Occupational Therapist in Noida, Sector 137 | Vocalzz",
                             "Occupational therapy in Sector 137, Noida for children and adults: sensory integration, fine motor skills, handwriting and daily living skills."),
    "speech-therapy-greater-noida": ("Speech Therapy for Greater Noida Families | Vocalzz",
                                     "Speech therapy for Greater Noida and Greater Noida West families: our Sector 137 clinic beside the Expressway, home sessions in some areas, or online."),
    "special-education": ("Special Education in Sector 137, Noida | Vocalzz",
                          "One-on-one special education in Sector 137, Noida for learning difficulties, dyslexia and school support, planned with speech therapy and OT."),
}
OPT_CSS = {
    "dark_wa": ".lp .btn-wa{background:#cf4433;box-shadow:0 7px 0 #a8331f}.lp .btn-wa:hover{background:#d94a38}",  # 4.64:1 with white text
    "swipe_gallery": (".kit-gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}"
                      ".kit-gal figure{flex:0 0 70%;scroll-snap-align:start;min-width:0}@media (min-width:800px){.kit-gal figure{flex-basis:24%}}"
                      ".kit-swipe{text-align:center;color:#5a5f78;font-size:.9rem;margin:6px 0 0}"),
    "merge_tanu": ".kit-team{max-width:620px}.kit-intro{margin:.7em 0 0 !important;color:#3b4060 !important;font-size:.97rem !important;text-align:left;line-height:1.6}",
    "reviewed_by": ".kit-revby{margin:10px 0 0;font-size:.92rem;color:#3b4060;background:#eef7f1;border:1px solid #cdebd8;border-radius:12px;padding:8px 12px}",
}


def apply_options(doc):
    if OPT["merge_tanu"]:
        m = re.search(r'<section class="lp-sec"><h2>Meet Dr\. Tanu Garg</h2>.*?</section>', doc, re.S)
        if m:
            intro = re.search(r'<p style="margin:0 0 \.4em">(.*?)</p>', m.group(0), re.S).group(1)
            doc = doc.replace(m.group(0), "", 1)
            doc = re.sub(r'(<h3>Dr\. Tanu Garg</h3><p>.*?</p>)', lambda k: k.group(1) + f'<p class="kit-intro">{intro}</p>', doc, count=1, flags=re.S)
    if OPT["no_hero_chips"]:
        doc = re.sub(r'<ul class="lp-trust">.*?</ul>', "", doc, count=1, flags=re.S)
    if OPT["swipe_gallery"]:
        doc = doc.replace('<div class="kit-gal">', '<p class="kit-swipe">Swipe to see more photos →</p><div class="kit-gal">', 1)
    if OPT["reviewed_by"]:
        doc = re.sub(r'(<ul class="kit-cred".*?</ul>)', r'\1<p class="kit-revby">✔️ Reviewed by Dr. Tanu Garg, BASLP, RCI registered · Updated December 2026</p>', doc, count=1, flags=re.S)
    css = "".join(v for k, v in OPT_CSS.items() if OPT[k])
    if css:
        doc = doc.replace("</main>", f"<style>{css}</style>\n</main>", 1)
    return doc


# 22 Dec 2026: owner's new clinic photos. The top photo of 4 pages changes to a newer one, and the older photo blocks inside
# the page body are dropped, because the "Inside our clinic" gallery now shows the full new set on every page.
HERO_SWAP = {
    "speech-language-therapy": ("play-room", "dr-tanu-speech-session", "Dr. Tanu Garg smiling during a one-to-one speech therapy session at Vocalzz, Sector 137, Noida"),
    "stammering-therapy": ("waiting-room", "consultation-room", "Dr. Tanu Garg's consultation room at Vocalzz, Sector 137, Noida"),
    "voice-therapy": ("waiting-room", "consultation-room", "Dr. Tanu Garg's consultation room at Vocalzz, Sector 137, Noida"),
    "speech-therapy-greater-noida": ("sensory-room", "dr-tanu-speech-session", "Dr. Tanu Garg during a one-to-one speech therapy session at Vocalzz, Sector 137, beside the Noida–Greater Noida Expressway"),
    "autism-therapy": ("sensory-room", "dr-tanu-speech-session", "Dr. Tanu Garg during a one-to-one session at the Vocalzz clinic, Sector 137, Noida"),
}
OLD_PHOTO_BLOCK = re.compile(r'<section class="lp-sec">(?:(?!</section>).)*?class="(?:lp-room|clinic-photos)"(?:(?!</section>).)*?</section>\n?', re.S)


def new_photos(slug, doc):
    doc = OLD_PHOTO_BLOCK.sub("", doc)
    if slug in HERO_SWAP:
        old, new, alt = HERO_SWAP[slug]
        doc, n = re.subn(rf'<img src="/photos/lp/{old}-1200\.webp" srcset="[^"]*" (sizes="[^"]*" width="1200" height="1200" fetchpriority="high" decoding="async") alt="[^"]*">',
                         lambda m: f'<img src="/photos/clinic/{new}-1200.webp" srcset="/photos/clinic/{new}-640.webp 640w, /photos/clinic/{new}-1200.webp 1200w" {m.group(1)} alt="{bp.esc(alt)}">',
                         doc, count=1)
        assert n == 1, slug
    return doc


def write(out: Path, preview=True, only=None):
    old = bp.ROOT
    bp.ROOT = out
    try:
        for slug, meta, body, faqs in pages():
            if only and slug not in only:
                continue
            s = dict(meta or lt._svc(slug))
            if OPT["short_titles"] and slug in SHORT:
                s["title"], s["desc"] = SHORT[slug]
            faqs = faqs or _faqs_from(body)
            schema = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": s["h1"], "url": f"{bp.SITE}/{slug}/",
                       "about": {"@type": "MedicalTherapy", "name": s["name"]}, "provider": CLINIC_FULL, "inLanguage": "en-IN"},
                      bp.faq_schema(faqs)]
            bp.page(f"/{slug}/", s["title"], s["desc"], [("Home", "/"), (s["name"], f"/{slug}/")], body, schema)
            f = out / slug / "index.html"
            doc = f.read_text(encoding="utf-8").replace(  # owner, 21 Dec 2026: session price on all 9 pages, home page too
                "Consultation ₹399 (fully adjusted in your package) · Home visit fees shared on WhatsApp",
                "Consultation ₹399 (fully adjusted in your package) · Therapy starting from ₹633 per session · Home visit fees shared on WhatsApp")
            doc = re.sub(r'<nav class="crumbs".*?</nav>\n', "", doc, count=1, flags=re.S)  # no "Home › Services ›" trail: page stands on its own
            doc = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "BreadcrumbList".*?</script>\n', "", doc, count=1)
            if 'property="og:image"' not in doc:  # 22 Dec: the shared page wrapper now adds the share image itself
                doc = doc.replace('<meta property="og:url"', OG_IMAGE + '\n<meta property="og:url"', 1)
            doc = new_photos(slug, doc)
            if preview:
                doc = re.sub(r"<!-- Google tag.*?</script>\n</script>\n|<!-- Google tag.*?gtag\('js', new Date\(\)\);\n</script>\n", "", doc, count=1, flags=re.S)
                doc = doc.replace("<meta charset=\"utf-8\">", '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
                doc = re.sub(r'<script src="/conversions.js"[^>]*></script>\n?', '', doc)
            else:
                doc = doc.replace(FLAG, "")
            f.write_text(apply_options(doc), encoding="utf-8")
    finally:
        bp.ROOT = old


def build_preview(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    for name in ["styles.css", "callback.js", "favicon-96.png", "favicon.svg", "apple-touch-icon.png", "brand-mark.png"]:
        if (bp.ROOT / name).exists():
            shutil.copy(bp.ROOT / name, out / name)
    for d in ["fonts", "team"]:
        shutil.copytree(bp.ROOT / d, out / d, dirs_exist_ok=True)
    (out / "photos" / "lp").mkdir(parents=True, exist_ok=True)
    (out / "photos" / "slider").mkdir(parents=True, exist_ok=True)
    for f in (bp.ROOT / "photos" / "lp").glob("*.webp"):
        shutil.copy(f, out / "photos" / "lp" / f.name)
    for n in ["ot-coordination", "group-session", "assessment-desk"]:
        for w in ("640", "1200"):
            shutil.copy(bp.ROOT / "photos" / "slider" / f"{n}-{w}.webp", out / "photos" / "slider" / f"{n}-{w}.webp")
    for f in (bp.ROOT / "photos").glob("team-chart-*.webp"):
        shutil.copy(f, out / "photos" / f.name)
    write(out)
    links = "".join(f'<li><a href="/{slug}/">{(meta or lt._svc(slug))["h1"]}</a></li>' for slug, meta, _, _ in pages())
    (out / "index.html").write_text(f"""<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Vocalzz complete pages (preview)</title><link rel="stylesheet" href="/styles.css"></head>
<body><main class="wrap" style="padding:24px 0 60px"><h1>Complete pages: preview (21 Dec 2026)</h1>
<p>Not live. Tap a page. Each one now carries the trust strip, team, clinic photos, reviews, fees, all therapies, FAQ and visit details.</p>
<ol>{links}</ol></main></body></html>""", encoding="utf-8")


def build_live_autism():
    """Owner, 21 Dec 2026: the autism page goes live now (the other 8 pages wait for the page test after 10 Jan)."""
    write(bp.ROOT, preview=False, only={"autism-therapy"})


if __name__ == "__main__":
    if sys.argv[1] == "--live-autism":
        build_live_autism()
        print("Live autism page written to", bp.ROOT / "autism-therapy")
        sys.exit()
    build_preview(Path(sys.argv[1]))
    print("Preview built:", len(pages()), "pages →", sys.argv[1])
