"""Stammering books in 3 languages (15 Dec 2026): Handbook + Practice Book, version 2 (research-updated).
Run: NODE_PATH=$(npm root -g) python3 build_stam.py [en|hi|hl ...]   (default: all three)
 -> books/stammering-<lang>-handbook-v2.pdf, books/stammering-<lang>-practice-book-v2.pdf
Text: stam_<lang>_content.py (weeks and activities) + stam_ui.py (everything else). Drawings: book_art.py.
Style: approved Sample 2 (blue & white, logo + watermark on every page, diagrams only, no faces).
General guidance, not personal therapy. Dr. Tanu must check before any client gets it.
"""
import importlib, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import book_art as A                       # noqa
from book_art import *                     # noqa
from stam_ui import UI                     # noqa

OUT = HERE / "books"
OUT.mkdir(exist_ok=True)
_old = (HERE / "build_stam_en.py").read_text()
CSS = _old[_old.index('CSS = CSS0 + CSS_S2 + f"""'):_old.index('def render(')]
_ns = {}
exec(_old[_old.index("CSS0 = "):_old.index('LICENCE = ')], {**globals(), **_ns}, _ns)
CSS = eval(CSS[len("CSS = "):].strip(), {**globals(), **_ns})

SC_COLS = ("#21a366", "#4fb27a", "#8cc56a", "#c9d14f", "#f5c33b", "#f59e0b", "#ef7a3b", "#e65a3f", "#e0464a")


def fill(t, **k):
    for a, b in k.items():
        t = t.replace("%%" + a + "%%", str(b))
    return t


def make(L):
    A.set_lang(L)
    C = importlib.reload(importlib.import_module(f"stam_{L}_content"))
    WEEKS, U = C.WEEKS, UI[L]

    def shell(inner, pno, tag, week=None, cls=""):
        wk = f'<span class="langtag wk">{fill(U["week"], n=week)}</span>' if week else ""
        return f'''<section class="page {cls}">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<div class="wmtext">VOCALZZ SPEECH &amp; AUDIO · VOCALZZ SPEECH &amp; AUDIO</div>
<div class="topbar"><img src="data:image/png;base64,{LOGO}"><span>{wk}<span class="langtag">{tag}</span></span></div>
{inner}
<footer><span>© Vocalzz Speech &amp; Audio · {U["licence"]}</span><span>{U["disc"]} · {pno}</span></footer></section>'''

    def cover(title, sub, note):
        chips = "".join(f"<span>{x}</span>" for x in U["chips"])
        return f'''<section class="page cover">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<img class="clogo" src="data:image/png;base64,{LOGO}">
<div class="ctitle">{title}</div><div class="csub">{sub}</div>
<div class="clangs">{chips}</div>
<div class="cname">{U["name"]} ______________________________</div>
<p class="cnote">{note}</p><div class="draft">{U["draft"]}</div>
<p class="cfoot">Vocalzz Speech &amp; Audio · Sector 137, Noida · WhatsApp +91 99106 71188 · vocalzz.com<br>{U["licence"]}</p></section>'''

    def contents(index):
        rows = ""
        for w in WEEKS:
            acts = " · ".join(f'{a["code"]} {a["title"]}' for a in w["acts"])
            rows += f'<tr><td class="wkn">{fill(U["week"], n=w["n"])}</td><td><b>{w["title"]}</b><br><span class="sm">{acts}</span></td><td class="pn">{index[w["n"]]}</td></tr>'
        return f'<div class="kicker">{U["toc_k"]}</div><h1>{U["toc_h"]}</h1><table class="toc">{rows}</table>'

    def scales():
        return "".join(f'<i style="background:{c}">{n}</i>' for n, c in zip(range(1, 10), SC_COLS))

    def week_intro(w, pages):
        acts = "".join(f'<div class="actchip"><b>{a["code"]}</b> {a["title"]} <span>{U["pg"]} {pages[a["code"]]}</span></div>' for a in w["acts"])
        plan = "".join(f'<tr><td class="d">{d}</td><td>{t}</td><td class="m">{m} {U["min"]}</td></tr>' for d, t, m in w["plan"])
        ready = "".join(f'<li>☐ {r}</li>' for r in w["ready"])
        return f'''<div class="kicker">{fill(U["wk_of"], n=w["n"])}</div><h1>{w["title"]}</h1>
<div class="goal"><span>{U["goal"]}</span>{w["goal"]}</div>
<p class="lead">{w["why"]}</p>
<h2>{U["practise"]}</h2><div class="acts">{acts}</div>
<h2>{U["plan"]}</h2><table class="plan"><tr><th>{U["plan_c"][0]}</th><th>{U["plan_c"][1]}</th><th>{U["plan_c"][2]}</th></tr>{plan}</table>
<h2>{U["ready"]}</h2><ul class="ready">{ready}</ul>
<div class="note">{fill(U["intro_note"], n=w["n"])}</div>'''

    def act_p1(w, a):
        return f'''<div class="kicker">{fill(U["act_k"], n=w["n"], c=a["code"])}</div><h1>{a["title"]}</h1>
<div class="want">{a["want"]}<div class="why">{a["why"]}</div></div>
<h2>{U["look"]}</h2>
<div class="pair"><div class="pic bad"><div class="badge" style="background:{RED}">✗ {a["wrong"]}</div>{a["pic_wrong"]}<p>{a["cap_wrong"]}</p></div>
<div class="pic good"><div class="badge" style="background:{GREEN}">✓ {a["right"]}</div>{a["pic_right"]}<p>{a["cap_right"]}</p></div></div>
{a.get("extra", "")}'''

    def act_p2(w, a):
        steps = "".join(f'<div class="step"><div class="num">{i+1}</div><div class="spic">{p}</div><div class="stxt">{s}</div></div>'
                        for i, (s, p) in enumerate(a["steps"]))
        lad = "".join(f'<div class="rung" style="margin-left:{i*4}mm"><span class="rn">{i+1}</span><b>{x}</b> {y}</div>' for i, (x, y) in enumerate(a["ladder"]))
        mis = "".join(f'<div class="mis"><span class="mx">✗ {m}</span><span class="mf2">✓ {f}</span></div>' for m, f in a["mistakes"])
        f = U["facts"]
        return f'''<div class="kicker">{fill(U["act_k"], n=w["n"], c=a["code"])} · {a["title"]}</div>
<h2 class="first">{U["do"]}</h2><div class="steps">{steps}</div>
<div class="facts"><div><b>💭 {f[0]}</b>{a["feel"]}</div><div><b>⏱ {f[1]}</b>{a["time"]}</div>
<div><b>🔁 {f[2]}</b>{a["rep"]}</div><div class="stop"><b>✋ {f[3]}</b>{a["stop"]}</div></div>
<div class="two"><div><h2>{U["ladder"]}</h2>{lad}</div><div><h2>{U["mistakes"]}</h2>{mis}</div></div>
<div class="chal"><span>🎯 {U["chal"]} <em>{fill(U["logit"], n=w["n"])}</em></span>{a["challenge"]}</div>'''

    # ---------------- handbook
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
    T = U["tag"]
    infos = [fill(U["info1"], TYPES=stam_types()), fill(U["info2"], ICE=iceberg()), U["info3"]]
    hb = [cover(*U["hb_cover"]), shell(U["welcome"], 2, T), shell(contents(index), 3, T), shell(U["journey"], 4, T),
          shell(fill(U["approach"], SC=scales()), 5, T)]
    p = 6
    for kind, w, a in seq:
        inner = {"intro": lambda: week_intro(w, apage), "info": lambda: infos[a], "a1": lambda: act_p1(w, a), "a2": lambda: act_p2(w, a)}[kind]()
        hb.append(shell(inner, p, T, w["n"], "intro" if kind == "intro" else "")); p += 1
    refs = "".join(f'<li>{t}<br><span class="sm">{u}</span></li>' for t, u in REFS)
    hb.append(shell(fill(U["refs"], REFS=refs), p, T)); p += 1
    hb.append(shell(U["back"], p, T))

    # ---------------- practice book
    def scale(k=11, start=0):
        return '<span class="scale">' + "".join(f"<i>{i}</i>" for i in range(start, start + k)) + "</span>"

    P = U["pb"]

    def pb_start(after=False):
        rows = "".join(f'<tr><td>{s}</td><td>{scale()}</td><td class="yn">{P["yn"]}</td></tr>' for s in P["situations"])
        return fill(P["start_after"] if after else P["start"], ROWS=rows)

    def pb_week(w):
        codes = [a["code"] for a in w["acts"]]
        head = "".join(f"<th>{c}</th>" for c in codes)
        rows = "".join(f'<tr><td class="d">{fill(P["day"], d=d)}</td><td></td><td></td>{"".join("<td class=box>☐</td>" for _ in codes)}'
                       f'<td class="e">1 2 3 4 5</td><td class="r9"></td><td class="r9"></td><td class="rl"></td></tr>' for d in range(1, 8))
        names = " · ".join(f'<b>{a["code"]}</b> {a["title"]}' for a in w["acts"])
        c = P["logcols"]
        k = f'{fill(U["week"], n=w["n"])} · {w["title"]}'
        log = f'''<div class="kicker">{k}</div><h1>{P["log_h"]}</h1>
<p class="lead sm2">{P["acts"]} {names}</p>
<table class="pt log"><tr><th>{c[0]}</th><th>{c[1]}</th><th>{c[2]}</th>{head}<th>{c[3]}</th><th>{c[4]}</th><th>{c[5]}</th><th>{c[6]}</th></tr>{rows}</table>
<div class="routine"><b>{P["warm"]}</b> {"".join(f"<span>{fill(P['day'], d=d)} ☐</span>" for d in range(1, 8))}</div>
<h2>{P["q"]}</h2><div class="lines"><div></div><div></div><div></div></div>'''
        chk = fill(P["check"], K=k, S1=scale(), S2=scale(), S3=scale(8), SPECIAL=P["special"][w["n"]])
        return [log, chk]

    pb_inner = [fill(P["how"], GAUGE=gauge(P["gauge"])), pb_start(), fill(P["lists"],
                ROWS="".join(f'<tr><td>{i}</td><td></td><td></td><td class="rag">{P["rag"]}</td></tr>' for i in range(1, 10)),
                MUST="".join(f'<tr><td>{x}</td><td></td><td></td></tr>' for x in P["must"]),
                HIDE="".join(f'<span>☐ {x}</span>' for x in P["hide"])),
                fill(P["ladder"], ROWS="".join(f'<tr><td>{i}</td><td></td><td></td><td></td><td></td><td></td></tr>' for i in range(8, 0, -1)))]
    for w in WEEKS:
        pb_inner += pb_week(w)
    pb_inner += [pb_start(after=True), fill(P["end"], ROWS="".join(f'<tr><td>{fill(P["call"], i=i)}</td><td></td><td></td><td></td></tr>' for i in range(1, 5)))]
    pb = [cover(*P["cover"])] + [shell(x, i + 2, U["ptag"]) for i, x in enumerate(pb_inner)]
    return hb, pb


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


def render(pages, name, title):
    h = OUT / f"{name}.html"
    h.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>", encoding="utf-8")
    return [str(h), str(OUT / f"{name}.pdf")]


if __name__ == "__main__":
    langs = sys.argv[1:] or ["en", "hi", "hl"]
    jobs = []
    for L in langs:
        hb, pb = make(L)
        jobs += [render(hb, f"stammering-{L}-handbook-v2", f"Vocalzz Stammering Handbook ({L})"),
                 render(pb, f"stammering-{L}-practice-book-v2", f"Vocalzz Stammering Practice Book ({L})")]
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          "for(const [h,o] of %s){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);"
          "const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((e,i)=>{const f=e.querySelector('footer');if(!f)return [i+1,-99];"
          "const kids=[...e.children].filter(c=>!c.matches('footer,.wm,.wmtext,.topbar'));const bottom=Math.max(0,...kids.map(c=>c.getBoundingClientRect().bottom));"
          "return [i+1,Math.round(bottom-f.getBoundingClientRect().top)]}).filter(x=>x[1]>-2));console.log(o.split('/').pop(),'pages:',document===undefined?0:'',JSON.stringify(over));"
          "await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true})}await b.close()})();") % repr(jobs)
    js = js.replace("document===undefined?0:'',", "")
    subprocess.run(["node", "-e", js], check=True, cwd="/tmp")
    for h, _ in jobs:
        pathlib.Path(h).unlink()
    print("done")
