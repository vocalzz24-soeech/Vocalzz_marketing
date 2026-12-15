"""Handbook SAMPLE 2 (14 Dec 2026): blue & white theme, logo + watermark on every page, bigger pictures,
one picture per step, same topic in English, Hindi and Hinglish.
Run: NODE_PATH=$(npm root -g) python3 build_sample2.py  -> handbook-sample-2.pdf
Diagrams only: no photos, no faces (owner rule).
"""
import base64, pathlib, subprocess

HERE = pathlib.Path(__file__).parent
BRAND = (HERE / "../../../brand").resolve()
LOGO = base64.b64encode((BRAND / "vocalzz-logo-full.png").read_bytes()).decode()
MARK = base64.b64encode((BRAND / "vocalzz-mark.png").read_bytes()).decode()

BLUE, DARK, SOFT, INK, GREY = "#2f8fdc", "#16609f", "#eaf4fd", "#1c2533", "#6b7280"
RED, GREEN = "#e0464a", "#21a366"
SKIN, TONGUE, TONGUE_LINE, LIP = "#f6d8ca", "#f08e9b", "#cf6474", "#e59a9a"

DEFS = f"""<defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
<path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker></defs>"""


def side(tip=(74, 110), dorsum=120, open_=0, between=False, air=False, labels=(), vb="0 0 300 240", fs=14, ring=None):
    """Side view of the mouth (facing left)."""
    o = open_
    s = [f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    s.append(f'<path d="M52,20 L250,20 L250,124 L226,124 C228,106 222,92 205,86 C165,76 105,84 82,97 C76,93 70,94 62,99 L52,99 Z" fill="{SKIN}"/>')
    s.append('<path d="M62,99 C70,94 76,93 82,97 C105,84 165,76 205,86 C222,92 228,108 224,124" fill="none" stroke="#d29a85" stroke-width="5" stroke-linecap="round"/>')
    s.append(f'<rect x="252" y="20" width="48" height="220" fill="{SKIN}"/>')
    s.append(f'<path d="M20,{150+o} Q30,{205+o} 64,240 L64,{156+o} L52,{156+o} Z" fill="{SKIN}"/>')
    lips = (f'<path d="M14,97 Q28,86 52,91 L53,114 Q34,118 18,110 Z" fill="{LIP}"/>'
            f'<path d="M18,{139+o} Q34,{132+o} 53,{135+o} L53,{154+o} Q30,{163+o} 16,{152+o} Z" fill="{LIP}"/>')
    if between:
        tp = (f"M64,214 C60,172 22,144 16,131 C14,118 60,118 90,{dorsum+2} C110,{dorsum} 140,{dorsum} 160,{dorsum} "
              f"C205,{dorsum} 232,{dorsum+20} 236,{dorsum+64} L236,240 L64,240 Z")
        s.append(lips)
    else:
        tx, ty = tip
        tp = (f"M64,214 C64,184 {tx-8},{ty+18} {tx},{ty} C{tx+14},{ty-6} 110,{dorsum} 160,{dorsum} "
              f"C205,{dorsum} 232,{dorsum+20} 236,{dorsum+64} L236,240 L64,240 Z")
    s.append(f'<path d="{tp}" fill="{TONGUE}" stroke="{TONGUE_LINE}" stroke-width="2"/>')
    s.append('<path d="M52,95 L62,95 L62,121 Q57,128 52,121 Z" fill="#fff" stroke="#a9a9a9" stroke-width="1.5"/>')
    s.append(f'<path d="M52,{134+o} Q57,{127+o} 62,{134+o} L62,{157+o} L52,{157+o} Z" fill="#fff" stroke="#a9a9a9" stroke-width="1.5"/>')
    if not between:
        s.append(lips)
    if ring:
        cx, cy, r, col = ring
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="3"/>')
    if air:
        s.append(f'<path d="M244,228 L244,160 C244,118 205,106 150,106 C108,106 88,104 79,104 C67,108 60,124 10,126" '
                 f'fill="none" stroke="{BLUE}" stroke-width="3.5" stroke-dasharray="7 5" marker-end="url(#ar)"/>')
    for (x1, y1, x2, y2, t, anchor) in labels:
        dx = -4 if anchor == "end" else 4
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1.3"/>'
                 f'<circle cx="{x1}" cy="{y1}" r="2.6" fill="{INK}"/>'
                 f'<text x="{x2+dx}" y="{y2+5}" font-size="{fs}" font-weight="700" fill="{INK}" text-anchor="{anchor}">{t}</text>')
    s.append("</svg>")
    return "".join(s)


def front(wrong, mirror=False, air=False):
    """Front view of the mouth only (no face)."""
    gap = 26 if wrong else 4
    top, bot = 60 - gap / 2, 60 + gap / 2
    s = [f'<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    if mirror:
        s.append(f'<rect x="4" y="2" width="192" height="116" rx="14" fill="#f3f9ff" stroke="{BLUE}" stroke-width="4"/>')
    s.append(f'<ellipse cx="100" cy="60" rx="86" ry="{34+gap/3}" fill="{LIP}"/>')
    s.append(f'<ellipse cx="100" cy="60" rx="66" ry="{20+gap/2.4}" fill="#6b2d35"/>')
    for i in range(7):
        x = 46 + i * 16
        h = 18 - abs(i - 3) * 2
        s.append(f'<rect x="{x}" y="{top-h}" width="14" height="{h}" rx="3" fill="#fff" stroke="#bbb"/>')
        s.append(f'<rect x="{x}" y="{bot}" width="14" height="{h-2}" rx="3" fill="#fff" stroke="#bbb"/>')
    if wrong:
        s.append(f'<ellipse cx="100" cy="61" rx="40" ry="10" fill="{TONGUE}" stroke="{TONGUE_LINE}" stroke-width="1.5"/>')
    if air:
        for dy in (-10, 0, 10):
            s.append(f'<path d="M100,{60+dy} q-6,-4 -12,0 t-12,0" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
            s.append(f'<path d="M100,{60+dy} q6,-4 12,0 t12,0" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    s.append("</svg>")
    return "".join(s)


def top_view(lbl_front, lbl_side):
    """Tongue seen from above inside the upper teeth arch."""
    import math
    s = [f'<svg viewBox="0 0 200 170" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    s.append(f'<path d="M30,165 C30,40 170,40 170,165 Z" fill="{SKIN}"/>')
    for k in range(-5, 6):
        a = math.radians(k * 16)
        x, y = 100 + 70 * math.sin(a), 150 - 105 * math.cos(a) + (8 if abs(k) > 3 else 0)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#fff" stroke="#aaa"/>')
    s.append(f'<path d="M44,168 C44,80 70,62 100,62 C130,62 156,80 156,168 Z" fill="{TONGUE}" stroke="{TONGUE_LINE}" stroke-width="2"/>')
    for x in (47, 153):
        s.append(f'<circle cx="{x}" cy="118" r="7" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    s.append(f'<path d="M100,160 L100,70" stroke="{BLUE}" stroke-width="3.5" stroke-dasharray="7 5" marker-end="url(#ar)"/>')
    s.append(f'<text x="100" y="18" font-size="13" font-weight="700" text-anchor="middle" fill="{INK}">{lbl_front}</text>')
    s.append(f'<text x="100" y="140" font-size="12" font-weight="700" text-anchor="middle" fill="{GREEN}">{lbl_side}</text>')
    s.append("</svg>")
    return "".join(s)


# ------------------------------------------------------------------ text in 3 languages
T = {
 "en": dict(lang="English", title="The S sound", kicker="Block C · Clear Sounds · Sample",
   want='You want to say <b>“Sir”</b>.<br>But it comes out like <b>“Thir”</b>.',
   why="Why? The tongue comes out <b>between the teeth</b>.",
   h_look="Look at the pictures", wrong="WRONG", right="RIGHT",
   cap_wrong="Tongue comes out between the teeth. Sound is like “th”.",
   cap_right="Tongue stays inside, behind the top teeth. Clear “s”.",
   l_tip="Tongue tip", l_teeth="Top teeth", l_air="Air",
   h_front="From the front", fw="Tongue can be seen", fr="Teeth almost closed. No tongue seen.",
   h_steps="Do it: step by step",
   steps=["Smile a little. Bring your teeth <b>almost together</b>.",
          "Put your tongue tip just <b>behind your top teeth</b>. Do not touch.",
          "Let the <b>sides</b> of your tongue touch your upper side teeth.",
          "Blow a thin line of air: <b>sssss</b> (like air leaking from a tyre).",
          "Look in a mirror. You should <b>NOT</b> see your tongue."],
   tv_front="front teeth", tv_side="sides touch",
   h_feel="How it feels", feel="Cool air on the tip of your tongue.",
   h_time="How long", time="5 minutes<br>3 times a day",
   h_rep="How many", rep="Hold “sss” 5 seconds<br>Do it 5 times",
   h_stop="Stop if", stop="Your jaw or tongue hurts. Rest and tell your therapist.",
   h_ladder="Practice ladder (go up one step at a time)",
   ladder=[("Sound", "sss"), ("Syllables", "sa · se · si · so · su"),
           ("Words", "sir · seven · sorry · bus · class · yes"),
           ("Sentences", "Yes sir, I am ready. · I studied science.")],
   h_track="My tracker (tick ✓ each time)", tday="Day", tcols=["Morning", "Afternoon", "Evening"]),
 "hi": dict(lang="हिंदी", title="‘स’ की आवाज़", kicker="ब्लॉक C · साफ़ आवाज़ें · नमूना",
   want='आप <b>“सर”</b> बोलना चाहते हैं।<br>लेकिन <b>“थर”</b> जैसा निकलता है।',
   why="क्यों? जीभ <b>दाँतों के बीच</b> से बाहर आ जाती है।",
   h_look="तस्वीरें देखिए", wrong="गलत", right="सही",
   cap_wrong="जीभ दाँतों के बीच से बाहर। आवाज़ “थ” जैसी।",
   cap_right="जीभ अंदर, ऊपर के दाँतों के पीछे। साफ़ “स”।",
   l_tip="जीभ की नोक", l_teeth="ऊपर के दाँत", l_air="हवा",
   h_front="सामने से", fw="जीभ दिख रही है", fr="दाँत लगभग मिले हुए। जीभ नहीं दिखती।",
   h_steps="ऐसे कीजिए: एक-एक स्टेप",
   steps=["हल्का सा मुस्कुराइए। दाँतों को <b>लगभग मिला</b> लीजिए।",
          "जीभ की नोक को <b>ऊपर के दाँतों के ठीक पीछे</b> रखिए। छूना नहीं है।",
          "जीभ के दोनों <b>किनारे</b> ऊपर के साइड वाले दाँतों से लगे रहें।",
          "पतली हवा छोड़िए: <b>स्स्स्स</b> (जैसे टायर से हवा निकलती है)।",
          "शीशे में देखिए। जीभ <b>नहीं</b> दिखनी चाहिए।"],
   tv_front="आगे के दाँत", tv_side="किनारे लगे हुए",
   h_feel="कैसा लगेगा", feel="जीभ की नोक पर ठंडी हवा महसूस होगी।",
   h_time="कितनी देर", time="5 मिनट<br>दिन में 3 बार",
   h_rep="कितनी बार", rep="‘स्स्स’ 5 सेकंड तक<br>5 बार",
   h_stop="कब रुकें", stop="जबड़े या जीभ में दर्द हो। आराम कीजिए और थेरेपिस्ट को बताइए।",
   h_ladder="अभ्यास की सीढ़ी (एक-एक सीढ़ी ऊपर चढ़िए)",
   ladder=[("आवाज़", "स्स्स"), ("अक्षर", "सा · से · सी · सो · सू"),
           ("शब्द", "सात · साल · सब · बस · दस · सर"),
           ("वाक्य", "जी सर, मैं तैयार हूँ। · मैंने साइंस पढ़ी है।")],
   h_track="मेरा ट्रैकर (हर बार ✓ लगाइए)", tday="दिन", tcols=["सुबह", "दोपहर", "शाम"]),
 "hn": dict(lang="Hinglish", title="‘S’ ki awaaz", kicker="Block C · Saaf Awaazein · Sample",
   want='Aap <b>“Sir”</b> bolna chahte hain.<br>Par <b>“Thir”</b> jaisa nikalta hai.',
   why="Kyun? Jeebh <b>daanton ke beech</b> se bahar aa jaati hai.",
   h_look="Pictures dekhiye", wrong="GALAT", right="SAHI",
   cap_wrong="Jeebh daanton ke beech se bahar. Awaaz “th” jaisi.",
   cap_right="Jeebh andar, upar ke daanton ke peeche. Saaf “s”.",
   l_tip="Jeebh ki nok", l_teeth="Upar ke daant", l_air="Hawa",
   h_front="Saamne se", fw="Jeebh dikh rahi hai", fr="Daant lagbhag mile hue. Jeebh nahi dikhti.",
   h_steps="Aise kijiye: step by step",
   steps=["Halka sa smile kijiye. Daanton ko <b>lagbhag mila</b> lijiye.",
          "Jeebh ki nok <b>upar ke daanton ke theek peeche</b> rakhiye. Touch nahi karna.",
          "Jeebh ke dono <b>side</b> upar ke side waale daanton se lage rahein.",
          "Patli hawa chhodiye: <b>sssss</b> (jaise tyre se hawa nikalti hai).",
          "Mirror mein dekhiye. Jeebh <b>nahi</b> dikhni chahiye."],
   tv_front="aage ke daant", tv_side="side lage hue",
   h_feel="Kaisa lagega", feel="Jeebh ki nok par thandi hawa feel hogi.",
   h_time="Kitni der", time="5 minute<br>din mein 3 baar",
   h_rep="Kitni baar", rep="‘sss’ 5 second tak<br>5 baar",
   h_stop="Kab rukein", stop="Jaw ya jeebh mein dard ho. Rest kijiye aur therapist ko bataiye.",
   h_ladder="Practice ki seedhi (ek-ek step upar)",
   ladder=[("Awaaz", "sss"), ("Akshar", "sa · se · si · so · su"),
           ("Shabd", "sir · seven · saat · saal · bas · das"),
           ("Vaakya", "Yes sir, main ready hoon. · Maine science padhi hai.")],
   h_track="Mera tracker (har baar ✓ lagaiye)", tday="Din", tcols=["Subah", "Dopahar", "Shaam"]),
}

DISCLAIMER = {"en": "General practice guide, not a replacement for therapy", "hi": "सामान्य अभ्यास गाइड, थेरेपी का विकल्प नहीं",
              "hn": "General practice guide, therapy ka replacement nahi"}


def shell(lang, inner, pno):
    return f'''<section class="page">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<div class="wmtext">VOCALZZ SPEECH &amp; AUDIO · VOCALZZ SPEECH &amp; AUDIO</div>
<div class="topbar"><img src="data:image/png;base64,{LOGO}"><span class="langtag">{T[lang]["lang"]}</span></div>
{inner}
<footer><span>© Vocalzz Speech &amp; Audio · Licensed to: ________ · Do not share</span>
<span>{DISCLAIMER[lang]} · {pno}</span></footer></section>'''


def page_understand(L):
    t = T[L]
    wrong_side = side(between=True, open_=6, ring=(20, 129, 12, RED),
                      labels=((22, 136, 110, 205, t["l_tip"], "start"), (57, 100, 80, 40, t["l_teeth"], "start")))
    right_side = side(tip=(74, 110), dorsum=120, air=True, ring=(80, 104, 11, GREEN),
                      labels=((76, 110, 120, 190, t["l_tip"], "start"), (57, 100, 80, 40, t["l_teeth"], "start"),
                              (14, 126, 14, 152, t["l_air"], "start")))
    return f'''
<div class="kicker">{t["kicker"]}</div><h1>{t["title"]}</h1>
<div class="want">{t["want"]}<div class="why">{t["why"]}</div></div>
<h2>{t["h_look"]}</h2>
<div class="pair">
<div class="pic bad"><div class="badge" style="background:{RED}">✗ {t["wrong"]}</div>{wrong_side}<p>{t["cap_wrong"]}</p></div>
<div class="pic good"><div class="badge" style="background:{GREEN}">✓ {t["right"]}</div>{right_side}<p>{t["cap_right"]}</p></div>
</div>
<h2>{t["h_front"]}</h2>
<div class="pair small">
<div class="pic bad"><div class="badge" style="background:{RED}">✗</div>{front(True)}<p>{t["fw"]}</p></div>
<div class="pic good"><div class="badge" style="background:{GREEN}">✓</div>{front(False)}<p>{t["fr"]}</p></div>
</div>'''


def page_do(L):
    t = T[L]
    zoom = "0 60 170 110"
    pics = [front(False),
            side(tip=(74, 110), dorsum=120, vb=zoom, ring=(80, 104, 11, GREEN)),
            top_view(t["tv_front"], t["tv_side"]),
            side(tip=(74, 110), dorsum=120, vb=zoom, air=True),
            front(False, mirror=True)]
    steps = "".join(f'<div class="step"><div class="num">{i+1}</div><div class="spic">{p}</div><div class="stxt">{s}</div></div>'
                    for i, (s, p) in enumerate(zip(t["steps"], pics)))
    lad = "".join(f'<div class="rung" style="margin-left:{i*5}mm"><span class="rn">{i+1}</span><b>{a}</b> {b}</div>'
                  for i, (a, b) in enumerate(t["ladder"]))
    rows = "".join(f'<tr><td>{t["tday"]} {d}</td><td></td><td></td><td></td></tr>' for d in range(1, 8))
    return f'''
<h2 class="first">{t["h_steps"]}</h2>
<div class="steps">{steps}</div>
<div class="facts">
<div><b>💭 {t["h_feel"]}</b>{t["feel"]}</div><div><b>⏱ {t["h_time"]}</b>{t["time"]}</div>
<div><b>🔁 {t["h_rep"]}</b>{t["rep"]}</div><div class="stop"><b>✋ {t["h_stop"]}</b>{t["stop"]}</div></div>
<div class="two"><div><h2>{t["h_ladder"]}</h2>{lad}</div>
<div><h2>{t["h_track"]}</h2><table class="trk"><tr><th></th>{"".join(f"<th>{c}</th>" for c in t["tcols"])}</tr>{rows}</table></div></div>'''


cover = f'''<section class="page cover">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<img class="clogo" src="data:image/png;base64,{LOGO}">
<div class="ctitle">Practice Handbook</div>
<div class="csub">Stammering · Voice · Clear Sounds</div>
<div class="clangs"><span>English</span><span>हिंदी</span><span>Hinglish</span></div>
<p class="cnote">Sample 2 · one topic (“The S sound”) shown in all 3 languages</p>
<div class="draft">SAMPLE · NOT FOR CLIENTS YET</div>
<p class="cfoot">Vocalzz Speech &amp; Audio · Sector 137, Noida · WhatsApp +91 99106 71188 · vocalzz.com</p></section>'''

pages, n = [cover], 2
for L in ("en", "hi", "hn"):
    pages.append(shell(L, page_understand(L), n)); n += 1
    pages.append(shell(L, page_do(L), n)); n += 1

CSS = (HERE / "fonts/deva.css").read_text() + f"""
@page {{ size:A4; margin:0; }} * {{ box-sizing:border-box; }}
body {{ margin:0; font-family:Inter,'Noto Sans Devanagari',sans-serif; color:{INK}; font-size:12pt; line-height:1.45; }}
svg text {{ font-family:Inter,'Noto Sans Devanagari',sans-serif; }}
.page {{ width:210mm; height:297mm; padding:24mm 13mm 16mm; position:relative; overflow:hidden; page-break-after:always; background:#fff; }}
.wm {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; pointer-events:none; z-index:0; }}
.wm img {{ width:120mm; opacity:.05; }}
.wmtext {{ position:absolute; top:46%; left:-20mm; right:-20mm; transform:rotate(-30deg); text-align:center; font-size:30pt; font-weight:800;
  color:{BLUE}; opacity:.05; letter-spacing:.1em; white-space:nowrap; z-index:0; }}
.page > *:not(.wm):not(.wmtext) {{ position:relative; z-index:1; }}
.topbar {{ position:absolute !important; top:0; left:0; right:0; height:17mm; background:{BLUE}; display:flex; align-items:center;
  justify-content:space-between; padding:0 13mm; }}
.topbar img {{ height:13mm; background:#fff; border-radius:6px; padding:1mm 2mm; }}
.langtag {{ background:#fff; color:{DARK}; font-weight:800; border-radius:20px; padding:3px 14px; font-size:12pt; }}
.kicker {{ color:{BLUE}; font-weight:700; font-size:10pt; text-transform:uppercase; letter-spacing:.05em; }}
h1 {{ font-size:30pt; margin:0 0 3mm; color:{DARK}; line-height:1.15; }}
h2 {{ font-size:14pt; color:{DARK}; margin:4mm 0 2mm; border-left:5px solid {BLUE}; padding-left:8px; }}
h2.first {{ margin-top:0; }}
.want {{ background:{SOFT}; border:2px solid {BLUE}; border-radius:14px; padding:4mm 5mm; font-size:16pt; line-height:1.35; }}
.why {{ font-size:13pt; margin-top:2mm; color:{DARK}; }}
.pair {{ display:grid; grid-template-columns:1fr 1fr; gap:4mm; }}
.pic {{ border:3px solid; border-radius:14px; overflow:hidden; background:#fff; position:relative; }}
.pic.bad {{ border-color:{RED}; }} .pic.good {{ border-color:{GREEN}; }}
.pic svg {{ width:100%; display:block; }}
.pair.small .pic svg {{ width:70%; margin:2mm auto 0; }}
.pic p {{ margin:0; padding:2mm 3mm 3mm; font-size:12pt; font-weight:600; }}
.badge {{ color:#fff; font-weight:800; font-size:13pt; padding:1.5mm 4mm; }}
.steps {{ display:grid; gap:2.5mm; }}
.step {{ display:grid; grid-template-columns:12mm 38mm 1fr; gap:4mm; align-items:center; background:{SOFT}; border-radius:12px; padding:1.5mm 4mm; }}
.num {{ width:11mm; height:11mm; border-radius:50%; background:{BLUE}; color:#fff; font-weight:800; font-size:16pt; display:flex; align-items:center; justify-content:center; }}
.spic svg {{ width:38mm; height:20mm; display:block; background:#fff; border-radius:8px; }}
.stxt {{ font-size:12.5pt; line-height:1.35; }}
.facts {{ display:grid; grid-template-columns:repeat(4,1fr); gap:2.5mm; margin-top:3mm; }}
.facts div {{ background:#fff; border:2px solid {BLUE}; border-radius:12px; padding:2mm 3mm; font-size:10.5pt; }}
.facts div.stop {{ border-color:{RED}; }}
.facts b {{ display:block; color:{DARK}; font-size:11pt; margin-bottom:1mm; }}
.two {{ display:grid; grid-template-columns:1.05fr 1fr; gap:5mm; }}
.rung {{ background:{SOFT}; border-left:5px solid {BLUE}; border-radius:8px; padding:1.6mm 3mm; margin:1.6mm 0; font-size:10.5pt; }}
.rn {{ display:inline-block; background:{BLUE}; color:#fff; border-radius:50%; width:6mm; height:6mm; text-align:center; font-weight:800; margin-right:2mm; font-size:10pt; }}
table.trk {{ width:100%; border-collapse:collapse; font-size:10pt; }}
table.trk th {{ background:{BLUE}; color:#fff; padding:1.5mm; }}
table.trk td {{ border:1.5px solid #cfe3f6; height:6mm; padding:0 2mm; background:#fff; }}
table.trk td:first-child {{ font-weight:700; color:{DARK}; width:18mm; }}
footer {{ position:absolute !important; bottom:5mm; left:13mm; right:13mm; display:flex; justify-content:space-between; gap:6mm;
  font-size:7.6pt; color:{GREY}; border-top:2px solid {BLUE}; padding-top:1.5mm; }}
.cover {{ text-align:center; padding-top:40mm; background:linear-gradient(180deg,#fff 55%,{SOFT}); }}
.clogo {{ width:62mm; }}
.ctitle {{ font-size:38pt; font-weight:800; color:{DARK}; margin-top:14mm; }}
.csub {{ font-size:16pt; color:{BLUE}; font-weight:600; }}
.clangs {{ margin-top:14mm; display:flex; justify-content:center; gap:4mm; }}
.clangs span {{ background:{BLUE}; color:#fff; border-radius:30px; padding:3mm 8mm; font-size:15pt; font-weight:700; }}
.cnote {{ margin-top:12mm; color:{GREY}; }}
.draft {{ display:inline-block; margin-top:8mm; border:2px dashed {RED}; color:{RED}; font-weight:800; padding:2mm 5mm; border-radius:8px; }}
.cfoot {{ position:absolute; bottom:12mm; left:0; right:0; color:{GREY}; font-size:9.5pt; }}
"""

html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Vocalzz Practice Handbook, sample 2</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
out = HERE / "handbook-sample-2.html"
out.write_text(html, encoding="utf-8")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{out}');await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{HERE / "handbook-sample-2.pdf"}',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True, cwd="/tmp")
print("done")
