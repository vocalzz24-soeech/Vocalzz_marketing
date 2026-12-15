"""Drawings for the full Vocalzz books (Handbook + Practice Book).
Reuses the approved Sample 2 drawings (side view, front view) and adds new ones.
Diagrams only: no photos, no faces (owner rule).
"""
import math, pathlib

HERE = pathlib.Path(__file__).parent
_src = (HERE / "build_sample2.py").read_text()
_ns = {"__file__": str(HERE / "build_sample2.py")}
exec(_src[:_src.index("# ------------------------------------------------------------------ text")], _ns)
_ws = (HERE / "build_web_samples.py").read_text()
_ns2 = {"__file__": str(HERE / "build_web_samples.py")}
exec(_ws[:_ws.index("# ------------------------------------------------------------------ text")], _ns2)

BLUE, DARK, SOFT, INK, GREY, RED, GREEN = (_ns[k] for k in ("BLUE", "DARK", "SOFT", "INK", "GREY", "RED", "GREEN"))
SKIN, TONGUE, TONGUE_LINE, LIP = (_ns[k] for k in ("SKIN", "TONGUE", "TONGUE_LINE", "LIP"))
AMBER = "#f59e0b"
LOGO, MARK, DEFS = _ns["LOGO"], _ns["MARK"], _ns["DEFS"]
side, front = _ns["side"], _ns["front"]
lungs, gauge, bubble = _ns2["lungs"], _ns2["gauge"], _ns2["bubble"]


def svg(vb, body):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{DEFS}{body}</svg>'


def txt(x, y, t, size=14, col=INK, anchor="middle", w=700):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{t}</text>'


def zig(x, y, col=RED, n=3):
    return f'<path d="M{x},{y} ' + " ".join(f"l6,-8 l6,8" for _ in range(n)) + f'" fill="none" stroke="{col}" stroke-width="3"/>'


ZOOM = "0 60 170 110"

LBLS = {
 "en": dict(types=[("Repetition", "b-b-b-ball", "The sound or word comes again and again"), ("Prolongation", "sssssun", "The sound gets stretched"),
                   ("Block", "— — ball", "No sound comes. Air feels stuck")],
            ice=["What people SEE", "repeats · stretches · blocks", "What you FEEL and DO inside:", "fear of certain words · shame · worry",
                 "switching words · avoiding calls", "staying quiet in meetings", "“What will they think of me?”"],
            smooth="My-name-is-Ra-hul", rush="MynameisRahul!", pause="pause", slow="slow", fast="fast", stuck="stuck", ease="ease out",
            stop="PAUSE", ladder=("Name", "Shop", "Phone", "Interview")),
 "hi": dict(types=[("दोहराना", "ब-ब-बस", "आवाज़ या शब्द बार-बार आता है"), ("खिंचना", "सssssब", "आवाज़ लंबी खिंच जाती है"),
                   ("अटकना (ब्लॉक)", "— — बस", "आवाज़ नहीं निकलती। हवा रुकी लगती है")],
            ice=["लोग जो देखते हैं", "दोहराना · खिंचना · अटकना", "अंदर आप जो महसूस करते और करते हैं:", "कुछ शब्दों का डर · शर्म · चिंता",
                 "शब्द बदलना · कॉल से बचना", "मीटिंग में चुप रहना", "“लोग मेरे बारे में क्या सोचेंगे?”"],
            smooth="मेरा-नाम-है-रा-हुल", rush="मेरानामहैराहुल!", pause="रुकें", slow="धीमा", fast="तेज़", stuck="अटके", ease="धीरे निकलें",
            stop="रुकें", ladder=("नाम", "दुकान", "फ़ोन", "इंटरव्यू")),
 "hl": dict(types=[("Repetition (dohrana)", "b-b-b-bus", "Sound ya word baar-baar aata hai"), ("Stretch (khinchna)", "sssssab", "Sound lamba khinch jaata hai"),
                   ("Block (atakna)", "— — bus", "Awaaz nahi nikalti. Hawa ruki lagti hai")],
            ice=["Log jo DEKHTE hain", "repeat · stretch · block", "Andar aap jo FEEL aur KARTE ho:", "kuch words ka darr · sharam · tension",
                 "word badalna · call avoid karna", "meeting mein chup rehna", "“Log mere baare mein kya sochenge?”"],
            smooth="Mera-naam-hai-Ra-hul", rush="MeranaamhaiRahul!", pause="pause", slow="slow", fast="fast", stuck="atke", ease="dheere niklo",
            stop="PAUSE", ladder=("Naam", "Dukaan", "Phone", "Interview")),
}
LBL = dict(LBLS["en"])


def set_lang(L):
    LBL.clear(); LBL.update(LBLS[L])


# ---------------------------------------------------------------- mouth
def tongue_hard(lbl=None, zoom=False):
    s = side(tip=(78, 99), dorsum=114, ring=(78, 100, 12, RED), vb=ZOOM if zoom else "0 0 300 240",
             labels=() if (zoom or not lbl) else ((80, 104, 120, 190, lbl[0], "start"), (57, 100, 80, 40, lbl[1], "start")))
    return s.replace("</svg>", zig(92, 86) + "</svg>")


def tongue_light(lbl=None, zoom=False, air=True):
    return side(tip=(76, 106), dorsum=120, air=air, ring=(78, 103, 11, GREEN), vb=ZOOM if zoom else "0 0 300 240",
                labels=() if (zoom or not lbl) else ((76, 108, 120, 190, lbl[0], "start"), (57, 100, 80, 40, lbl[1], "start"),
                                                      (14, 126, 14, 152, lbl[2], "start")))


def tongue_rest(zoom=True):
    return side(tip=(70, 122), dorsum=126, open_=8, vb=ZOOM if zoom else "0 0 300 240", air=True)


def lips(hard, zoom=False, lbl=None):
    """Lips closed for P / B / M. hard=True: pressed, tense."""
    o = -16 if hard else -12
    vb = "0 50 180 140" if zoom else "0 0 300 240"
    s = side(tip=(70, 124), dorsum=128, open_=o, vb=vb)
    extra = ""
    if hard:
        extra += f'<circle cx="34" cy="116" r="20" fill="none" stroke="{RED}" stroke-width="3"/>' + zig(6, 92) + zig(6, 146)
        extra += f'<path d="M-2,116 L10,116" stroke="{RED}" stroke-width="5"/>'
    else:
        extra += f'<circle cx="34" cy="116" r="20" fill="none" stroke="{GREEN}" stroke-width="3"/>'
        extra += f'<path d="M30,116 C20,116 12,118 0,118" stroke="{BLUE}" stroke-width="3" stroke-dasharray="5 4" marker-end="url(#ar)"/>'
    if lbl and not zoom:
        extra += f'<line x1="40" y1="116" x2="110" y2="200" stroke="{INK}" stroke-width="1.3"/>{txt(114, 205, lbl, 14, INK, "start")}'
    return s.replace("</svg>", extra + "</svg>")


def back_tongue(hard, zoom=False, lbl=None):
    """K / G: back of tongue touches the soft roof."""
    vb = "40 40 230 160" if zoom else "0 0 300 240"
    s = side(tip=(70, 122), dorsum=82 if hard else 90, vb=vb, open_=4)
    col = RED if hard else GREEN
    extra = f'<circle cx="190" cy="92" r="20" fill="none" stroke="{col}" stroke-width="3"/>'
    if hard:
        extra += zig(170, 66)
    if lbl and not zoom:
        extra += f'<line x1="196" y1="100" x2="236" y2="176" stroke="{INK}" stroke-width="1.3"/>{txt(232, 194, lbl, 14, INK, "end")}'
    return s.replace("</svg>", extra + "</svg>")


# ---------------------------------------------------------------- voice box (seen from above)
def folds(state, label=None):
    """state: open | gentle | slam | stuck"""
    b = f'<ellipse cx="150" cy="110" rx="92" ry="84" fill="#f7c9b6" stroke="#b77462" stroke-width="4"/>'
    b += f'<ellipse cx="150" cy="110" rx="70" ry="66" fill="#5b2730"/>'
    gap = {"open": 48, "gentle": 6, "slam": 0, "stuck": 0}[state]
    for sx in (-1, 1):
        x0 = 150 + sx * gap / 2
        b += (f'<path d="M150,{48} L{x0},{60} L{x0+sx*gap*0.3},{170} L150,{176} L{150+sx*62},{150} L{150+sx*62},{70} Z" '
              f'fill="#fbe3d6" stroke="#b77462" stroke-width="3"/>')
    if state == "open":
        for dx in (-8, 0, 8):
            b += f'<path d="M{150+dx},184 L{150+dx},40" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#ar)"/>'
    if state == "gentle":
        b += f'<path d="M150,186 L150,34" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 5" marker-end="url(#ar)"/>'
        for r in (18, 30):
            b += f'<path d="M{150-r},{30-r/3} Q150,{30-r} {150+r},{30-r/3}" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    if state == "slam":
        b += f'<path d="M100,110 L136,110" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/><path d="M200,110 L164,110" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>'
        b += txt(150, 24, "💥", 26)
    if state == "stuck":
        for i, x in enumerate((122, 150, 178)):
            b += f'<circle cx="{x}" cy="{198}" r="7" fill="{RED}" opacity=".85"/>'
        b += zig(126, 30)
    if label:
        b += txt(150, 222, label, 16, DARK)
    return svg("0 0 300 230", b)


# ---------------------------------------------------------------- body
def torso_breath(good, small=False):
    col = GREEN if good else RED
    b = (f'<path d="M30,200 C26,130 50,100 86,94 L86,60 C86,46 124,46 124,60 L124,94 C160,100 184,130 180,200 Z" fill="{SKIN}" stroke="#d29a85" stroke-width="3"/>')
    if good:
        b += f'<ellipse cx="105" cy="160" rx="{40}" ry="26" fill="#d6f2e3" stroke="{GREEN}" stroke-width="3" stroke-dasharray="6 4"/>'
        b += f'<path d="M105,160 L56,160" stroke="{GREEN}" stroke-width="4" marker-end="url(#ar)"/><path d="M105,160 L154,160" stroke="{GREEN}" stroke-width="4" marker-end="url(#ar)"/>'
        b += f'<path d="M64,98 L148,98" stroke="{GREEN}" stroke-width="3"/>'
    else:
        b += f'<path d="M50,104 V72" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/><path d="M160,104 V72" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>'
        b += zig(88, 84, RED, 3)
    b += f'<path d="M105,6 V40" stroke="{BLUE}" stroke-width="4" stroke-dasharray="6 4" marker-end="url(#ar)"/>'
    return svg("0 0 210 206", b)


def thermo(level, label=None):
    """level 0..10"""
    h = 150
    fill = level / 10 * h
    col = GREEN if level <= 3 else (AMBER if level <= 6 else RED)
    b = (f'<rect x="80" y="14" width="30" height="{h+10}" rx="15" fill="#fff" stroke="{INK}" stroke-width="3"/>'
         f'<circle cx="95" cy="{h+36}" r="24" fill="{col}" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="87" y="{h+20-fill}" width="16" height="{fill+4}" fill="{col}"/>')
    for i in range(0, 11, 2):
        y = h + 20 - i / 10 * h
        b += f'<line x1="112" y1="{y}" x2="122" y2="{y}" stroke="{INK}" stroke-width="2"/>{txt(132, y+5, i, 13, INK, "start", 600)}'
    if label:
        b += txt(95, h + 82, label, 14, DARK)
    return svg("0 0 190 250", b)


# ---------------------------------------------------------------- speech pictures
def stam_types():
    """Three kinds of stammering."""
    cards = [t + (k,) for t, k in zip(LBL["types"], ("bounce", "stretch", "block"))]
    out = []
    for name, ex, d, kind in cards:
        b = ""
        if kind == "bounce":
            for i, x in enumerate((30, 75, 120)):
                b += f'<path d="M{x},86 Q{x+20},{30+i*4} {x+40},86" fill="none" stroke="{AMBER}" stroke-width="4"/>'
            b += f'<circle cx="170" cy="80" r="10" fill="{BLUE}"/>'
        elif kind == "stretch":
            b += f'<path d="M20,70 C40,50 60,90 80,70 S120,50 140,70 S170,85 180,70" fill="none" stroke="{AMBER}" stroke-width="5"/>'
            b += f'<path d="M20,96 H180" stroke="{GREY}" stroke-width="2" marker-end="url(#ar)"/>'
        else:
            b += f'<rect x="80" y="36" width="16" height="60" rx="4" fill="{RED}"/><path d="M20,66 H74" stroke="{BLUE}" stroke-width="4" marker-end="url(#ar)"/>'
            b += f'<path d="M104,66 H180" stroke="#cfd8e3" stroke-width="4" stroke-dasharray="6 6"/>'
        b += txt(100, 24, ex, 20, DARK, w=800)
        out.append(f'<div class="tcard"><div class="tname">{name}</div>{svg("0 0 200 106", b)}<p>{d}</p></div>')
    return '<div class="tcards">' + "".join(out) + "</div>"


def iceberg():
    b = (f'<rect x="0" y="0" width="560" height="70" fill="#f3f9ff"/><rect x="0" y="70" width="560" height="230" fill="#d7ebfb"/>'
         f'<path d="M0,70 Q70,62 140,70 T280,70 T420,70 T560,70" fill="none" stroke="{BLUE}" stroke-width="3"/>'
         f'<path d="M200,8 L360,8 L390,70 L170,70 Z" fill="#fff" stroke="{DARK}" stroke-width="3"/>'
         f'<path d="M210,70 L350,70 L470,290 L90,290 Z" fill="#eef6fd" stroke="{DARK}" stroke-width="3"/>')
    b += txt(280, 46, LBL["ice"][0], 15, DARK, w=800)
    b += txt(470, 34, LBL["ice"][1], 13, INK)
    lines = LBL["ice"][2:]
    for i, l in enumerate(lines):
        b += txt(280, 110 + i * 32, l, 16 if i == 0 else 14, DARK if i == 0 else INK, w=800 if i == 0 else 600)
    return svg("0 0 560 300", b)


def stretch_line(smooth=True):
    if smooth:
        b = f'<path d="M10,70 C60,40 110,40 160,60 S260,80 310,56 S400,40 440,60" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>'
        b += txt(225, 108, LBL["smooth"], 22, DARK, w=800)
    else:
        b = ""
        for i, x in enumerate(range(10, 430, 36)):
            b += f'<path d="M{x},{70 - (i % 2) * 34} L{x+18},{36 + (i % 2) * 34}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
        b += txt(225, 108, LBL["rush"], 22, RED, w=800)
    return svg("0 0 450 120", b)


def phrase_blocks(words, col=BLUE):
    """Speech chunks with pause gaps."""
    x, b = 6, ""
    for i, w in enumerate(words):
        wd = 18 + len(w) * 11
        b += f'<rect x="{x}" y="20" width="{wd}" height="42" rx="12" fill="{SOFT}" stroke="{col}" stroke-width="3"/>{txt(x+wd/2, 47, w, 16, DARK)}'
        x += wd
        if i < len(words) - 1:
            b += f'<text x="{x+14}" y="50" font-size="22" font-weight="800" fill="{AMBER}" text-anchor="middle">/</text>'
            b += txt(x + 14, 84, LBL["pause"], 11, GREY, w=600)
            x += 28
    return svg(f"0 0 {x+6} 92", b)


def speed_gauge(level, label=""):
    """Speed dial 0..10."""
    b = ""
    for i, col in enumerate((GREEN, AMBER, RED)):
        a0, a1 = math.pi * (1 - i / 3), math.pi * (1 - (i + 1) / 3)
        x0, y0, x1, y1 = 100 + 80 * math.cos(a0), 100 - 80 * math.sin(a0), 100 + 80 * math.cos(a1), 100 - 80 * math.sin(a1)
        b += f'<path d="M{x0:.1f},{y0:.1f} A80,80 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="{col}" stroke-width="18"/>'
    a = math.pi * (1 - level / 10)
    b += f'<line x1="100" y1="100" x2="{100+64*math.cos(a):.1f}" y2="{100-64*math.sin(a):.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="100" cy="100" r="8" fill="{INK}"/>'
    b += txt(30, 120, LBL["slow"], 12, GREY, w=600) + txt(170, 120, LBL["fast"], 12, GREY, w=600)
    if label:
        b += txt(100, 140, label, 14, DARK)
    return svg("0 0 200 146", b)


def cloud(text, col):
    b = (f'<path d="M40,80 C10,80 10,40 40,40 C40,12 90,8 100,30 C112,8 160,12 160,40 C190,40 190,80 160,80 Z" fill="#fff" stroke="{col}" stroke-width="4"/>'
         f'<circle cx="40" cy="96" r="6" fill="#fff" stroke="{col}" stroke-width="3"/><circle cx="28" cy="106" r="4" fill="#fff" stroke="{col}" stroke-width="3"/>')
    lines = text.split("|")
    for i, l in enumerate(lines):
        b += txt(100, 58 + (i - (len(lines) - 1) / 2) * 17, l, 14, DARK)
    return svg("0 0 200 112", b)


def phone_icon(col=BLUE):
    b = (f'<rect x="60" y="8" width="50" height="94" rx="10" fill="#fff" stroke="{col}" stroke-width="4"/>'
         f'<rect x="66" y="20" width="38" height="62" rx="3" fill="{SOFT}"/><circle cx="85" cy="92" r="4" fill="{col}"/>')
    for r in (12, 22):
        b += f'<path d="M{112+r/2},{40-r/2} Q{120+r},55 {112+r/2},{70+r/2}" fill="none" stroke="{col}" stroke-width="3"/>'
    return svg("0 0 170 110", b)


def person(x, y, col=BLUE, s=1.0):
    """Abstract figure, no face."""
    return (f'<circle cx="{x}" cy="{y}" r="{12*s}" fill="{col}"/>'
            f'<path d="M{x-18*s},{y+44*s} Q{x-18*s},{y+16*s} {x},{y+16*s} Q{x+18*s},{y+16*s} {x+18*s},{y+44*s} Z" fill="{col}"/>')


def interview_icon():
    b = person(45, 28, GREY) + person(125, 28, BLUE)
    b += f'<rect x="20" y="72" width="130" height="10" rx="3" fill="#b9c7d6"/><rect x="30" y="82" width="6" height="22" fill="#b9c7d6"/><rect x="134" y="82" width="6" height="22" fill="#b9c7d6"/>'
    b += f'<rect x="62" y="62" width="26" height="12" rx="2" fill="#fff" stroke="{GREY}"/>'
    return svg("0 0 170 110", b)


def group_icon():
    b = "".join(person(x, 30 + (i % 2) * 6, c, .8) for i, (x, c) in enumerate(((25, GREY), (65, GREY), (105, BLUE), (145, GREY))))
    b += f'<path d="M105,22 q10,-16 24,-12" fill="none" stroke="{GREEN}" stroke-width="3"/><path d="M113,14 q8,-10 20,-8" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    return svg("0 0 170 110", b)


def present_icon():
    b = f'<rect x="70" y="8" width="92" height="60" rx="4" fill="#fff" stroke="{BLUE}" stroke-width="3"/>'
    b += f'<polyline points="80,56 100,40 118,48 150,20" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    b += person(38, 36, BLUE)
    return svg("0 0 170 110", b)


def diary_icon():
    b = f'<rect x="40" y="8" width="90" height="96" rx="6" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'
    for y in (30, 46, 62, 78):
        b += f'<line x1="54" y1="{y}" x2="116" y2="{y}" stroke="#cfe3f6" stroke-width="3"/>'
    b += f'<path d="M120,96 L150,40 L158,44 L128,100 Z" fill="{AMBER}" stroke="{INK}" stroke-width="2"/>'
    return svg("0 0 170 110", b)


def clock_icon(mins="5"):
    b = f'<circle cx="85" cy="46" r="36" fill="#fff" stroke="{BLUE}" stroke-width="5"/>'
    b += f'<line x1="85" y1="46" x2="85" y2="20" stroke="{INK}" stroke-width="4"/><line x1="85" y1="46" x2="104" y2="46" stroke="{INK}" stroke-width="4"/>{txt(85, 104, mins, 15, DARK)}'
    return svg("0 0 170 110", b)


def record_icon():
    b = f'<rect x="58" y="6" width="54" height="98" rx="10" fill="#fff" stroke="{BLUE}" stroke-width="4"/><circle cx="85" cy="50" r="16" fill="{RED}"/>'
    b += txt(85, 88, "REC", 12, RED, w=800)
    return svg("0 0 170 110", b)


def ladder_icon(steps=None):
    steps = steps or LBL["ladder"]
    b = f'<path d="M20,104 V6 M70,104 V6" stroke="{DARK}" stroke-width="5"/>'
    for i, s in enumerate(steps):
        y = 94 - i * 26
        b += f'<path d="M20,{y} H70" stroke="{DARK}" stroke-width="4"/>{txt(80, y+5, s, 14, BLUE if i < len(steps) - 1 else RED, "start")}'
    return svg("0 0 170 110", b)


def stop_icon():
    b = f'<polygon points="60,10 110,10 140,40 140,80 110,108 60,108 30,80 30,40" fill="{RED}"/>' + txt(85, 66, LBL["stop"], 20, "#fff", w=800)
    return svg("0 0 170 118", b)


def check_icon(t="✓"):
    return svg("0 0 170 110", f'<circle cx="85" cy="55" r="44" fill="{GREEN}"/>' + txt(85, 72, t, 46, "#fff", w=800))


def slide_icon():
    b = f'<path d="M12,26 H50" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
    b += f'<path d="M50,26 C80,26 90,84 160,84" fill="none" stroke="{GREEN}" stroke-width="6" stroke-dasharray="8 6" marker-end="url(#ar)"/>'
    b += txt(40, 60, LBL["stuck"], 13, RED) + txt(120, 70, LBL["ease"], 13, GREEN)
    return svg("0 0 170 110", b)


def map_icon():
    b = ""
    for i, (l, c) in enumerate((("P", RED), ("T", AMBER), ("A", GREEN), ("M", GREEN), ("K", RED), ("S", AMBER))):
        x, y = 20 + (i % 3) * 48, 12 + (i // 3) * 48
        b += f'<rect x="{x}" y="{y}" width="40" height="40" rx="8" fill="{c}"/>' + txt(x + 20, y + 28, l, 20, "#fff", w=800)
    return svg("0 0 170 110", b)
