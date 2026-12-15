"""Stammering, English edition (15 Dec 2026): the full Handbook and the Practice Book.
Run: NODE_PATH=$(npm root -g) python3 build_stam_en.py
 -> books/stammering-en-handbook.pdf, books/stammering-en-practice-book.pdf
Style: approved Sample 2 (blue & white, logo + watermark on every page, diagrams only, no faces).
General guidance, not personal therapy. Dr. Tanu must check before any client gets it.
"""
import pathlib, subprocess, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from book_art import *                      # noqa
from stam_en_content import WEEKS          # noqa

OUT = HERE / "books"
OUT.mkdir(exist_ok=True)
CSS0 = (HERE / "fonts/deva.css").read_text()
_s2 = (HERE / "build_sample2.py").read_text()
CSS_S2 = _s2[_s2.index('CSS = (HERE / "fonts/deva.css").read_text() + f"""') + 51:_s2.index('"""\n\nhtml = f')]
CSS_S2 = CSS_S2.replace("{{", "{").replace("}}", "}")
for k, v in (("{INK}", INK), ("{BLUE}", BLUE), ("{DARK}", DARK), ("{SOFT}", SOFT), ("{RED}", RED), ("{GREEN}", GREEN), ("{GREY}", GREY)):
    CSS_S2 = CSS_S2.replace(k, v)

LICENCE = "Licensed to: ____________________ · Do not share"
DISC = "General practice guide, not a replacement for therapy"


def shell(inner, pno, tag, week=None, cls=""):
    wk = f'<span class="langtag wk">Week {week}</span>' if week else ""
    return f'''<section class="page {cls}">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<div class="wmtext">VOCALZZ SPEECH &amp; AUDIO · VOCALZZ SPEECH &amp; AUDIO</div>
<div class="topbar"><img src="data:image/png;base64,{LOGO}"><span>{wk}<span class="langtag">{tag}</span></span></div>
{inner}
<footer><span>© Vocalzz Speech &amp; Audio · {LICENCE}</span><span>{DISC} · {pno}</span></footer></section>'''


# ================================================================= HANDBOOK
TAG = "Stammering · English"


def cover(title, sub, note):
    return f'''<section class="page cover">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<img class="clogo" src="data:image/png;base64,{LOGO}">
<div class="ctitle">{title}</div>
<div class="csub">{sub}</div>
<div class="clangs"><span>Stammering</span><span>English</span></div>
<div class="cname">Name: ______________________________</div>
<p class="cnote">{note}</p>
<div class="draft">DRAFT · TO BE CHECKED BY THE THERAPIST BEFORE USE</div>
<p class="cfoot">Vocalzz Speech &amp; Audio · Sector 137, Noida · WhatsApp +91 99106 71188 · vocalzz.com<br>{LICENCE}</p></section>'''


def welcome():
    tiles = [("📅", "One week at a time", "Your therapist shares the pages for each week. Don't skip ahead."),
             ("⏱", "15–20 minutes a day", "Short, daily practice works better than long practice once a week."),
             ("👣", "Follow the steps exactly", "Every activity has numbered steps with a picture for each."),
             ("✏️", "Fill in your Practice Book", "Write what you did each day and how easy it felt."),
             ("📷", "Send a photo every Sunday", "Photo your Practice Book page and WhatsApp it to your therapist."),
             ("❓", "Bring your questions", "Write doubts in the Practice Book and ask in your next session.")]
    t = "".join(f'<div class="tile"><div class="ti">{i}</div><b>{a}</b><p>{b}</p></div>' for i, a, b in tiles)
    return f'''<div class="kicker">Start here</div><h1>Welcome</h1>
<p class="lead">This handbook is your step-by-step guide for the next 12 weeks. It explains <b>what to practise</b>, <b>how to do it</b>, <b>how it should feel</b> and <b>for how long</b>, with a picture for every step. You can follow it on your own between sessions.</p>
<h2>How to use this handbook</h2><div class="tiles">{t}</div>
<h2>How every activity works</h2>
<div class="howpg"><div><span class="pg">Page 1 · Understand it</span><ol><li>The problem: what you want to say, and what happens</li><li>Why it happens</li><li>Wrong vs right pictures</li></ol></div>
<div><span class="pg">Page 2 · Do it</span><ol><li>5 numbered steps, each with a picture</li><li>How it should feel · how long · how many times · when to stop</li><li>Practice ladder, common mistakes, a real-life challenge</li></ol></div></div>
<div class="note warn"><b>Please read:</b> This is a general guide for people who stammer. It is not a personal treatment plan and does not replace your sessions. Every person is different, and no one can honestly promise a cure. The aim is to help you speak with <b>less effort, less fear and more confidence</b>. Stop any exercise that causes pain or a hoarse voice, and tell your therapist.</div>'''


def contents(index):
    rows = ""
    for w in WEEKS:
        acts = " · ".join(f'{a["code"]} {a["title"]}' for a in w["acts"])
        rows += f'<tr><td class="wkn">Week {w["n"]}</td><td><b>{w["title"]}</b><br><span class="sm">{acts}</span></td><td class="pn">{index[w["n"]]}</td></tr>'
    return f'<div class="kicker">Contents</div><h1>What\'s inside</h1><table class="toc">{rows}</table>'


def journey():
    phases = [("Weeks 1", "Understand", "Notice your own stammer, calmly", "#7cb8ea"),
              ("Weeks 2–4", "Learn the tools", "Easy start · light touch · slow speech · pauses", BLUE),
              ("Weeks 5–8", "Face the fear", "Hard words · blocks · avoidance · thoughts", DARK),
              ("Weeks 9–12", "Real life", "Phone · interviews · groups · keeping progress", GREEN)]
    ph = "".join(f'<div class="phase" style="border-color:{c}"><div class="pw" style="background:{c}">{a}</div><b>{b}</b><p>{d}</p></div>' for a, b, d, c in phases)
    return f'''<div class="kicker">Your plan</div><h1>Your 3-month journey</h1>
<div class="phases">{ph}</div>
<h2>Your programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, 30 minutes each, within 3 months</span></div>
<div><b>12</b><span>weeks of handbook pages, shared week by week</span></div>
<div><b>1</b><span>Practice Book to log your daily practice and progress</span></div>
<div><b>3–4</b><span>follow-up calls for doubts, up to one a month, for 6 months</span></div></div>
<h2>Your daily practice (15–20 minutes)</h2><div class="daily">
<div><span class="dm">5 min</span><b>Warm-up</b><p>Smooth speech at practice speed on a few sentences (from Week 2 onwards)</p></div>
<div><span class="dm">10 min</span><b>This week's skill</b><p>Follow the steps on this week's activity pages</p></div>
<div><span class="dm">5 min</span><b>Real life</b><p>Do the real-life challenge, then write it in your Practice Book</p></div></div>
<div class="note">💡 <b>Missed a day?</b> No problem. Just continue the next day. Steady practice matters more than perfect practice.</div>'''


def approach():
    return f'''<div class="kicker">Our approach</div><h1>How this programme works, and why</h1>
<p class="lead">This handbook is based on published research and guidance from speech therapy bodies. It combines three parts:</p>
<table class="info"><tr><th>Part</th><th>What it is</th><th>What the research says</th></tr>
<tr><td><b>1. Smooth speech</b><br><span class="sm">Weeks 2–5, then used in every week</span></td><td>A slower, smoother way of speaking (gentle starts, light touches, linked words), made natural step by step</td><td><b>Strongest evidence</b> for adults. Reviews report about half as much stammering on average, and it works online too. Results differ from person to person.</td></tr>
<tr><td><b>2. Tools for blocks</b><br><span class="sm">Week 6</span></td><td>What to do during and after a block (ease out, pause and redo)</td><td>Helps some people feel more in control. <b>Weaker evidence</b>, so your therapist decides if it suits you.</td></tr>
<tr><td><b>3. Less fear, less avoiding</b><br><span class="sm">Weeks 7–11</span></td><td>Facing feared words and situations step by step, stammering on purpose, thought work</td><td><b>Smaller studies</b> show less fear and distress. Thought work (CBT) helps worry, and works best alongside smooth speech.</td></tr></table>
<h2>Your two rating scales (use them every day)</h2>
<div class="scales"><div><b>Stammering: 1 to 9</b><div class="sc">{''.join(f'<i style="background:{c}">{n}</i>' for n, c in zip(range(1, 10), ("#21a366","#4fb27a","#8cc56a","#c9d14f","#f5c33b","#f59e0b","#ef7a3b","#e65a3f","#e0464a")))}</div><p>1 = no stammering · 9 = extremely severe stammering</p></div>
<div><b>Naturalness: 1 to 9</b><div class="sc">{''.join(f'<i style="background:{c}">{n}</i>' for n, c in zip(range(1, 10), ("#21a366","#4fb27a","#8cc56a","#c9d14f","#f5c33b","#f59e0b","#ef7a3b","#e65a3f","#e0464a")))}</div><p>1 = sounds completely natural · 9 = very unnatural</p></div></div>
<p class="sm2">These scales are similar to the ones used in the <b>Camperdown Program</b>, a well-studied adult programme. Rate yourself after practice and after real-life situations. Your therapist will help you match your ratings to theirs.</p>
<h2>Your goals are yours</h2><div class="note">Some people want to speak more smoothly. Some want to feel less fear. Some want to say everything they want to say, even if they stammer. <b>All of these are good goals.</b> Stammering is not a weakness, and you don't have to “sound perfect” to be a good speaker.</div>'''


def info_pages():
    p1 = f'''<div class="kicker">Week 1 · Understand</div><h1>What is stammering?</h1>
<p class="lead">Stammering (also called <b>stuttering</b>, or <b>haklana</b>) is when the flow of speech gets interrupted. You know exactly what you want to say, but the words don't come out smoothly. There are 3 main kinds:</p>
{stam_types()}
<h2>Other things you may notice</h2><div class="ticks">{"".join(f"<span>• {x}</span>" for x in ("Eye blinking or closing", "Head or jaw jerks", "Tapping a foot or hand", "Fillers: “umm”, “actually”", "Switching to another word", "Looking away", "Running out of breath", "Going red or feeling hot"))}</div>
<h2>Good to know</h2><ul class="facts2">
<li>About <b>1 in 100 adults</b> stammer. You are far from alone. Some hide it so well that others never notice (this is called <b>covert</b> or interiorised stammering).</li>
<li>It often <b>changes day to day</b>: worse when stressed, tired or rushed; easier when relaxed.</li>
<li>Many people who stammer are fluent when <b>singing</b>, reading together with someone, or talking to a pet.</li>
<li>It is <b>nobody's fault</b>: not yours, and not your parents'.</li></ul>'''
    p2 = f'''<div class="kicker">Week 1 · Understand</div><h1>The iceberg, and why it happens</h1>
<p class="lead">Stammering is like an iceberg. People see only a small part. The bigger part is <b>under the water</b>: what you feel, think and do to hide it. This programme works on <b>both parts</b>.</p>
<div class="ice">{iceberg()}</div>
<h2>Why does it happen?</h2><table class="info">
<tr><td><b>The brain's wiring</b></td><td>Brain scans show small differences in the connections between speech areas, mostly on the left side of the brain. This affects the timing of speech movements. It is <b>not</b> about intelligence.</td></tr>
<tr><td><b>Genes play a big part</b></td><td>It often runs in families. Twin studies suggest genes explain roughly half or more of the risk, and scientists have found some of the genes involved.</td></tr>
<tr><td><b>It usually starts in childhood</b></td><td>Most often between ages 2 and 5 (on average, before age 3). Most children grow out of it; for some it continues into adult life.</td></tr>
<tr><td><b>Stress makes it worse, but doesn't cause it</b></td><td>Nerves, hurry and pressure can make it worse on the day. They are not the root cause.</td></tr>
<tr><td><b>Habits build up over time</b></td><td>Pushing, hiding and avoiding are learned over years. These can be changed with practice.</td></tr></table>'''
    myths = [("People stammer because they are nervous.", "Nerves can make it worse, but they are not the cause."),
             ("Stammering means you are not smart.", "Stammering has nothing to do with intelligence."),
             ("It's caused by bad parenting or a shock.", "It is not caused by parents. It is linked to how the brain times speech."),
             ("You need to learn to breathe properly / take a deep breath.", "Breathing is not the cause. Calm breathing may help some people relax, but it does not remove a stammer."),
             ("You can't do jobs that need talking.", "People who stammer work as doctors, teachers, engineers, managers and more."),
             ("There's a medicine or quick cure.", "No medicine or quick fix is proven. Speech therapy, including online therapy, helps many adults.")]
    rows = "".join(f'<tr><td class="myth">✗ {m}</td><td class="fact">✓ {f}</td></tr>' for m, f in myths)
    p3 = f'''<div class="kicker">Week 1 · Understand</div><h1>Myths and facts</h1>
<table class="mf"><tr><th>Myth</th><th>Fact</th></tr>{rows}</table>
<h2>What this programme can and can't do</h2><div class="cando">
<div class="good"><b>✓ It can help you</b><ul><li>speak with less effort and tension</li><li>get out of blocks faster</li><li>feel less fear before speaking</li><li>stop avoiding words and situations</li><li>feel more confident in calls and interviews</li></ul></div>
<div class="bad"><b>✗ No one can honestly promise</b><ul><li>a complete cure</li><li>that you will never stammer again</li><li>results in a fixed time</li></ul><p>Every person is different. Progress depends a lot on <b>regular practice</b>.</p></div></div>'''
    return [p1, p2, p3]


def week_intro(w, pages):
    acts = "".join(f'<div class="actchip"><b>{a["code"]}</b> {a["title"]} <span>p. {pages[a["code"]]}</span></div>' for a in w["acts"])
    plan = "".join(f'<tr><td class="d">{d}</td><td>{t}</td><td class="m">{m} min</td></tr>' for d, t, m in w["plan"])
    ready = "".join(f'<li>☐ {r}</li>' for r in w["ready"])
    return f'''<div class="kicker">Week {w["n"]} of 12</div><h1>{w["title"]}</h1>
<div class="goal"><span>This week's goal</span>{w["goal"]}</div>
<p class="lead">{w["why"]}</p>
<h2>This week you will practise</h2><div class="acts">{acts}</div>
<h2>Your 7-day plan</h2><table class="plan"><tr><th>Day</th><th>What to do</th><th>Time</th></tr>{plan}</table>
<h2>You're ready for next week when…</h2><ul class="ready">{ready}</ul>
<div class="note">✏️ Every day, write what you did in your <b>Practice Book, Week {w["n"]}</b>. On Day 7, take a photo and WhatsApp it to your therapist.</div>'''


def act_p1(w, a):
    extra = a.get("extra", "")
    return f'''<div class="kicker">Week {w["n"]} · Activity {a["code"]}</div><h1>{a["title"]}</h1>
<div class="want">{a["want"]}<div class="why">{a["why"]}</div></div>
<h2>Look at the pictures</h2>
<div class="pair"><div class="pic bad"><div class="badge" style="background:{RED}">✗ {a["wrong"]}</div>{a["pic_wrong"]}<p>{a["cap_wrong"]}</p></div>
<div class="pic good"><div class="badge" style="background:{GREEN}">✓ {a["right"]}</div>{a["pic_right"]}<p>{a["cap_right"]}</p></div></div>
{extra}'''


def act_p2(w, a):
    steps = "".join(f'<div class="step"><div class="num">{i+1}</div><div class="spic">{p}</div><div class="stxt">{s}</div></div>'
                    for i, (s, p) in enumerate(a["steps"]))
    lad = "".join(f'<div class="rung" style="margin-left:{i*4}mm"><span class="rn">{i+1}</span><b>{x}</b> {y}</div>' for i, (x, y) in enumerate(a["ladder"]))
    mis = "".join(f'<div class="mis"><span class="mx">✗ {m}</span><span class="mf2">✓ {f}</span></div>' for m, f in a["mistakes"])
    return f'''<div class="kicker">Week {w["n"]} · Activity {a["code"]} · {a["title"]}</div>
<h2 class="first">Do it: step by step</h2><div class="steps">{steps}</div>
<div class="facts"><div><b>💭 How it should feel</b>{a["feel"]}</div><div><b>⏱ How long</b>{a["time"]}</div>
<div><b>🔁 How many times</b>{a["rep"]}</div><div class="stop"><b>✋ Stop if</b>{a["stop"]}</div></div>
<div class="two"><div><h2>Practice ladder: easy → hard</h2>{lad}</div><div><h2>Common mistakes</h2>{mis}</div></div>
<div class="chal"><span>🎯 Real-life challenge <em>✏️ Log it in your Practice Book, Week {w["n"]}</em></span>{a["challenge"]}</div>'''


REFS = [
 ("Brignell A, et al. (2020). A systematic review of interventions for adults who stutter. <i>Journal of Fluency Disorders</i>.", "pubmed.ncbi.nlm.nih.gov/32438123"),
 ("O'Brian S, Onslow M, et al. (2003). The Camperdown Program: outcomes of a new prolonged-speech treatment model. <i>JSLHR</i> 46(4).", "pubs.asha.org/doi/10.1044/1092-4388(2003/073)"),
 ("Camperdown Program Treatment Guide (2024), University of Technology Sydney.", "uts.edu.au"),
 ("American Speech-Language-Hearing Association (ASHA). Practice Portal: Fluency Disorders.", "asha.org/practice-portal/clinical-topics/fluency-disorders"),
 ("Yairi E, Ambrose N (2013). Epidemiology of stuttering: 21st century advances. <i>J Fluency Disord</i>.", "pubmed.ncbi.nlm.nih.gov/23773662"),
 ("Reviews of stuttering genetics and brain imaging (2017–2025), e.g. Pruett et al. 2025, <i>JSLHR</i>.", "pubs.asha.org/doi/10.1044/2025_JSLHR-25-00093"),
 ("Blomgren M (2013). Behavioral treatments for children and adults who stutter: a review. <i>Psychol Res Behav Manag</i>.", "pmc.ncbi.nlm.nih.gov/articles/PMC3682852"),
 ("Byrd CT, et al. (2017). Effects of self-disclosure on perceptions of speakers who stutter. <i>AJSLP</i>.", "pubs.asha.org (AJSLP 2017)"),
 ("Voluntary stuttering: survey of 206 adults (2016). <i>AJSLP</i>.", "pubs.asha.org/doi/full/10.1044/2016_AJSLP-15-0018"),
 ("Iverach L, Rapee RM (2014). Social anxiety disorder and stuttering: current status and future directions. <i>J Fluency Disord</i>.", "pubmed.ncbi.nlm.nih.gov/24929468"),
 ("Iverach L, et al. (2018/2021). Social anxiety in adults starting stuttering treatment; maintenance after treatment.", "pmc.ncbi.nlm.nih.gov/articles/PMC8608149"),
 ("STAMMA (British Stammering Association). Editorial guidelines and Stammering in adults leaflet.", "stamma.org"),
 ("Royal College of Speech & Language Therapists (2025). Stammering guidance and position statement.", "rcslt.org"),
]


def references():
    rows = "".join(f'<li>{t}<br><span class="sm">{u}</span></li>' for t, u in REFS)
    return f'''<div class="kicker">Sources</div><h1>Research behind this handbook</h1>
<p class="lead sm2">This handbook is general guidance based on the sources below. It does not replace your therapist's advice for you.</p><ol class="refs">{rows}</ol>'''


def back_page():
    return f'''<div class="kicker">Well done</div><h1>You've completed 12 weeks</h1>
<p class="lead">Whatever your progress looks like, you have learned real tools and faced real situations. That takes courage.</p>
<div class="prog"><div><b>✓</b><span>Keep your 10-minute daily routine (12A)</span></div><div><b>✓</b><span>Keep facing situations. Don't start avoiding again</span></div>
<div><b>✓</b><span>Use your setback plan on bad days (12B)</span></div><div><b>✓</b><span>Book your follow-up calls for doubts</span></div></div>
<h2>Need help?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (7 days a week) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">This handbook is general guidance for people who stammer. It is not a personal treatment plan and does not replace sessions with your therapist. Every person is different. If you feel very low or anxious, please talk to your therapist or a mental health professional.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. For the use of the person named on the cover only. Please do not copy or share.</p>'''


def build_handbook():
    # page plan: cover(1) welcome(2) contents(3) journey(4), then weeks
    n = 6
    index, apage, seq = {}, {}, []
    for w in WEEKS:
        index[w["n"]] = n
        seq.append(("intro", w, None)); n += 1
        if w.get("info"):
            for i in range(3):
                seq.append(("info", w, i)); n += 1
        for a in w["acts"]:
            apage[a["code"]] = n
            seq.append(("a1", w, a)); seq.append(("a2", w, a)); n += 2
    pages = [cover("Stammering Handbook", "12-week step-by-step practice guide for teens and adults",
                   "Version 2 · research-updated · Shared week by week by your therapist"),
             shell(welcome(), 2, TAG), shell(contents(index), 3, TAG), shell(journey(), 4, TAG), shell(approach(), 5, TAG)]
    infos = info_pages()
    p = 6
    for kind, w, a in seq:
        if kind == "intro":
            inner = week_intro(w, apage); cls = "intro"
        elif kind == "info":
            inner = infos[a]; cls = ""
        elif kind == "a1":
            inner = act_p1(w, a); cls = ""
        else:
            inner = act_p2(w, a); cls = ""
        pages.append(shell(inner, p, TAG, w["n"], cls)); p += 1
    pages.append(shell(references(), p, TAG)); p += 1
    pages.append(shell(back_page(), p, TAG))
    return pages


# ================================================================= PRACTICE BOOK
PTAG = "Practice Book · Stammering"
SITUATIONS = ["Saying my name", "Phone calls", "Answering in class / meetings", "Ordering food or shopping", "Talking to strangers",
              "Interviews", "Group discussions", "Presentations", "Talking to seniors / boss", "Reading aloud"]


def scale(n=11, start=0):
    return '<span class="scale">' + "".join(f"<i>{i}</i>" for i in range(start, start + n)) + "</span>"


def pb_how():
    return f'''<div class="kicker">Start here</div><h1>How to use your Practice Book</h1>
<p class="lead">This book is where you write <b>what you practised</b> and <b>how it went</b>. It helps you see your own progress, and it helps your therapist guide you.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print it</b><p>Print the pages, or write on them in a PDF app.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Every day: Daily log</b><p>2 minutes after practice: date, minutes, activities, how easy (1–5).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: Weekly check</b><p>Rate your week, write a win, a real-life try, and your questions.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo</b><p>Photo the 2 pages and WhatsApp them to <b>+91 99106 71188</b>.</p></div>
<div class="tile"><div class="ti">❓</div><b>Questions box</b><p>Write doubts as they come. Ask them in your next session.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Only you and your therapist see this. Be honest. There are no wrong answers.</p></div></div>
<h2>How to rate “How easy was it?”</h2><div class="ease">
<div><b>1</b>Very hard</div><div><b>2</b>Hard</div><div><b>3</b>Okay</div><div><b>4</b>Easy</div><div><b>5</b>Very easy</div></div>
<h2>How to rate fear or difficulty (0–10)</h2><div class="gauge">{gauge(dict(g_aim="Calm: 2", g_hard="Very scared: 9", g_scale="0 = no fear at all · 10 = the most fear I can imagine"))}</div>'''


def pb_start(title="My starting point", kicker="Before Week 1", after=False):
    rows = "".join(f'<tr><td>{s}</td><td>{scale()}</td><td class="yn">Yes · Sometimes · No</td></tr>' for s in SITUATIONS)
    extra = ("<h2>My 3 goals for this programme</h2><div class='lines'>" + "<div>1.</div><div>2.</div><div>3.</div></div>") if not after else \
        "<h2>What changed for me (in my own words)</h2><div class='lines'><div></div><div></div><div></div></div>"
    return f'''<div class="kicker">{kicker}</div><h1>{title}</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. {"Then compare it with your starting point." if after else "You'll fill in the same page again in Week 12 and compare."}</p>
<h2>How much do I fear these situations? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>Fear 0–10</th><th>Do I avoid it?</th></tr>{rows}</table>
<h2>My ratings now (1–9, see Handbook page 5)</h2><p class="sm2">Stammering: ____ &nbsp;&nbsp; Naturalness: ____ &nbsp;&nbsp; How satisfied am I with my speech? (1 = very, 9 = not at all): ____</p>
<h2>1-minute recording (reading + talking)</h2>
<table class="pt cnt"><tr><th></th><th>Repeats</th><th>Stretches</th><th>Blocks</th><th>Total</th></tr>
<tr><td>Reading 1 min</td><td></td><td></td><td></td><td></td></tr><tr><td>Talking 1 min</td><td></td><td></td><td></td><td></td></tr></table>
{extra}'''


def pb_lists():
    rows = "".join(f'<tr><td>{i}</td><td></td><td></td><td class="rag">R · A · G</td></tr>' for i in range(1, 10))
    must = "".join(f'<tr><td>{x}</td><td></td><td></td></tr>' for x in ("First name", "Surname", "City", "College / company", "Job role", "Phone number"))
    hide = "".join(f'<span>☐ {x}</span>' for x in ("Switching words", "Fillers: umm, actually, like", "Pretending to forget",
                   "Letting others speak for me", "Texting instead of calling", "Not asking questions", "Ordering food I don't want",
                   "Avoiding eye contact", "Other: __________"))
    return f'''<div class="kicker">Weeks 1, 5, 7</div><h1>My lists</h1>
<h2>My sound map: hard words (Week 5)</h2><table class="pt"><tr><th>#</th><th>Word</th><th>Tool</th><th>Colour now</th></tr>{rows}</table>
<h2>My must-say words (Week 5)</h2><table class="pt"><tr><th>Word</th><th>Mine</th><th>Tool for the first sound</th></tr>{must}</table>
<h2>My hiding habits (Week 7): tick yours</h2><div class="ticks">{hide}</div>'''


def pb_ladder():
    rows = "".join(f'<tr><td>{i}</td><td></td><td></td><td></td><td></td><td></td></tr>' for i in range(8, 0, -1))
    return f'''<div class="kicker">Weeks 7–11</div><h1>My fear ladder</h1>
<p class="lead">Write 8 speaking situations, from <b>easiest (1, bottom)</b> to <b>hardest (8, top)</b>. Do each step at least 3 times. Move up when your fear is 4 or less.</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Fear before (0–10)</th><th>Try 1</th><th>Try 2</th><th>Try 3</th></tr>{rows}</table>
<div class="note">Example: 1 Say my name to a friend · 2 Order at a counter · 3 Ask a stranger the way · 4 Ask a question in class · 5 Call a shop · 6 Speak in a group · 7 Introduce myself to a group · 8 Mock interview</div>'''


def pb_week(w):
    codes = [a["code"] for a in w["acts"]]
    head_acts = "".join(f"<th>{c}</th>" for c in codes)
    rows = "".join(f'<tr><td class="d">Day {d}</td><td></td><td></td>{"".join("<td class=box>☐</td>" for _ in codes)}<td class="e">1 2 3 4 5</td><td class="r9"></td><td class="r9"></td><td class="rl"></td></tr>' for d in range(1, 8))
    names = " · ".join(f'<b>{a["code"]}</b> {a["title"]}' for a in w["acts"])
    log = f'''<div class="kicker">Week {w["n"]} · {w["title"]}</div><h1>Daily log</h1>
<p class="lead sm2">Activities: {names}</p>
<table class="pt log"><tr><th>Day</th><th>Date</th><th>Minutes</th>{head_acts}<th>How easy? (circle)</th><th>Stammer 1–9</th><th>Natural 1–9</th><th>Real-life try today</th></tr>{rows}</table>
<div class="routine"><b>Warm-up done?</b> {"".join(f"<span>Day {d} ☐</span>" for d in range(1, 8))}</div>
<h2>Questions for my therapist</h2><div class="lines"><div></div><div></div><div></div></div>'''
    special = SPECIAL.get(w["n"], "")
    check = f'''<div class="kicker">Week {w["n"]} · {w["title"]}</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>How hard did speaking feel this week?</td><td>{scale()}</td></tr>
<tr><td>How much fear did I feel before speaking?</td><td>{scale()}</td></tr>
<tr><td>How many days did I practise?</td><td>{scale(8)}</td></tr></table>
{special}
<h2>One real situation I tried</h2><table class="pt sit"><tr><td>What I did</td><td></td></tr><tr><td>What happened</td><td></td></tr><tr><td>Next time I'll…</td><td></td></tr></table>
<h2>My win this week (big or small)</h2><div class="lines"><div></div></div>
<h2>Therapist's notes</h2><div class="tbox"></div>
<div class="photo">📷 Take a photo of this page and the daily log, and WhatsApp it to <b>+91 99106 71188</b></div>'''
    return [log, check]


SPECIAL = {
 1: '<h2>This week: my recording counts</h2><table class="pt cnt"><tr><th></th><th>Repeats</th><th>Stretches</th><th>Blocks</th></tr><tr><td>Day 2 (reading)</td><td></td><td></td><td></td></tr><tr><td>Day 3 (talking)</td><td></td><td></td><td></td></tr></table><p class="sm">Where do I get tight? ☐ Lips ☐ Tongue tip ☐ Back of tongue ☐ Throat ☐ Chest</p>',
 2: '<h2>This week: easy start check</h2><p class="sm">Can I start “apple” softly, with no click? ☐ Not yet ☐ Sometimes ☐ Yes · Shoulders still when breathing? ☐ Not yet ☐ Sometimes ☐ Yes</p>',
 3: '<h2>This week: light touch (0 = no touch, 10 = very hard)</h2><table class="pt cnt"><tr><th></th><th>P / B</th><th>T / D</th><th>K / G</th></tr><tr><td>My usual press</td><td></td><td></td><td></td></tr><tr><td>Now, with practice</td><td></td><td></td><td></td></tr></table>',
 4: '<h2>This week: my speed</h2><p class="sm">Reading speed now: ☐ Too fast ☐ Okay ☐ Slow and smooth · Pauses in real chats: ☐ Not yet ☐ Sometimes ☐ Often</p>',
 5: '<h2>This week: sound map</h2><p class="sm">Words on my map: ____ · Red ____ · Amber ____ · Green ____ · Said my name to a real person? ☐ Yes ☐ Not yet</p>',
 6: '<h2>This week: blocks</h2><p class="sm">Times I eased out of a block: ____ · Times I used pause-and-redo: ____ · Times I pushed harder: ____</p>',
 7: '<h2>This week: facing fear</h2><p class="sm">Easy stammers on purpose: ____ · Fear ladder step reached: ____ / 8 · Times I caught myself switching a word: ____</p>',
 8: '<h2>This week: thought check</h2><table class="pt sit"><tr><td>Worried thought</td><td></td></tr><tr><td>Belief before (0–10)</td><td></td></tr><tr><td>Balanced thought</td><td></td></tr><tr><td>Belief after (0–10)</td><td></td></tr></table>',
 9: '<h2>This week: calls</h2><p class="sm">Calls made: ____ · Calls answered with my name: ____ · Voice notes sent: ____ · Hardest call I made: ______________</p>',
 10: '<h2>This week: interviews</h2><p class="sm">“Tell me about yourself” smooth? ☐ Not yet ☐ Mostly ☐ Yes · Mock interviews done: ____ · Recorded and sent to therapist? ☐ Yes ☐ No</p>',
 11: '<h2>This week: groups</h2><p class="sm">Times I spoke in a group: ____ · Entry lines I used: ______________ · 2-minute talk given to: ____ people</p>',
 12: '<h2>This week: routine</h2><p class="sm">Days I did my 10-minute routine: ____ / 7 · Setback plan written? ☐ Yes ☐ Not yet · First follow-up call booked? ☐ Yes ☐ Not yet</p>',
}


def pb_end():
    rows = "".join(f'<tr><td>Call {i}</td><td></td><td></td><td></td></tr>' for i in range(1, 5))
    return f'''<div class="kicker">After Week 12</div><h1>My plan for the next 6 months</h1>
<h2>My 10-minute daily routine</h2><table class="pt sit"><tr><td>Time of day</td><td></td></tr><tr><td>2 min: breathing + easy start</td><td></td></tr>
<tr><td>3 min: light touch words</td><td></td></tr><tr><td>3 min: reading with pauses</td><td></td></tr><tr><td>2 min: today's challenge</td><td></td></tr></table>
<h2>My setback plan</h2><table class="pt sit"><tr><td>Signs I'm having a setback</td><td></td></tr><tr><td>What I'll do for 3 days</td><td></td></tr><tr><td>Who I'll tell</td><td></td></tr></table>
<h2>My follow-up calls (3–4 in 6 months, doubts only)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>My questions</th><th>What I'll try next</th></tr>{rows}</table>'''


def build_practice():
    pages = [cover("Practice Book", "Your daily log and progress record · 12 weeks",
                   "Print it, fill it in daily, and WhatsApp a photo to your therapist every week")]
    inner = [pb_how(), pb_start(), pb_lists(), pb_ladder()]
    for w in WEEKS:
        inner += pb_week(w)
    inner += [pb_start("Before vs after", "Week 12", after=True), pb_end()]
    for i, x in enumerate(inner):
        pages.append(shell(x, i + 2, PTAG))
    return pages


CSS = CSS0 + CSS_S2 + f"""
.langtag.wk {{ background:{DARK}; color:#fff; margin-right:2mm; }}
.lead {{ font-size:12.5pt; margin:1mm 0 2mm; }} .sm {{ font-size:9.5pt; color:{GREY}; }} .sm2 {{ font-size:10pt; }}
.note {{ background:{SOFT}; border:2px solid {BLUE}; border-radius:12px; padding:2.5mm 4mm; margin:2.5mm 0; font-size:11pt; }}
.note.big {{ font-size:13.5pt; line-height:1.6; }} .note.warn {{ background:#fff7e6; border-color:{AMBER}; }}
table.info, table.toc, table.plan, table.mf, table.pt {{ width:100%; border-collapse:collapse; font-size:10.5pt; margin:1mm 0; }}
table.info th, table.plan th, table.mf th, table.pt th {{ background:{BLUE}; color:#fff; padding:1.6mm 2mm; text-align:left; }}
table.info td, table.plan td, table.pt td {{ border:1.5px solid #cfe3f6; padding:1.6mm 2mm; background:#fff; vertical-align:top; }}
.pair .pic svg {{ max-height:62mm; }}
.trio, .trio2 {{ display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; }} .trio2 {{ grid-template-columns:repeat(3,1fr); }}
.trio svg, .trio2 svg {{ width:100%; max-height:42mm; display:block; background:#fff; border:2px solid #cfe3f6; border-radius:10px; }}
.flow {{ display:flex; gap:2mm; align-items:center; }} .flow div {{ background:{SOFT}; border-radius:10px; padding:2mm 3mm; font-size:10.5pt; flex:1; }}
.flow div:nth-child(even) {{ background:none; flex:0; font-size:18pt; color:{BLUE}; }}
.ticks {{ display:grid; grid-template-columns:1fr 1fr; gap:1.5mm 4mm; font-size:11pt; }} .ticks span {{ background:{SOFT}; border-radius:8px; padding:1.4mm 3mm; }}
.gauge {{ background:#fff; border:2px solid {BLUE}; border-radius:14px; padding:2mm 4mm; }} .gauge svg {{ width:100%; display:block; }}
.tcards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; }} .tcard {{ border:2px solid {BLUE}; border-radius:12px; padding:2mm; background:#fff; }}
.tname {{ font-weight:800; color:#fff; background:{BLUE}; border-radius:8px; padding:1mm 3mm; display:inline-block; }}
.tcard svg {{ width:100%; display:block; }} .tcard p {{ margin:0; font-size:10.5pt; font-weight:600; }}
.facts2 {{ font-size:11.5pt; margin:1mm 0; padding-left:6mm; }} .facts2 li {{ margin:1mm 0; }}
.ice svg {{ width:100%; display:block; border-radius:12px; }}
table.mf td {{ padding:2mm; border:1.5px solid #cfe3f6; font-size:11pt; }} td.myth {{ background:#fdeeee; }} td.fact {{ background:#e9f8f0; font-weight:600; }}
.cando {{ display:grid; grid-template-columns:1fr 1fr; gap:4mm; }} .cando > div {{ border:3px solid; border-radius:12px; padding:3mm 4mm; font-size:11pt; }}
.cando .good {{ border-color:{GREEN}; }} .cando .bad {{ border-color:{RED}; }} .cando ul {{ margin:1mm 0; padding-left:5mm; }}
.tiles {{ display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; }} .tile {{ background:{SOFT}; border-radius:12px; padding:3mm; font-size:11pt; }}
.tile .ti {{ font-size:20pt; }} .tile p {{ margin:1mm 0 0; font-size:10pt; }}
.howpg {{ display:grid; grid-template-columns:1fr 1fr; gap:4mm; }} .howpg > div {{ border:2px solid {BLUE}; border-radius:12px; padding:2.5mm 4mm; font-size:10.5pt; }}
.howpg ol {{ margin:1mm 0; padding-left:5mm; }} .pg {{ font-weight:800; color:{DARK}; }}
table.toc td {{ border-bottom:1.5px solid #cfe3f6; padding:2.2mm 2mm; font-size:11.5pt; }} td.wkn {{ font-weight:800; color:#fff; background:{BLUE}; width:22mm; text-align:center; border-radius:6px; }}
td.pn {{ font-weight:800; color:{DARK}; text-align:right; width:14mm; }}
.phases {{ display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; }} .phase {{ border:3px solid; border-radius:12px; overflow:hidden; font-size:10.5pt; }}
.phase .pw {{ color:#fff; font-weight:800; padding:1.5mm 3mm; }} .phase b {{ display:block; padding:2mm 3mm 0; font-size:12.5pt; color:{DARK}; }} .phase p {{ margin:1mm 3mm 3mm; }}
.prog {{ display:grid; grid-template-columns:1fr 1fr; gap:3mm; }} .prog div {{ display:flex; gap:3mm; align-items:center; background:{SOFT}; border-radius:12px; padding:2.5mm 4mm; font-size:11pt; }}
.prog b {{ font-size:22pt; color:{BLUE}; min-width:16mm; text-align:center; }}
.daily {{ display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; }} .daily div {{ border:2px solid {BLUE}; border-radius:12px; padding:3mm; font-size:10.5pt; }}
.daily b {{ display:block; font-size:12.5pt; color:{DARK}; }} .daily p {{ margin:1mm 0 0; }} .dm {{ background:{BLUE}; color:#fff; border-radius:20px; padding:.5mm 3mm; font-weight:800; font-size:10pt; }}
.goal {{ background:{BLUE}; color:#fff; border-radius:14px; padding:4mm 5mm; font-size:14.5pt; line-height:1.35; }} .goal span {{ display:block; font-size:10pt; text-transform:uppercase; letter-spacing:.06em; opacity:.85; font-weight:700; }}
.acts {{ display:grid; gap:2mm; }} .actchip {{ background:{SOFT}; border-left:6px solid {BLUE}; border-radius:8px; padding:2mm 4mm; font-size:12pt; }}
.actchip b {{ color:{BLUE}; margin-right:2mm; }} .actchip span {{ float:right; color:{GREY}; font-weight:700; }}
table.plan td.d {{ font-weight:800; color:{DARK}; width:17mm; }} table.plan td.m {{ width:18mm; text-align:right; color:{GREY}; }}
ul.ready {{ list-style:none; padding:0; margin:1mm 0; font-size:12pt; }} ul.ready li {{ padding:1.2mm 0; }}
.two {{ margin-top:1mm; }}
.mis {{ background:#fff; border:2px solid #cfe3f6; border-radius:10px; padding:1.6mm 3mm; margin:1.6mm 0; font-size:10pt; display:grid; gap:.6mm; }}
.mx {{ color:{RED}; font-weight:700; }} .mf2 {{ color:{GREEN}; font-weight:700; }}
.chal {{ margin-top:2.5mm; background:#e9f8f0; border:2px solid {GREEN}; border-radius:12px; padding:2.5mm 4mm; font-size:11.5pt; }}
.chal span {{ display:block; font-weight:800; color:{GREEN}; }}
.logit {{ margin-top:2mm; text-align:right; color:{DARK}; font-weight:700; font-size:10.5pt; }}
.cname {{ margin-top:12mm; font-size:15pt; color:{DARK}; font-weight:600; }}
.scale i {{ display:inline-block; width:5.6mm; height:5.6mm; border:1.5px solid {BLUE}; border-radius:50%; text-align:center; font-style:normal; font-size:8.5pt; line-height:5.2mm; margin-right:.6mm; }}
td.yn, td.rag, td.e {{ font-size:9.5pt; color:{GREY}; white-space:nowrap; }}
table.pt td {{ height:7mm; }} table.cnt td {{ height:8mm; }} table.lad td {{ height:12mm; }}
table.log td {{ height:15mm; }} table.log td.box {{ text-align:center; font-size:14pt; color:{BLUE}; }} table.log td.e {{ text-align:center; font-size:11pt; letter-spacing:1.2mm; }}
table.log td.rl {{ width:55mm; }} table.log td.d {{ font-weight:800; color:{DARK}; white-space:nowrap; }}
table.wk td:first-child {{ font-weight:700; width:72mm; }} table.sit td:first-child {{ font-weight:700; width:52mm; color:{DARK}; }} table.sit td {{ height:11mm; }}
.lines div {{ border-bottom:1.5px solid #9fc6ea; height:9mm; }}
.tbox {{ border:2px dashed {BLUE}; border-radius:12px; height:30mm; }}
.photo {{ margin-top:3mm; background:{BLUE}; color:#fff; border-radius:12px; padding:3mm 4mm; font-size:12pt; text-align:center; }}
.routine {{ margin-top:3mm; font-size:11pt; }} .routine span {{ margin-left:3mm; }}
.ease {{ display:grid; grid-template-columns:repeat(5,1fr); gap:2mm; }} .ease div {{ background:{SOFT}; border-radius:10px; text-align:center; padding:2mm; font-size:10.5pt; }}
.page .steps {{ gap:1.6mm; }} .page .step {{ grid-template-columns:11mm 32mm 1fr; padding:1mm 3.5mm; }}
.page .spic svg {{ width:32mm; height:16.5mm; }} .page .stxt {{ font-size:11.5pt; line-height:1.3; }}
.page .facts {{ margin-top:2mm; gap:2mm; }} .page .facts div {{ font-size:9.6pt; padding:1.6mm 2.5mm; line-height:1.3; }}
.page .rung {{ font-size:9.8pt; padding:1.2mm 2.5mm; margin:1.2mm 0; }} .page .two h2 {{ margin-top:2.5mm; }}
.chal em {{ float:right; font-style:normal; color:{DARK}; font-weight:700; font-size:9.5pt; }}
table.pt.sm td {{ height:6.5mm; }}
.page.cover > .cfoot {{ position:absolute !important; bottom:12mm; left:0; right:0; }}
.scales {{ display:grid; grid-template-columns:1fr 1fr; gap:4mm; }} .scales > div {{ border:2px solid {BLUE}; border-radius:12px; padding:2.5mm 3mm; font-size:11pt; }}
.scales p {{ margin:1mm 0 0; font-size:9.5pt; color:{GREY}; }} .sc i {{ display:inline-block; width:8.4mm; height:8.4mm; border-radius:6px; color:#fff; font-weight:800; text-align:center; line-height:8.4mm; font-style:normal; margin:1mm .5mm 0 0; }}
ol.refs {{ font-size:10.3pt; padding-left:6mm; }} ol.refs li {{ margin:2.2mm 0; }}
table.log td.r9 {{ width:15mm; }}
.ease b {{ display:block; font-size:20pt; color:{BLUE}; }}
"""


def render(pages, name, title):
    h = OUT / f"{name}.html"
    h.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>", encoding="utf-8")
    return str(h), str(OUT / f"{name}.pdf")


if __name__ == "__main__":
    jobs = [render(build_handbook(), "stammering-en-handbook-v2", "Vocalzz Stammering Handbook (English)"),
            render(build_practice(), "stammering-en-practice-book-v2", "Vocalzz Stammering Practice Book (English)")]
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          "for(const [h,o] of %s){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);"
          "const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((e,i)=>{const f=e.querySelector('footer');if(!f)return [i+1,-99];"
          "const kids=[...e.children].filter(c=>!c.matches('footer,.wm,.wmtext,.topbar'));const bottom=Math.max(0,...kids.map(c=>c.getBoundingClientRect().bottom));"
          "return [i+1,Math.round(bottom-f.getBoundingClientRect().top)]}).filter(x=>x[1]>-2));console.log(o.split('/').pop(),'overflow pages:',JSON.stringify(over));"
          "await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true})}await b.close()})();") % repr([list(j) for j in jobs])
    subprocess.run(["node", "-e", js], check=True, cwd="/tmp")
    for h, _ in jobs:
        pathlib.Path(h).unlink()
    print("done")
