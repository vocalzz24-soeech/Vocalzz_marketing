"""Insert new-tools.js, its CSS and the 9 feature entries into the feature lab (index.html). Re-runnable."""
import pathlib,re
here=pathlib.Path(__file__).parent
p=here/"index.html";s=p.read_text();js=(here/"new-tools.js").read_text();warm=(here/"warm-test.js").read_text()
CSS="""/* NEW-CSS-START */
.on-word{font-size:clamp(22px,4vw,30px);font-weight:800;margin:12px 0 6px}.on-word b{color:var(--cyan)}
.on-res{display:flex;gap:10px;align-items:center;flex-wrap:wrap;min-height:40px;font-size:16px}
.on-badge{display:inline-block;border-radius:20px;padding:5px 12px;font-weight:800;color:#04213f;background:#64748b;white-space:nowrap}
.on-hist{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:8px;color:var(--mut);font-size:14px}.on-hist i{display:inline-block;width:16px;height:16px;border-radius:50%;margin-right:4px}.on-hist #os{color:#2fe39a;font-weight:700}
.td-card{border:1px solid var(--line);border-radius:16px;padding:14px;background:linear-gradient(160deg,#0c2a4f,#061730);margin-top:10px}
.td-head{display:flex;justify-content:space-between;align-items:center;gap:10px}.td-head small{color:var(--mut)}.td-head h4{margin:2px 0 0;font-size:20px}
.td-ring{position:relative;width:64px;height:64px;flex:none}.td-ring span{position:absolute;inset:0;display:grid;place-items:center;font-weight:800;font-size:15px}
.td-list{list-style:none;margin:10px 0 0;padding:0}.td-list li{display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid var(--line)}.td-list li>span{flex:1;line-height:1.35}.td-list li small{display:block;color:var(--mut);font-size:13px}
.td-list li.done>span{opacity:.6;text-decoration:line-through}
.td-tick{width:34px;height:34px;flex:none;border-radius:50%;border:2px solid var(--cyan);background:none;color:#04213f;font-weight:900}.td-list li.done .td-tick{background:#2fe39a;border-color:#2fe39a}
.td-list li.td-tot{display:block;color:var(--mut);font-size:14px}
.td-streak{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-top:10px}.td-streak i{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;margin-left:4px;font-style:normal;font-size:12px;border:1px solid var(--line);color:var(--mut)}.td-streak i.on{background:#2fe39a;color:#04213f;border-color:#2fe39a;font-weight:800}
.tw{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin-top:8px}.tw span{color:var(--mut);font-size:14px;margin-right:2px}.tw button{width:38px;height:38px;border-radius:10px;border:1px solid var(--line);background:rgba(255,255,255,.05);font-weight:700}.tw button.on{background:var(--acc2);border-color:transparent;color:#fff}
.vf-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin:10px 0}.vf-steps button{border-radius:12px;border:1px solid var(--line);background:rgba(255,255,255,.05);padding:8px 4px;font-weight:700;font-size:13px;min-height:44px}.vf-steps button.on{background:var(--acc2);border-color:transparent;color:#fff}
.vf-card,.mp-card,.ls-card{border:1px solid var(--line);border-radius:16px;padding:14px;background:linear-gradient(160deg,#0c2a4f,#061730)}.vf-card h4,.mp-card h4{margin:0 0 4px;font-size:19px}.vf-card p,.mp-card p{margin:0 0 8px}
.vf-note{color:var(--mut);font-size:14px;display:inline-flex;gap:6px;flex-wrap:wrap}
.vf-big{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:10px 0 6px}.vf-big span{font-size:34px;font-weight:800;color:var(--cyan)}.vf-big small{font-size:16px}
.vf-sum{margin-top:10px;font-size:15px}.vf-sum span{display:inline-block;margin:3px 6px 3px 0;padding:3px 10px;border-radius:20px;background:rgba(47,227,154,.15);color:#bff5dd}
.mp-big{font-size:clamp(56px,12vw,84px);font-weight:800;text-align:center;line-height:1;margin:10px 0 4px;font-variant-numeric:tabular-nums}.mp-big small{font-size:24px;margin-left:4px;color:var(--mut)}
.mp-st{text-align:center;font-size:16px;min-height:24px}.mp-tries{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-top:10px;font-size:14px;color:var(--mut)}.mp-tries span{border:1px solid var(--line);border-radius:20px;padding:3px 10px}
.mp-res{display:grid;gap:8px;margin-top:10px}.mp-res>div{border-left:4px solid var(--cyan);background:rgba(255,255,255,.05);border-radius:12px;padding:10px 12px}.mp-res small{color:var(--mut)}
.r-now{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:10px;min-height:40px;font-size:15px}
.ec-ok{display:flex;gap:10px;align-items:center;font-weight:700;border:1px dashed #ffb547;border-radius:12px;padding:10px 12px;background:rgba(255,181,71,.08)}.ec-ok input{width:22px;height:22px}
.ec-sl{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:var(--mut)}.ec-sl input[type=range]{width:120px}.ec-sl input[type=checkbox]{width:20px;height:20px}
.ec-lvl{height:10px;border-radius:10px;background:rgba(255,255,255,.08);overflow:hidden;margin:10px 0}.ec-lvl i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--cyan),#2fe39a);transition:width .1s}
.ec-text{font-size:18px;line-height:1.7;border-radius:14px;padding:12px 14px;background:rgba(255,255,255,.05);border:1px solid var(--line);margin-top:8px}
.lp-how{font-size:16px;margin:10px 0}.lp-wrap{position:relative;margin-top:10px;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:#061a33}.lp-wrap video{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}.lp-wrap canvas{display:block;width:100%;height:auto}
.lp-bars{display:grid;gap:8px;margin-top:10px}.lp-bar{display:grid;grid-template-columns:minmax(0,11em) minmax(0,1fr);align-items:center;gap:8px;font-size:13px;color:var(--mut)}
.lp-bar em{position:relative;display:block;height:12px;border-radius:8px;background:rgba(255,255,255,.08)}.lp-bar em i{display:block;height:100%;border-radius:8px;background:#64748b;transition:width .1s}.lp-bar em b{position:absolute;top:-4px;width:3px;height:20px;background:#fff;border-radius:2px}
.lp-bar.on{color:var(--ink);font-weight:700}.lp-bar.on em i{background:linear-gradient(90deg,var(--cyan),#2fe39a)}
.lp-st{text-align:center;font-size:16px;font-weight:700;min-height:26px;margin-top:8px}
.ls-top{display:flex;justify-content:space-between;color:var(--mut);font-size:14px;margin-bottom:10px}
.ls-opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0 6px}.ls-opts button{min-height:70px;border-radius:14px;border:2px solid var(--line);background:rgba(255,255,255,.05);font-size:24px;font-weight:800}.ls-opts button.ok{background:#2fe39a;border-color:#2fe39a;color:#04213f}.ls-opts button.bad{background:var(--bad);border-color:var(--bad);color:#fff}
.ls-fb{text-align:center;min-height:48px;font-size:16px;margin:6px 0 0}.ls-fb small{display:block;color:var(--mut);font-size:14px;margin-top:2px}
.iv-guide{border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin:0 0 14px;background:rgba(255,255,255,.04)}.iv-guide summary{font-weight:800;cursor:pointer;min-height:32px;display:flex;align-items:center}.iv-guide h5{margin:12px 0 4px;font-size:16px;color:var(--cyan)}.iv-guide ul{margin:0;padding-left:20px}.iv-guide li{margin:3px 0}
.iv-plan{margin:8px 0;padding-left:22px}.iv-plan li{margin:6px 0}.iv-plan small{color:var(--mut)}.iv-plan span{display:block;color:#cfe6ff;font-style:italic}
.iv-run [hidden],.iv-rep [hidden]{display:none!important}.iv-q{font-size:22px;font-weight:800}.iv-live{margin:8px 0 10px;font-weight:700;min-height:24px}.iv-live .ec-lvl{margin:6px 0 0}
.iv-rep{border:1px solid var(--line);border-radius:18px;padding:16px;margin-top:16px;background:linear-gradient(160deg,#0c2a4f,#061730)}.iv-rep h5{margin:16px 0 6px;font-size:17px}
.iv-head{display:flex;gap:16px;align-items:center}.iv-head h4{margin:0;font-size:21px}.iv-head p{margin:4px 0 0;color:var(--mut)}
.iv-score{flex:none;width:100px;height:100px;border-radius:50%;background:conic-gradient(var(--c) calc(var(--p)*1%),rgba(255,255,255,.1) 0);display:grid;place-items:center;position:relative}.iv-score:before{content:"";position:absolute;inset:9px;border-radius:50%;background:#071c36}.iv-score b,.iv-score small{position:relative}.iv-score b{font-size:32px;line-height:1}.iv-score small{position:absolute;bottom:22px;font-size:12px;color:var(--mut)}
.iv-rows{display:grid;gap:8px;margin-top:14px}.iv-row{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:10px;align-items:center;border-radius:12px;padding:10px 12px;background:rgba(255,255,255,.05);border-left:5px solid #64748b}
.iv-row.g{border-left-color:#2fe39a}.iv-row.a{border-left-color:#ffb547}.iv-row.r{border-left-color:#ff6b6f}.iv-row small{display:block;color:var(--mut);font-size:13px;line-height:1.35}.iv-ic{font-size:22px}.iv-val{font-weight:800;text-align:right;font-size:14px;max-width:9.5em}
.iv-row.g .iv-val{color:#2fe39a}.iv-row.a .iv-val{color:#ffb547}.iv-row.r .iv-val{color:#ff8a8e}
.iv-ok{margin:0;padding-left:20px}.iv-fix{margin:0;padding-left:22px}.iv-fix li{margin:8px 0}.iv-fix span{display:block;color:#cfe6ff;margin:2px 0 6px}.iv-acts{margin-top:16px}.iv-rep audio{width:100%;margin-top:10px}
@media(max-width:600px){.iv-row{grid-template-columns:auto minmax(0,1fr)}.iv-val{grid-column:2;text-align:left;max-width:none}}
.pm-num{font-size:34px;font-weight:800;color:var(--cyan);margin-right:6px}.lp-pick{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.pm-say{text-align:center;font-size:18px;font-weight:700;min-height:28px;margin:4px 0 6px}
@media(max-width:600px){.vf-steps{grid-template-columns:repeat(2,minmax(0,1fr))}.lp-bar{grid-template-columns:minmax(0,8.5em) minmax(0,1fr)}.ec-sl input[type=range]{width:96px}}
/* NEW-CSS-END */
"""
FE=[
 dict(id="onset",n="Easy-start meter",where="Stammering + Voice pages",what="Say a word into the mic; it times how fast your voice switches on. Red = hard start, amber = medium, green = gentle. Aim for 3 greens in a row.",why="Gentle starts are a core skill in smooth-speech therapy. Seeing it makes practice measurable.",mine="Try it. Strongest of the new ones for stammering.",eff="Medium",speed="Light (no download)",demo=1),
 dict(id="today",n="Today's practice",where="All 3 pages (a 'My practice' button)",what="Pick programme and week; get a 10-minute list (handbook activity + lab tools) with Open buttons, ticks, a progress ring and a day streak.",why="Turns the tools into a daily habit that follows the handbook week by week. Saved on the phone only.",mine="Keep for paying clients; maybe not on the ad page.",eff="Low",speed="Light"),
 dict(id="vfe",n="Daily voice routine",where="Voice page",what="4 gentle exercises (warm-up hold, glide up, glide down, note holds) with a reference note, a live pitch line and hold timers.",why="Based on Vocal Function Exercises, which have good research support; doing them daily is what matters.",mine="Keep. Dr. Tanu to confirm the notes and safety wording.",eff="Medium",speed="Light",demo=1),
 dict(id="mpt",n="Aaa timer + S/Z test",where="Voice page",what="Hold 'aaa' as long as you comfortably can (3 tries), then 'sss' and 'zzz' (2 tries each). Timer starts and stops by itself; gives your best time and S/Z ratio.",why="Two simple checks therapists use in voice assessments; good to repeat over the weeks.",mine="Keep, with the 'not a diagnosis' line.",eff="Low",speed="Light",demo=1),
 dict(id="rmirror",n="R-sound mirror",where="Clear sounds page",what="Hold 'aaa' once to set your level, then hold an English 'rrr'. A pink dot (F3) drops into the green zone for a good R.",why="Same idea as research apps for R errors (visual sound feedback). The hardest sound to fix by ear alone.",mine="Experimental. Needs testing with real voices.",eff="High",speed="Light",demo=1),
 dict(id="echo",n="Echo mirror (earphones)",where="Stammering page",what="With wired earphones on, you hear your own voice 50–250 ms late while you read a passage.",why="Delayed feedback often makes speech smoother while it is on; a striking 'wow' moment.",mine="Try it, but the effect fades without it, so present it as an experience, not therapy.",eff="Low",speed="Light",demo=1),
 dict(id="lips",n="AI lip mirror (camera)",where="Clear sounds page",what="Turns on the front camera and tracks your lips live (on the phone). Pick S, SH or F, copy the shape; bars show smile, round and lip-tuck, and the lips glow green when right.",why="Shows the lip half of each sound; feels very futuristic. Nothing is recorded or sent.",mine="Try it. About 18 MB loads the first time.",eff="High",speed="Heavy first time (18 MB)",demo=1),
 dict(id="listen",n="Listening game",where="Clear sounds page",what="The phone says one word (sip or ship, fan or pan, rock or lock, सादी or शादी); tap which one you heard. 10 rounds with a score and tips.",why="Hearing the difference comes before saying it; quick and fun.",mine="Keep. Voices depend on the phone.",eff="Low",speed="Light"),
 dict(id="pacem",n="Live pace meter",where="Stammering page",what="Talk or read; a needle shows your speaking speed (syllables per second) in Slow, Comfortable or Fast zones, leaving out pauses.",why="Rate control is part of smooth speech; real-time feedback helps people slow down.",mine="Keep. Rough on noisy mics.",eff="Medium",speed="Light",demo=1)]
def jsstr(v): return '"'+v.replace('\\','\\\\').replace('"','\\"')+'"'
ent="".join("{"+",".join(f"{k}:{jsstr(v) if isinstance(v,str) else v}" for k,v in {**{"id":e["id"],"n":e["n"],"src":"New (demo)"},**{k:e[k] for k in e if k not in("id","n")}}.items())+"},\n" for e in FE)
# replace the interview tool with the test version
a=s.index("D.warm=el=>");b=s.index("\nD.phone=el=>")
s=s[:a]+warm.rstrip("\n")+s[b:]
s=re.sub(r'\{id:"warm",n:.*?\},\n','{id:"warm",n:"Interview test (60 s)",src:"Preview 1, now a test",where:"All 3 pages",what:"Answer \'Tell me about yourself\' for up to 60 seconds. You get a score and a report on length, speed, pauses, smooth flow, voice melody and loudness, plus what went well, what to work on (with links to the right tools), the how-to-answer guide, a play-back and a WhatsApp button.",why:"Interviews are the main goal of this audience. A test with feedback feels like real coaching, and the result can come to you on WhatsApp.",mine:"Keep. Measures how they speak, not what they say.",eff:"Done",speed:"Light"},\n',s,count=1)
# remove old insertions
s=re.sub(r"/\* NEW-CSS-START \*/.*?/\* NEW-CSS-END \*/\n","",s,flags=re.S)
s=re.sub(r"/\* NEW-TOOLS-START \*/.*?/\* NEW-TOOLS-END \*/\n","",s,flags=re.S)
s=re.sub(r"\{id:\"(onset|today|vfe|mpt|rmirror|echo|lips|listen|pacem)\",n:.*?\},\n","",s)
s=s.replace("</style></head>",CSS+"</style></head>",1)
s=s.replace('{id:"summary",n:"My decisions"',ent+'{id:"summary",n:"My decisions"',1)
s=s.replace("/* ---------- summary ---------- */","/* NEW-TOOLS-START */\n"+js+"/* NEW-TOOLS-END */\n/* ---------- summary ---------- */",1)
p.write_text(s);print("ok",s.count("NEW-TOOLS-START"),s.count('src:"New (demo)"'))
