"""Extra drawings for the Voice and Clear Sounds books (15 Dec 2026).
Builds on book_art.py (same colours, same side/front mouth views). Diagrams only: no photos, no faces.
Pictures carry no words (only symbols), so the same drawings work in English, Hindi and Hinglish.
"""
import math
from book_art import *            # noqa
from book_art import _ns2, _ns
top_view = _ns["top_view"]

_throat = _ns2["throat"]


# ---------------------------------------------------------------- voice
def throat(high, waves=True, wide=False):
    """Voice box in the neck: high + tight (red) or low + relaxed (green). No words."""
    return _throat(high, None, small=True, waves=waves, wide=wide)


def straw(water=False, good=True):
    col = GREEN if good else RED
    b = f'<path d="M18,74 Q34,58 58,64 L58,88 Q36,94 18,84 Z" fill="{LIP}"/>'
    b += f'<rect x="56" y="70" width="70" height="10" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="3" transform="rotate({18 if water else 0} 56 75)"/>'
    if water:
        b += f'<rect x="104" y="72" width="52" height="34" rx="4" fill="#d6ecfb" stroke="{BLUE}" stroke-width="3"/>'
        for x, y in ((122, 86), (132, 80), (140, 92)):
            b += f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
    else:
        for r in (10, 20):
            b += f'<path d="M{132+r/2},{60-r/2} Q{140+r},75 {132+r/2},{90+r/2}" fill="none" stroke="{col}" stroke-width="3"/>'
    b += f'<path d="M10,36 l8,-6 l8,6 l8,-6 l8,6" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    return svg("0 0 170 110", b)


def glass():
    b = (f'<path d="M58,12 L112,12 L104,100 L66,100 Z" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'
         f'<path d="M62,40 L108,40 L103,96 L67,96 Z" fill="#cfe6fb"/>')
    b += f'<path d="M136,30 q10,14 0,26 q-10,-12 0,-26 Z" fill="{BLUE}"/>'
    return svg("0 0 170 110", b)


def steam():
    b = f'<path d="M50,64 H120 Q120,100 85,100 Q50,100 50,64 Z" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'
    for x in (70, 85, 100):
        b += f'<path d="M{x},56 q-8,-10 0,-20 q8,-10 0,-20" fill="none" stroke="{GREY}" stroke-width="3"/>'
    return svg("0 0 170 110", b)


def buzz(good=True):
    """Closed lips humming 'mmm' with the buzz felt on the lips and nose area (mouth only, no face)."""
    col = GREEN if good else RED
    b = (f'<ellipse cx="85" cy="70" rx="60" ry="22" fill="{LIP}"/><path d="M28,70 Q85,78 142,70" stroke="#a85f5f" stroke-width="3" fill="none"/>')
    if good:
        for r in (14, 26, 38):
            b += f'<path d="M{85-r-30},{70-r} Q85,{40-r} {85+r+30},{70-r}" fill="none" stroke="{col}" stroke-width="3" opacity="{1-r/60:.2f}"/>'
    else:
        b += zig(60, 104, RED, 4)
    return svg("0 0 170 110", b)


def pitch_line(kind):
    """kind: high (thin, high), natural (lower, steady), flat (monotone), melody (rises and falls)."""
    pts = []
    for i in range(0, 141, 3):
        if kind == "high":
            y = 26 + 3 * math.sin(i / 4)
        elif kind == "natural":
            y = 70 + 4 * math.sin(i / 14)
        elif kind == "flat":
            y = 58
        else:
            y = 58 - 22 * math.sin(i / 22)
        pts.append(f"{18+i},{y:.1f}")
    col = {"high": RED, "flat": RED}.get(kind, GREEN)
    b = f'<rect x="10" y="8" width="150" height="94" rx="8" fill="#fff" stroke="#cfe3f6" stroke-width="2"/>'
    if kind == "natural":
        b += f'<rect x="12" y="58" width="146" height="24" fill="#d6f2e3"/>'
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
    b += txt(150, 22, "♪", 14, GREY)
    return svg("0 0 170 110", b)


def loud_meter(level):
    """level 1..5 bars. 1 = too soft (amber), 3 = good (green), 5 = shouting (red)."""
    b = ""
    cols = (AMBER, GREEN, GREEN, RED, RED)
    for i in range(5):
        h = 18 + i * 16
        on = i < level
        b += f'<rect x="{26+i*26}" y="{100-h}" width="20" height="{h}" rx="3" fill="{cols[i] if on else "#e6edf5"}"/>'
    return svg("0 0 170 110", b)


def posture(good):
    col = GREEN if good else RED
    if good:
        b = f'<circle cx="85" cy="18" r="11" fill="{BLUE}"/><path d="M85,30 V72 M85,40 L64,58 M85,40 L106,58 M85,72 L72,104 M85,72 L98,104" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>'
        b += f'<path d="M120,10 V100" stroke="{col}" stroke-width="3" stroke-dasharray="5 4"/>'
    else:
        b = f'<circle cx="104" cy="28" r="11" fill="{BLUE}"/><path d="M98,38 Q86,56 86,72 M90,46 L70,62 M90,46 L106,64 M86,72 L74,104 M86,72 L98,104" stroke="{BLUE}" fill="none" stroke-width="7" stroke-linecap="round"/>'
        b += zig(112, 46, RED)
    return svg("0 0 170 110", b)


def yawn_sigh():
    b = f'<ellipse cx="60" cy="56" rx="34" ry="40" fill="{LIP}"/><ellipse cx="60" cy="56" rx="22" ry="30" fill="#6b2d35"/>'
    b += f'<path d="M100,30 C130,30 130,80 160,84" fill="none" stroke="{GREEN}" stroke-width="5" marker-end="url(#ar)"/>'
    return svg("0 0 170 110", b)


def hand_neck(good=True):
    """Fingertips resting lightly on the side of the neck (outline only)."""
    col = GREEN if good else RED
    b = f'<path d="M50,6 C48,40 48,70 50,104 M120,6 C122,40 122,70 120,104" stroke="#d29a85" stroke-width="7" fill="none"/>'
    b += f'<rect x="64" y="{40 if good else 22}" width="42" height="22" rx="8" fill="#f7c9b6" stroke="#b77462" stroke-width="3"/>'
    b += f'<path d="M150,40 q-20,6 -28,14 M150,50 q-18,4 -26,10" stroke="{BLUE}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    b += f'<path d="M85,{70 if good else 20}" />'
    if not good:
        b += f'<path d="M85,70 V44" stroke="{RED}" stroke-width="4" marker-end="url(#ar)"/>'
    else:
        b += f'<path d="M85,20 V36" stroke="{GREEN}" stroke-width="4" marker-end="url(#ar)"/>'
    return svg("0 0 170 110", b)


def mic_icon():
    b = f'<rect x="70" y="8" width="30" height="52" rx="15" fill="#fff" stroke="{BLUE}" stroke-width="4"/>'
    b += f'<path d="M58,46 Q58,76 85,76 Q112,76 112,46" fill="none" stroke="{BLUE}" stroke-width="4"/><path d="M85,76 V98 M68,98 H102" stroke="{BLUE}" stroke-width="4"/>'
    return svg("0 0 170 110", b)


def distance(level):
    """Speaker and listener at 1, 2 or 3 steps apart."""
    gap = 30 + level * 30
    b = person(30, 34, BLUE) + person(30 + gap + 20, 34, GREY)
    for r in range(level):
        b += f'<path d="M{52+r*12},{30} q8,14 0,28" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    return svg("0 0 170 110", b)


def counting(n="1 2 3 4 5"):
    return bubble(n)


# ---------------------------------------------------------------- clear sounds: side views (facing left)
def s_right(zoom=False):
    return side(tip=(74, 110), dorsum=120, air=True, ring=(80, 104, 11, GREEN), vb=ZOOM if zoom else "0 0 300 240")


def s_lisp(zoom=False):
    return side(between=True, open_=6, ring=(20, 129, 12, RED), vb=ZOOM if zoom else "0 0 300 240")


def th_right(zoom=False):
    return side(between=True, open_=6, ring=(20, 129, 12, GREEN), air=True, vb=ZOOM if zoom else "0 0 300 240")


def t_for_th(zoom=False):
    return side(tip=(70, 100), dorsum=114, ring=(66, 100, 12, RED), vb=ZOOM if zoom else "0 0 300 240")


def sh_right(zoom=False):
    s = side(tip=(92, 104), dorsum=112, air=True, ring=(94, 98, 12, GREEN), vb=ZOOM if zoom else "0 0 300 240")
    return s


def r_right(zoom=False):
    s = side(tip=(100, 104), dorsum=118, ring=(100, 96, 12, GREEN), vb=ZOOM if zoom else "0 0 300 240")
    return s.replace("</svg>", f'<path d="M100,100 L100,90" stroke="{GREEN}" stroke-width="3" stroke-dasharray="3 3"/></svg>')


def r_wrong(zoom=False):
    """Lips do the work (sounds like w): lips pushed forward, tongue low."""
    s = side(tip=(70, 124), dorsum=128, open_=-6, ring=(30, 118, 18, RED), vb=ZOOM if zoom else "0 0 300 240")
    return s


def l_right(zoom=False):
    s = side(tip=(68, 99), dorsum=124, air=False, ring=(68, 98, 11, GREEN), vb=ZOOM if zoom else "0 0 300 240")
    return s


def tap_r(zoom=False):
    """Hindi र: a single quick tap of the tongue tip on the ridge."""
    s = side(tip=(70, 101), dorsum=118, ring=(70, 99, 11, GREEN), vb=ZOOM if zoom else "0 0 300 240")
    return s.replace("</svg>", f'<path d="M86,124 Q70,106 76,98" fill="none" stroke="{BLUE}" stroke-width="3" marker-end="url(#ar)"/></svg>')


def j_wrong(zoom=False):
    """Z said as J: the tongue blade touches and stops the air."""
    s = side(tip=(80, 98), dorsum=108, ring=(84, 96, 13, RED), vb=ZOOM if zoom else "0 0 300 240")
    return s.replace("</svg>", zig(96, 84) + "</svg>")


def k_g(zoom=False):
    return back_tongue(False, zoom)


def lipteeth(kind):
    """Front view of the mouth (no face). kind: f (top teeth on lower lip, air), v (same + buzz),
    ph (lips pressed together, then a pop), w (lips round, teeth not touching)."""
    b = ""
    if kind in ("f", "v"):
        b += f'<path d="M14,52 Q100,6 186,52 Q100,40 14,52 Z" fill="{LIP}"/>'
        for i in range(7):
            x = 44 + i * 16
            h = 20 - abs(i - 3) * 2
            b += f'<rect x="{x}" y="{46}" width="14" height="{h}" rx="3" fill="#fff" stroke="#bbb"/>'
        b += f'<path d="M20,64 Q100,58 180,64 Q100,112 20,64 Z" fill="{LIP}"/>'
        b += f'<circle cx="100" cy="64" r="18" fill="none" stroke="{GREEN}" stroke-width="3"/>'
        for dy in (-6, 6):
            b += f'<path d="M150,{64+dy} q10,-4 20,0 t20,0" fill="none" stroke="{BLUE}" stroke-width="2.5"/>'
        if kind == "v":
            b += zig(76, 104, GREEN, 4)
    elif kind == "ph":
        b += f'<path d="M14,60 Q100,14 186,60 Q100,58 14,60 Z" fill="{LIP}"/><path d="M14,62 Q100,64 186,62 Q100,104 14,62 Z" fill="{LIP}"/>'
        b += f'<circle cx="100" cy="61" r="18" fill="none" stroke="{RED}" stroke-width="3"/>' + txt(160, 30, "💥", 20)
    else:  # w
        b += f'<ellipse cx="100" cy="60" rx="40" ry="34" fill="{LIP}"/><ellipse cx="100" cy="60" rx="16" ry="14" fill="#6b2d35"/>'
        b += f'<circle cx="100" cy="60" r="44" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    return f'<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg">{DEFS}{b}</svg>'


def round_lips(good=True):
    """SH: lips pushed a little forward and rounded (front view)."""
    col = GREEN if good else RED
    rx = 52 if good else 76
    b = f'<ellipse cx="100" cy="60" rx="{rx}" ry="30" fill="{LIP}"/><ellipse cx="100" cy="60" rx="{rx-24}" ry="12" fill="#6b2d35"/>'
    for i in range(5 if good else 7):
        x = 100 - (5 if good else 7) * 8 + i * 16 + 1
        b += f'<rect x="{x}" y="49" width="14" height="10" rx="2" fill="#fff" stroke="#bbb"/><rect x="{x}" y="61" width="14" height="9" rx="2" fill="#fff" stroke="#bbb"/>'
    b += f'<circle cx="100" cy="60" r="{rx+6}" fill="none" stroke="{col}" stroke-width="3"/>' if good else zig(70, 108, RED, 5)
    return f'<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg">{DEFS}{b}</svg>'


def voice_on(on=True):
    """Hand on throat: buzz on (Z, V, voice) or off (S, F)."""
    return folds("gentle" if on else "open")


def ear_icon(good=True):
    col = GREEN if good else RED
    b = f'<path d="M70,90 C40,90 40,50 52,34 C66,14 110,14 116,44 C120,64 96,68 98,84 C100,98 84,100 76,96" fill="#f6d8ca" stroke="#d29a85" stroke-width="5"/>'
    for r in (14, 26):
        b += f'<path d="M{124+r/2},{40-r/2} Q{132+r},55 {124+r/2},{70+r/2}" fill="none" stroke="{col}" stroke-width="3"/>'
    return svg("0 0 170 110", b)


def mirror_icon():
    b = f'<ellipse cx="85" cy="50" rx="38" ry="44" fill="#eaf4fd" stroke="{BLUE}" stroke-width="5"/><path d="M85,94 V106 M66,106 H104" stroke="{BLUE}" stroke-width="5"/>'
    b += f'<ellipse cx="85" cy="58" rx="20" ry="8" fill="{LIP}"/>'
    return svg("0 0 170 110", b)


def mouth_map():
    """Side view with numbered places: 1 lips, 2 teeth, 3 ridge, 4 roof, 5 soft roof, 6 tongue tip, 7 back of tongue."""
    s = side(tip=(74, 112), dorsum=120)
    pts = ((24, 104, "1"), (57, 110, "2"), (80, 94, "3"), (140, 80, "4"), (205, 92, "5"), (80, 118, "6"), (180, 126, "7"))
    extra = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{BLUE}"/>' + txt(x, y + 5, n, 13, "#fff", w=800) for x, y, n in pts)
    return s.replace("</svg>", extra + "</svg>")


def pair_cards(a, b, ca=BLUE, cb=BLUE):
    x = (f'<rect x="6" y="20" width="74" height="70" rx="10" fill="#fff" stroke="{ca}" stroke-width="4"/>{txt(43, 64, a, 20, ca, w=800)}'
         f'<rect x="90" y="20" width="74" height="70" rx="10" fill="#fff" stroke="{cb}" stroke-width="4"/>{txt(127, 64, b, 20, cb, w=800)}')
    return svg("0 0 170 110", x)


def steps_icon(n=4):
    b = ""
    for i in range(n):
        b += f'<rect x="{14+i*38}" y="{92-(i+1)*20}" width="34" height="{(i+1)*20}" rx="4" fill="{BLUE if i < n-1 else GREEN}"/>'
    return svg("0 0 170 110", b)


def x_ray(sound):
    """Simple picture of the Sound X-ray: S = high bright band, SH = lower band, F = faint wide band."""
    band = {"s": (14, 34, 1), "sh": (40, 62, 1), "f": (14, 90, .35), "z": (14, 34, 1)}[sound]
    b = f'<rect x="10" y="8" width="150" height="94" rx="8" fill="#0d1b2e"/>'
    b += f'<rect x="30" y="{band[0]}" width="110" height="{band[1]-band[0]}" fill="#4fd1ff" opacity="{band[2]}"/>'
    if sound == "z":
        b += f'<rect x="30" y="88" width="110" height="8" fill="#ffd166"/>'
    return svg("0 0 170 110", b)
