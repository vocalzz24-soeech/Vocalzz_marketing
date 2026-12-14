"""Builds the Vocalzz online programme practice handbook (SAMPLE) as HTML, then PDF via Playwright.
Run:  python3 build_handbook.py   -> handbook-sample.html + handbook-sample.pdf
All pictures are drawn diagrams (SVG). No photos, no faces (owner, 14 Dec 2026).
"""
import base64, pathlib, subprocess

HERE = pathlib.Path(__file__).parent
LOGO = base64.b64encode((HERE / "../../../brand/vocalzz-logo-full.png").resolve().read_bytes()).decode()

BLUE, GREY, INK = "#2f8fdc", "#5f636b", "#1f2430"
BLOCK = {"A": ("#2f8fdc", "#e8f3fc", "Stammering"), "B": ("#8a5cd1", "#f1ebfb", "Voice"),
         "C": ("#e07a2f", "#fdf0e6", "Clear Sounds (Misarticulation)")}
RED, GREEN, AIR = "#e0464a", "#2fa36b", "#2f8fdc"
SKIN, SKIN2, TONGUE, LIP = "#f7dccf", "#fff4ee", "#ee8f9a", "#e39a9a"

# ---------------------------------------------------------------- diagrams
DEFS = f"""<defs>
<marker id="arA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M0,0 L10,5 L0,10 z" fill="{AIR}"/></marker>
<marker id="arG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M0,0 L10,5 L0,10 z" fill="{GREY}"/></marker></defs>"""


def tongue_path(tx, ty, dy, front_x=64):
    return (f"M{front_x},212 C{front_x},182 {tx-8},{ty+18} {tx},{ty} "
            f"C{tx+14},{ty-6} 110,{dy} 160,{dy} C205,{dy} 232,{dy+20} 236,{dy+62} L236,236 L{front_x},236 Z")


def mouth(tip=(66, 142), dorsum=112, jaw_open=0, air=None, tension=False, blocked=False, labels=(), contact=None,
          tip_between=False):
    """Side view of the mouth, facing left. Returns SVG string."""
    o = jaw_open
    s = [f'<svg viewBox="0 0 300 240" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    # upper tissue + nasal space
    s.append(f'<path d="M52,30 L240,30 L240,124 L226,124 C228,106 222,92 205,86 C165,76 105,84 82,97 '
             f'C76,93 70,94 62,99 L52,99 Z" fill="{SKIN}"/>')
    s.append(f'<path d="M78,70 C120,55 190,55 228,68 L228,78 C190,70 120,70 84,83 Z" fill="{SKIN2}"/>')
    s.append('<text x="150" y="52" font-size="9" text-anchor="middle" fill="#b08878">nose</text>')
    # palate line
    s.append('<path d="M62,99 C70,94 76,93 82,97 C105,84 165,76 205,86 C222,92 228,108 224,124" '
             'fill="none" stroke="#d9a58f" stroke-width="5" stroke-linecap="round"/>')
    # throat back wall
    s.append(f'<rect x="250" y="30" width="45" height="206" fill="{SKIN}"/>')
    # lower jaw / chin
    s.append(f'<path d="M22,{150+o} Q30,{205+o} 64,236 L64,{156+o} L52,{156+o} Z" fill="{SKIN}"/>')
    # tongue
    if tip_between:
        tp = (f"M64,212 C60,170 34,{140} 32,{128} C32,{118} 60,{118} 90,{dorsum+2} "
              f"C110,{dorsum} 140,{dorsum} 160,{dorsum} C205,{dorsum} 232,{dorsum+20} 236,{dorsum+62} L236,236 L64,236 Z")
    else:
        tp = tongue_path(tip[0], tip[1] + o / 3, dorsum)
    lips = (f'<path d="M18,97 Q30,88 52,92 L53,113 Q36,116 22,109 Z" fill="{LIP}"/>'
            f'<path d="M22,{139+o} Q36,{133+o} 53,{135+o} L53,{153+o} Q32,{161+o} 20,{151+o} Z" fill="{LIP}"/>')
    if tip_between:
        s.append(lips)
    s.append(f'<path d="{tp}" fill="{TONGUE}" stroke="#d4707c" stroke-width="1.5"/>')
    # teeth and lips
    s.append('<path d="M52,96 L62,96 L62,121 Q57,127 52,121 Z" fill="#fff" stroke="#b9b9b9"/>')
    s.append(f'<path d="M52,{134+o} Q57,{128+o} 62,{134+o} L62,{156+o} L52,{156+o} Z" fill="#fff" stroke="#b9b9b9"/>')
    if not tip_between:
        s.append(lips)
    if contact:
        cx, cy, r = contact
        col = RED if tension else GREEN
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="3 2"/>')
    if tension:
        for x, y in ((96, 112), (120, 104), (144, 100)):
            s.append(f'<path d="M{x},{y} l4,-6 l4,6 l4,-6 l4,6" fill="none" stroke="{RED}" stroke-width="2"/>')
    if air:
        s.append(f'<path d="{air}" fill="none" stroke="{AIR}" stroke-width="2.6" stroke-dasharray="6 4" marker-end="url(#arA)"/>')
    if blocked:
        s.append(f'<g stroke="{RED}" stroke-width="4" stroke-linecap="round"><path d="M150,150 l16,16 M166,150 l-16,16"/></g>')
        s.append(f'<text x="158" y="182" font-size="10" text-anchor="middle" fill="{RED}" font-weight="700">air stuck</text>')
    for (x1, y1, x2, y2, t) in labels:
        anchor = "end" if x2 < x1 else "start"
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{GREY}" stroke-width="1"/>'
                 f'<circle cx="{x1}" cy="{y1}" r="2" fill="{GREY}"/>'
                 f'<text x="{x2 + (-3 if anchor=="end" else 3)}" y="{y2+3}" font-size="10" fill="{INK}" '
                 f'text-anchor="{anchor}">{t}</text>')
    s.append("</svg>")
    return "".join(s)


def iceberg():
    return f"""<svg viewBox="0 0 320 230" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="70" width="320" height="160" fill="#dcefff"/>
<path d="M0,70 Q40,62 80,70 T160,70 T240,70 T320,70" fill="none" stroke="#9ccbf2" stroke-width="2"/>
<path d="M130,70 L160,22 L190,70 Z" fill="#fff" stroke="#9fb3c8" stroke-width="2"/>
<path d="M130,70 L190,70 L260,215 L60,215 Z" fill="#eef6ff" stroke="#9fb3c8" stroke-width="2"/>
<text x="8" y="22" font-size="11" fill="{INK}" font-weight="700">What people SEE</text>
<text x="8" y="36" font-size="10" fill="{GREY}">repeating, stretching,</text>
<text x="8" y="48" font-size="10" fill="{GREY}">getting stuck, blinking</text>
<text x="160" y="105" font-size="11" fill="{INK}" font-weight="700" text-anchor="middle">What you FEEL (hidden)</text>
<text x="160" y="125" font-size="10" fill="{GREY}" text-anchor="middle">fear of certain words · shame</text>
<text x="160" y="141" font-size="10" fill="{GREY}" text-anchor="middle">switching words · avoiding calls</text>
<text x="160" y="157" font-size="10" fill="{GREY}" text-anchor="middle">staying quiet in class or meetings</text>
<text x="160" y="173" font-size="10" fill="{GREY}" text-anchor="middle">worry before interviews</text>
</svg>"""


def vocal_folds(tight):
    """Top view of the vocal folds."""
    w = 5 if tight else 11
    spread = 10 if tight else 14
    col = "#b06fd6" if tight else "#8a5cd1"
    label = "pulled thin and tight" if tight else "relaxed and fuller"
    return f"""<svg viewBox="0 0 200 190" xmlns="http://www.w3.org/2000/svg">
<ellipse cx="100" cy="92" rx="70" ry="78" fill="#f6dfe5" stroke="#d9b1bd" stroke-width="2"/>
<path d="M100,{30 if tight else 40} L{100-spread},150" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>
<path d="M100,{30 if tight else 40} L{100+spread},150" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>
<text x="100" y="22" font-size="10" text-anchor="middle" fill="{GREY}">front (Adam's apple side)</text>
<text x="100" y="185" font-size="11" text-anchor="middle" fill="{INK}" font-weight="700">{label}</text>
</svg>"""


def chest_hum():
    return f"""<svg viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
<path d="M80,20 L80,45 Q40,50 30,80 L22,190 L198,190 L190,80 Q180,50 140,45 L140,20" fill="#f3e9fb" stroke="#b9a3d8" stroke-width="2"/>
<rect x="96" y="62" width="40" height="22" rx="10" fill="#e7c9b8" stroke="#c9a08a"/>
<text x="150" y="70" font-size="10" fill="{INK}">your hand,</text><text x="150" y="82" font-size="10" fill="{INK}">flat on chest</text>
<g fill="none" stroke="#8a5cd1" stroke-width="2"><path d="M90,100 q20,-10 40,0"/><path d="M82,115 q30,-14 58,0"/><path d="M76,130 q36,-18 70,0"/></g>
<text x="110" y="160" font-size="11" text-anchor="middle" fill="#8a5cd1" font-weight="700">feel the buzz here</text>
<text x="110" y="35" font-size="10" text-anchor="middle" fill="{GREY}">neck</text>
</svg>"""


def ladder(steps, col):
    out = ['<div class="ladder">']
    for i, (t, ex) in enumerate(steps):
        out.append(f'<div class="rung" style="margin-left:{i*14}px;border-color:{col}"><b>Step {i+1}: {t}</b><span>{ex}</span></div>')
    out.append("</div>")
    return "".join(out)


def tracker(rows, cols, col):
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = "".join("<tr>" + f"<td>{r}</td>" + "<td></td>" * (len(cols) - 1) + "</tr>" for r in rows)
    return f'<table class="trk" style="--c:{col}"><tr>{head}</tr>{body}</table>'


def panel(title, svg, caption, col):
    return f'<div class="panel"><div class="ptitle" style="background:{col}">{title}</div>{svg}<p>{caption}</p></div>'


def info(icon, title, text, col):
    return f'<div class="info" style="border-color:{col}"><div class="ic" style="background:{col}">{icon}</div><div><b>{title}</b><br>{text}</div></div>'


# ---------------------------------------------------------------- pages
pages = []
def page(block, kicker, title, body):
    col, soft, name = BLOCK[block] if block else (BLUE, "#eef4fa", "")
    tag = f'<div class="blocktag" style="background:{col}">Block {block} · {name}</div>' if block else ""
    pages.append(f'''<section class="page" style="--c:{col};--soft:{soft}">
<header>{tag}<div class="kicker">{kicker}</div><h1>{title}</h1></header>
<div class="body">{body}</div>
<footer><span>SAMPLE DRAFT · General practice guide, not a diagnosis or a replacement for therapy · To be checked by Dr. Tanu Garg</span><span class="pn"></span></footer>
</section>''')


# 1 Cover
pages.append(f'''<section class="page cover">
<img class="logo" src="data:image/png;base64,{LOGO}">
<div class="ctitle">Speak With Ease</div>
<div class="csub">Practice Handbook · Online Programme</div>
<div class="cname">(programme name to be decided)</div>
<div class="cblocks">
<div style="background:{BLOCK['A'][0]}"><b>A</b> Stammering</div>
<div style="background:{BLOCK['B'][0]}"><b>B</b> Voice</div>
<div style="background:{BLOCK['C'][0]}"><b>C</b> Clear Sounds</div></div>
<p class="cnote">Week-by-week practice with pictures, steps and practice lines.<br>English, with Hindi practice words.</p>
<div class="draft">SAMPLE · NOT FOR CLIENTS YET</div>
<p class="cfoot">Vocalzz Speech &amp; Audio · Sector 137, Noida · WhatsApp +91 99106 71188 · vocalzz.com</p>
</section>''')

# 2 How to use + contents
page(None, "Start here", "How to use this handbook", f'''
<div class="two">
<div>
{info("1", "One small part each week", "Your therapist shares the pages for the week after your session. Don't jump ahead.", BLUE)}
{info("2", "Little and often", "10 minutes, 2 times a day works better than 1 hour once a week.", BLUE)}
{info("3", "Tick the tracker", "Each activity has a tracker. Bring it to your next session.", BLUE)}
{info("4", "Every person is different", "Progress is different for everyone. Practise gently; never force or strain.", BLUE)}
{info("!", "Stop and tell us", "If anything hurts, feels wrong or makes you very anxious, stop and message your therapist.", RED)}
</div>
<div class="toc">
<h3 style="color:{BLOCK['A'][0]}">Block A · Stammering</h3>
<ol><li class="s">What stammering is and why it happens</li><li>Breathing and easy voice start</li><li class="s">Light contact (lips and tongue)</li>
<li>Slower speech, stretching and pausing</li><li>Your feared sounds and words</li><li>Getting out of a block</li><li>Facing the fear, stopping word-switching</li>
<li>Thoughts and feelings</li><li>Phone calls</li><li>Interviews</li><li>Group discussions and presentations</li><li>Keeping your progress going</li></ol>
<h3 style="color:{BLOCK['B'][0]}">Block B · Voice</h3>
<ol><li>How your voice works</li><li>Voice care habits</li><li class="s">Voice that stays high-pitched</li><li>Weak, tired or hoarse voice</li><li>Too loud / too soft</li><li>Voice for interviews and calls</li></ol>
<h3 style="color:{BLOCK['C'][0]}">Block C · Clear Sounds</h3>
<ol><li>How sounds are made</li><li class="s">S sound</li><li>Z, SH, CH, J</li><li>R and L</li><li>T, D and त द ट ड</li><li>TH, F, V, W</li><li>K and G</li><li>Using new sounds in real talk</li></ol>
<p class="small">✦ = sample page in this draft</p>
</div></div>''')

# 3 Block A week 1 p1
page("A", "Week 1 · Part 1", "What is stammering?", f'''
<p class="lead">Stammering (also called stuttering, or <span class="hi">हकलाना</span>) is when the flow of speech gets interrupted. You know exactly what you want to say, but the words don't come out smoothly.</p>
<div class="three">
<div class="card"><div class="bubble">"I w-w-w-want a ticket"</div><b>1. Repeating</b><p>A sound, syllable or word comes again and again.</p></div>
<div class="card"><div class="bubble">"Sssssunday works"</div><b>2. Stretching</b><p>A sound gets stretched out longer than normal.</p></div>
<div class="card"><div class="bubble">"My name is … … Rahul"</div><b>3. Getting stuck (block)</b><p>No sound comes. The lips, tongue or throat feel locked.</p></div>
</div>
<h3>Extra things many people notice</h3>
<div class="chips"><span>Eye blinking</span><span>Head or jaw jerks</span><span>Tight face or neck</span><span>Looking away</span><span>Saying "umm" to start</span><span>Swapping a hard word for an easy one</span><span>Avoiding calls or speaking up</span></div>
<p>These are not your fault. They are things the body learns while trying to push words out. We will work on them slowly.</p>
<div class="two"><div>{iceberg()}</div><div>
<h3>The iceberg</h3><p>The part people see is small. The bigger part is under the water: fear, avoiding, staying quiet. This programme works on <b>both</b> parts: how you speak, and how you feel about speaking.</p></div></div>
''')

# 4 Block A week 1 p2
page("A", "Week 1 · Part 2", "Why does it happen?", f'''
<div class="two"><div>
<h3>What we know</h3>
<ul class="ticks">
<li>Speech needs breathing, voice, tongue and lips to work together with exact timing. In people who stammer, the brain's timing for this can work a little differently.</li>
<li>It often runs in families.</li>
<li>It usually starts in childhood. Many children grow out of it; for some it stays into adult life.</li>
<li>About 1 in 100 adults stammer, more men than women.</li>
<li>Stress, hurry or important moments (like interviews) can make it more noticeable, but they are not the cause.</li>
</ul></div>
<div><h3>Myths vs facts</h3>
<table class="myth"><tr><th>Myth</th><th>Fact</th></tr>
<tr><td>People stammer because they are nervous.</td><td>Nervousness can make it worse, but it is not the cause.</td></tr>
<tr><td>It is caused by bad parenting or a shock.</td><td>No. Parents do not cause stammering.</td></tr>
<tr><td>People who stammer are less intelligent.</td><td>No link at all with intelligence.</td></tr>
<tr><td>"Just take a deep breath and relax."</td><td>Advice like this rarely helps. Learning specific techniques does.</td></tr>
<tr><td>There is a medicine that cures it.</td><td>There is no medicine or quick cure. Practice-based therapy can help many people speak with more ease.</td></tr>
</table></div></div>
{info("★", "What this programme aims for", "Not \"perfect\" speech, but <b>easier, more confident speech</b>, and less fear in the situations that matter to you (interviews, calls, meetings).", BLOCK['A'][0])}
''')

# 5 Block A week 1 activity
page("A", "Week 1 · Activity", "My speech diary", f'''
<div class="two"><div>
<h3>What to do</h3>
<ol class="steps"><li>Each evening, think of 3 times you spoke today.</li><li>Write where it was (call, class, shop, friends).</li>
<li>Give it a score: 1 = very easy, 10 = very hard.</li><li>Write one thing you noticed (a word you swapped, a block, a situation you avoided).</li></ol>
</div><div>
<div class="facts"><div><b>⏱ Time</b>5 minutes, once a day</div><div><b>📅 How long</b>All 7 days of week 1</div><div><b>💭 How it should feel</b>Just noticing. No need to fix anything yet.</div></div>
</div></div>
<p class="lead">Why? Before changing anything, we need to know <b>when</b> and <b>where</b> speaking feels hard for you. Your diary shapes your next sessions.</p>
{tracker(["Day 1","Day 2","Day 3","Day 4","Day 5","Day 6","Day 7"], ["Day","Where I spoke","Score (1–10)","What I noticed"], BLOCK['A'][0])}
''')

# 6 Block A week 3 light contact
A = BLOCK["A"][0]
p1 = mouth(tip=(66, 142), dorsum=132, labels=((120, 150, 150, 200, "Tongue resting low"),))
p2 = mouth(tip=(79, 99), dorsum=104, tension=True, blocked=True, contact=(80, 99, 9),
           labels=((80, 96, 110, 40, "Pressed HARD"),))
p3 = mouth(tip=(79, 100), dorsum=128, contact=(80, 99, 6),
           air="M243,226 L243,160 C243,124 205,114 150,114 C112,114 96,112 86,113 C74,116 62,124 14,124",
           labels=((80, 96, 110, 40, "Light touch on gum ridge"),))
page("A", "Week 3 · Sample", "Light contact: T and D sounds", f'''
<p class="lead">You want to say <b>"Today"</b>. In a block, the tongue presses so hard behind the top teeth that the air stops. Light contact teaches the tongue to touch <b>gently</b>, so the air keeps moving.</p>
<div class="three">
{panel("Before you speak", p1, "Tongue relaxed, low in the mouth.", GREY)}
{panel("✗ In a block", p2, "Tongue squeezes the gum ridge. Air is stuck. Jaw and neck tighten.", RED)}
{panel("✓ Light contact", p3, "Tongue tip touches lightly, like a feather, and lets go quickly. Air keeps flowing.", GREEN)}
</div>
<div class="two"><div><h3>How to do it</h3>
<ol class="steps"><li>Sit relaxed. Breathe in gently through your nose.</li><li>Start a soft flow of air out.</li>
<li>Let the tongue tip <b>touch</b> the bumpy ridge behind your top teeth very lightly. No press.</li>
<li>Let go straight away and glide into the vowel: "t…oday".</li><li>Go slowly at first. Speed comes later.</li></ol>
<p class="small">Hindi त and द are touched lightly on the back of the top teeth; ट and ड a little further back on the roof. Same idea: <b>light, short touch</b>.</p>
</div><div>
<div class="facts"><div><b>💭 How it should feel</b>Soft and loose. A "tap", not a "push". No squeeze in the throat.</div>
<div><b>⏱ Time</b>10 minutes, 2 times a day</div><div><b>🔁 Repeat</b>Each word 5 times, then each line 3 times</div></div>
</div></div>
{ladder([("Words", "today · ten · team · time · day · desk · data · doctor · दस · दिन · टाइम · डर"),
         ("Short phrases", "two days · ten times · take a turn · दो दिन"),
         ("Sentences", "Today is Tuesday. · I'd like to talk to the team."),
         ("Interview lines", "Thank you for the time today. · I did my degree in data science.")], A)}
''')

# 7 Block B high pitch
Bc = BLOCK["B"][0]
page("B", "Section 3 · Sample", "Voice that stays high-pitched", f'''
<p class="lead">During the teenage years, the voice box grows and the voice usually gets deeper. Sometimes the voice <b>stays high</b> out of habit, even though the voice box has grown. This is common, and therapy often helps.</p>
{info("!", "First: see an ENT doctor", "Before starting, get your voice box checked by an ENT doctor, to make sure nothing else needs treatment. Tell your therapist what they said.", RED)}
<div class="three">
{panel("Habit high voice", vocal_folds(True), "Folds are held long, thin and tight, so they vibrate fast: high pitch.", "#b06fd6")}
{panel("Natural adult voice", vocal_folds(False), "Folds relax and vibrate fuller: a deeper, natural pitch.", Bc)}
{panel("Find your chest voice", chest_hum(), "When your natural voice comes, you feel a buzz in your chest.", Bc)}
</div>
<div class="two"><div><h3>Gentle practice</h3>
<ol class="steps"><li><b>Yawn-sigh:</b> yawn, then let out a soft, low "haaa" as you breathe out. 5 times.</li>
<li><b>"Mm-hmm":</b> say "mm-hmm" like agreeing with a friend. Notice that pitch. That is close to your natural voice.</li>
<li><b>Hum and count:</b> hum "mmm", then open into "one… two… three" on the same pitch, hand on chest.</li>
<li><b>Hello line:</b> "Hello, my name is ___" / "मेरा नाम ___ है" in that chest voice.</li></ol>
</div><div>
<div class="facts"><div><b>💭 How it should feel</b>Relaxed and easy, with a buzz in the chest. Never pushed or forced down.</div>
<div><b>⏱ Time</b>5 minutes, 3 times a day</div><div><b>🛑 Stop if</b>it hurts, you cough a lot, or hoarseness lasts more than 2 weeks. Message your therapist.</div></div>
</div></div>''')

# 8 Block C S sound
Cc = BLOCK["C"][0]
s_ok = mouth(tip=(74, 110), dorsum=120, jaw_open=0, contact=(78, 102, 8),
             air="M243,226 L243,160 C243,118 205,106 150,106 C108,106 88,104 78,104 C66,108 60,124 14,126",
             labels=((82, 104, 120, 175, "Tip close to ridge, not touching"),))
s_lisp = mouth(tip_between=True, dorsum=124, jaw_open=6, contact=(38, 128, 9), tension=False,
               labels=((40, 134, 100, 200, "Tongue tip between the teeth"),))
page("C", "Section 2 · Sample", "The S sound", f'''
<p class="lead">You want to say <b>"Sir"</b>, but it comes out like <b>"Thir"</b> or sounds slushy. The S sound needs a thin stream of air over the tongue tip, with the tongue <b>behind</b> the teeth.</p>
<div class="two">
{panel("✗ What often happens: tongue pokes between teeth", s_lisp, 'Air comes out flat: "Sir" sounds like "Thir". (If the air leaks out of the sides and sounds slushy, your therapist will show you a different fix.)', RED)}
{panel("✓ What should happen", s_ok, "Teeth almost closed. Tongue tip just behind the top teeth, not touching. Sides of the tongue touch the upper side teeth. Thin air flows over the middle.", GREEN)}
</div>
<div class="two"><div><h3>How to do it</h3>
<ol class="steps"><li>Smile a little and bring your teeth <b>almost together</b>.</li><li>Put the tongue tip just behind the top front teeth, without touching.</li>
<li>Press the sides of the tongue against your upper side teeth.</li><li>Blow a thin, steady stream: "sssss", like air leaking from a tyre.</li>
<li>Check in a mirror: you should <b>not</b> see your tongue.</li></ol>
</div><div><div class="facts">
<div><b>💭 How it should feel</b>Cool air on the tip of the tongue and the front teeth. Tongue sides gently "anchored".</div>
<div><b>⏱ Time</b>5–10 minutes, 2–3 times a day</div><div><b>🔁 Repeat</b>Hold "sss" for 5 seconds × 5. Then each step below 5 times.</div></div></div></div>
{ladder([("Sound alone", "sss (5 seconds)"), ("Syllables", "sa · se · si · so · su"),
         ("Words", "sir · seven · sorry · basket · lesson · yes · class · सात · साल · बस · दस"),
         ("Sentences", "Yes sir, I am ready to start. · I studied science in class seven.")], Cc)}
''')

CSS = (HERE / "fonts/deva.css").read_text() + f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; font-family: Inter, 'Noto Sans Devanagari', sans-serif; color:{INK}; font-size: 10.5pt; line-height: 1.42; counter-reset: pg; }}
.page {{ width:210mm; height:297mm; padding:14mm 14mm 16mm; position:relative; page-break-after:always; overflow:hidden; counter-increment: pg; }}
.page::before {{ content:""; position:absolute; left:0; top:0; width:100%; height:6mm; background:var(--c); }}
header {{ margin-top:2mm; margin-bottom:4mm; }}
.blocktag {{ display:inline-block; color:#fff; font-size:8.5pt; font-weight:700; padding:2px 10px; border-radius:20px; }}
.kicker {{ color:var(--c); font-weight:700; text-transform:uppercase; letter-spacing:.06em; font-size:9pt; margin-top:6px; }}
h1 {{ margin:2px 0 0; font-size:23pt; line-height:1.1; }}
h3 {{ margin:10px 0 4px; font-size:12pt; color:var(--c); }}
p {{ margin:4px 0 6px; }}
.lead {{ font-size:11.5pt; background:var(--soft); padding:8px 12px; border-radius:10px; }}
.hi {{ font-weight:700; }}
.two {{ display:grid; grid-template-columns:1fr 1fr; gap:10px; align-items:start; }}
.three {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:8px; margin:6px 0; }}
.panel {{ border:1px solid #e2e5ea; border-radius:10px; overflow:hidden; background:#fff; }}
.panel svg {{ width:100%; display:block; background:#fbfbfc; }}
.panel p {{ font-size:9pt; padding:0 8px 6px; margin:4px 0 0; }}
.ptitle {{ color:#fff; font-weight:700; font-size:9.5pt; padding:4px 8px; }}
.card {{ background:var(--soft); border-radius:10px; padding:8px; font-size:9.5pt; }}
.card p {{ margin:2px 0 0; }}
.bubble {{ background:#fff; border-radius:12px; padding:6px 8px; margin-bottom:6px; font-style:italic; position:relative; border:1px solid #d6dbe2; }}
.chips span {{ display:inline-block; background:#fff; border:1px solid var(--c); color:var(--c); border-radius:20px; padding:2px 9px; margin:2px; font-size:9pt; }}
.info {{ display:flex; gap:9px; align-items:flex-start; border:1.5px solid; border-radius:10px; padding:7px 9px; margin:6px 0; font-size:9.8pt; }}
.ic {{ color:#fff; font-weight:800; border-radius:50%; min-width:22px; height:22px; display:flex; align-items:center; justify-content:center; font-size:10pt; }}
.toc {{ background:#f6f8fb; border-radius:12px; padding:4px 12px 8px; font-size:9.5pt; }}
.toc h3 {{ margin-top:8px; }} .toc ol {{ margin:0; padding-left:18px; }} .toc li.s::after {{ content:"  ✦"; color:#e0a400; }}
.small {{ font-size:8.8pt; color:{GREY}; }}
ul.ticks {{ padding-left:18px; margin:0; }} ul.ticks li {{ margin-bottom:4px; }}
table.myth {{ border-collapse:collapse; width:100%; font-size:9pt; }}
table.myth th {{ background:var(--c); color:#fff; text-align:left; padding:4px 6px; }}
table.myth td {{ border-bottom:1px solid #e3e6eb; padding:4px 6px; vertical-align:top; }}
table.myth td:first-child {{ color:{RED}; }} table.myth td:last-child {{ color:#1f7a4f; }}
ol.steps {{ padding-left:18px; margin:2px 0; }} ol.steps li {{ margin-bottom:3px; }}
.facts {{ display:grid; gap:6px; }}
.facts div {{ background:var(--soft); border-radius:10px; padding:6px 10px; font-size:9.6pt; }}
.facts b {{ display:block; color:var(--c); }}
.ladder {{ margin-top:6px; }}
.rung {{ border-left:5px solid; background:#fafafa; border-radius:6px; padding:4px 10px; margin:4px 0; font-size:9.6pt; }}
.rung b {{ margin-right:8px; }}
table.trk {{ width:100%; border-collapse:collapse; margin-top:8px; }}
table.trk th {{ background:var(--c); color:#fff; padding:6px; font-size:9.5pt; text-align:left; }}
table.trk td {{ border:1px solid #dfe3e8; height:15mm; padding:4px 6px; }}
table.trk td:first-child {{ width:18mm; font-weight:700; }}
footer {{ position:absolute; bottom:6mm; left:14mm; right:14mm; display:flex; justify-content:space-between; font-size:7.5pt; color:#8a8f98; border-top:1px solid #e5e7eb; padding-top:3px; }}
.pn::after {{ content: counter(pg); }}
.cover {{ text-align:center; padding-top:30mm; background:linear-gradient(180deg,#fff 0%,#eef6fd 100%); }}
.cover .logo {{ width:55mm; }}
.ctitle {{ font-size:40pt; font-weight:800; margin-top:14mm; color:{INK}; }}
.csub {{ font-size:15pt; color:{BLUE}; font-weight:600; }}
.cname {{ font-size:10pt; color:{GREY}; margin-top:3px; }}
.cblocks {{ display:flex; gap:8px; justify-content:center; margin-top:14mm; }}
.cblocks div {{ color:#fff; padding:10px 16px; border-radius:12px; font-size:12pt; }}
.cblocks b {{ font-size:16pt; margin-right:4px; }}
.cnote {{ margin-top:12mm; font-size:11.5pt; color:{GREY}; }}
.draft {{ display:inline-block; margin-top:10mm; border:2px dashed {RED}; color:{RED}; font-weight:800; padding:6px 14px; border-radius:8px; letter-spacing:.05em; }}
.cfoot {{ position:absolute; bottom:12mm; left:0; right:0; font-size:9pt; color:{GREY}; }}
"""

html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Vocalzz Practice Handbook (sample)</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
out_html = HERE / "handbook-sample.html"
out_html.write_text(html, encoding="utf-8")

js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://{out_html}'); await p.evaluate(() => document.fonts.ready);
  await p.pdf({{ path: '{HERE / "handbook-sample.pdf"}', format: 'A4', printBackground: true, preferCSSPageSize: true }});
  await b.close();
}})();"""
subprocess.run(["node", "-e", js], check=True, cwd="/tmp")
print("done")
