"""PREVIEW (not live) of the futuristic online-programme landing page (stammering first).
Owner asked 14 Dec 2026 ("Vocals Online Therapy" session) to see how futuristic it could look.
Run: python3 online_programme_preview.py -> online-programme-preview.html (self-contained, single file)
"""
import base64, pathlib

HERE = pathlib.Path(__file__).parent
MARK = base64.b64encode((HERE / "../../brand/vocalzz-mark.png").resolve().read_bytes()).decode()
WA = "https://wa.me/919910671188?text="

HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Online Stammering Programme | Vocalzz Speech &amp; Audio (PREVIEW)</title>
<meta name="robots" content="noindex">
<style>
:root{--navy:#061a33;--navy2:#0b2a4f;--blue:#2f8fdc;--cyan:#5cc8ff;--ink:#14202f;--grey:#5f6b7a;--soft:#eef6fd;--ok:#21a366;--bad:#e0464a}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:#fff;line-height:1.5}
a{color:inherit}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.previewbar{background:#ffd54a;color:#4a3a00;text-align:center;font-size:13px;font-weight:700;padding:6px}
/* hero */
.hero{position:relative;background:radial-gradient(1200px 500px at 70% -10%,#1b5fa8 0%,transparent 60%),linear-gradient(180deg,var(--navy),var(--navy2));color:#fff;overflow:hidden;padding:22px 0 70px}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;opacity:.55}
.nav{position:relative;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;letter-spacing:.12em}
.brand img{width:34px;height:34px;background:#fff;border-radius:10px;padding:3px}
.brand small{display:block;font-weight:500;letter-spacing:.02em;color:#9fc6ee;font-size:11px}
.chip{border:1px solid rgba(124,196,255,.45);background:rgba(47,143,220,.15);backdrop-filter:blur(6px);color:#cfe8ff;border-radius:30px;padding:5px 12px;font-size:12.5px;font-weight:600}
.herogrid{position:relative;display:grid;grid-template-columns:1.2fr .8fr;gap:30px;align-items:center;margin-top:48px}
h1{font-size:clamp(32px,5vw,54px);line-height:1.08;margin:14px 0 14px;letter-spacing:-.02em}
h1 .glow{background:linear-gradient(90deg,#7fd3ff,#2f8fdc);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{color:#c7dcf2;font-size:18px;max-width:560px}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.btn{display:inline-flex;align-items:center;gap:8px;border-radius:14px;padding:14px 20px;font-weight:700;text-decoration:none;border:0;cursor:pointer;font-size:16px}
.btn.wa{background:#25d366;color:#05310f;box-shadow:0 0 0 0 rgba(37,211,102,.6);animation:pulse 2.4s infinite}
.btn.ghost{background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.25)}
.btn.blue{background:var(--blue);color:#fff}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(37,211,102,.55)}70%{box-shadow:0 0 0 14px rgba(37,211,102,0)}100%{box-shadow:0 0 0 0 rgba(37,211,102,0)}}
.glass{background:rgba(255,255,255,.07);border:1px solid rgba(140,200,255,.25);backdrop-filter:blur(10px);border-radius:22px;padding:20px}
.stat{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px dashed rgba(255,255,255,.15);padding:10px 0}
.stat:last-child{border:0}.stat b{font-size:22px;color:#7fd3ff}.stat span{color:#c7dcf2;font-size:14px}
/* sections */
section{padding:70px 0}
.eyebrow{color:var(--blue);font-weight:800;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase}
h2{font-size:clamp(26px,3.6vw,38px);margin:8px 0 10px;letter-spacing:-.01em}
.sub{color:var(--grey);max-width:640px;font-size:17px}
.card{background:#fff;border:1px solid #dfe9f4;border-radius:22px;box-shadow:0 10px 40px -20px rgba(16,64,120,.35);padding:22px}
/* self check */
.tabs{display:flex;gap:8px;margin:22px 0 14px;flex-wrap:wrap}
.tab{border:1.5px solid #cfe0f1;background:#fff;border-radius:30px;padding:9px 16px;font-weight:700;cursor:pointer;color:var(--grey)}
.tab.on{background:var(--blue);border-color:var(--blue);color:#fff}
.q{padding:14px 0;border-bottom:1px solid #edf2f7}
.q p{margin:0 0 8px;font-weight:600}
.opts{display:flex;gap:8px;flex-wrap:wrap}
.opt{border:1.5px solid #cfe0f1;border-radius:12px;padding:8px 14px;background:#f8fbff;cursor:pointer;font-weight:600;font-size:14px}
.opt.on{background:var(--navy2);color:#fff;border-color:var(--navy2)}
.meter{height:10px;border-radius:10px;background:#e6eef7;overflow:hidden;margin:16px 0 6px}
.meter i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--cyan),var(--blue));transition:width .5s}
.result{display:none;margin-top:16px;background:var(--soft);border-radius:16px;padding:16px;border-left:5px solid var(--blue)}
.result.show{display:block;animation:rise .5s}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.small{font-size:13px;color:var(--grey)}
/* explorer */
.dark{background:linear-gradient(180deg,var(--navy),#0a2444);color:#fff}
.dark .sub{color:#b8cfe7}
.exgrid{display:grid;grid-template-columns:1.1fr .9fr;gap:26px;align-items:center;margin-top:24px}
.stage{background:radial-gradient(circle at 40% 40%,#123d6c,#071c36);border:1px solid rgba(120,190,255,.3);border-radius:24px;padding:14px;position:relative}
.stage svg{width:100%;display:block}
.scan{position:absolute;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,#7fd3ff,transparent);top:10%;animation:scan 3.5s linear infinite;opacity:.6}
@keyframes scan{0%{top:6%}100%{top:94%}}
.sounds{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.snd{min-width:58px;border-radius:14px;padding:10px 14px;font-weight:800;font-size:18px;background:rgba(255,255,255,.06);color:#fff;border:1px solid rgba(140,200,255,.35);cursor:pointer}
.snd.on{background:var(--blue);box-shadow:0 0 22px rgba(47,143,220,.7)}
.toggle{display:flex;background:rgba(255,255,255,.08);border-radius:14px;padding:4px;margin:6px 0 14px;width:max-content}
.toggle button{border:0;background:transparent;color:#cfe3f7;font-weight:700;padding:9px 14px;border-radius:10px;cursor:pointer}
.toggle button.on.bad{background:var(--bad);color:#fff}.toggle button.on.ok{background:var(--ok);color:#fff}
.howto{font-size:17px;min-height:78px}
.howto b{color:#7fd3ff}
/* warm-up */
.warm{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center;margin-top:24px}
.ring{width:190px;height:190px;position:relative}
.ring svg{transform:rotate(-90deg)}
.ring .t{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;font-size:40px;color:var(--navy2)}
.ring .t small{font-size:12px;color:var(--grey);font-weight:600}
.prompt{font-size:22px;font-weight:800;color:var(--navy2)}
.tip{margin-top:10px;font-size:17px;background:var(--soft);border-radius:14px;padding:14px 16px;min-height:56px;transition:opacity .3s}
/* timeline */
.tl{position:relative;margin-top:30px;padding-left:34px}
.tl:before{content:"";position:absolute;left:12px;top:6px;bottom:6px;width:3px;background:linear-gradient(var(--cyan),var(--blue));border-radius:3px}
.step{position:relative;margin-bottom:22px;opacity:0;transform:translateX(20px);transition:all .6s}
.step.in{opacity:1;transform:none}
.step:before{content:"";position:absolute;left:-29px;top:6px;width:14px;height:14px;border-radius:50%;background:#fff;border:3px solid var(--blue);box-shadow:0 0 0 5px rgba(47,143,220,.15)}
.step b{font-size:18px}.step p{margin:2px 0 0;color:var(--grey)}
/* price */
.price{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:26px}
.pc{border-radius:22px;padding:22px;border:1px solid #dfe9f4;background:#fff}
.pc .amt{font-size:34px;font-weight:800;margin:6px 0}
.pc.hot{background:linear-gradient(160deg,#0b2a4f,#1557a0);color:#fff;border:0;box-shadow:0 20px 50px -20px rgba(21,87,160,.8);transform:translateY(-8px)}
.pc.hot .small{color:#cfe3f7}
.tag{display:inline-block;background:#ffd54a;color:#4a3a00;border-radius:20px;padding:3px 10px;font-size:12px;font-weight:800}
.incl{columns:2;margin-top:22px;padding-left:18px;color:var(--ink)}
.incl li{margin-bottom:6px}
/* trust */
.trust{display:grid;grid-template-columns:auto 1fr;gap:22px;align-items:center}
.avatar{width:110px;height:110px;border-radius:30px;background:linear-gradient(140deg,var(--cyan),var(--blue));display:flex;align-items:center;justify-content:center;color:#fff;font-size:38px;font-weight:800}
.badges{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.badges span{background:var(--soft);color:var(--navy2);border-radius:20px;padding:6px 12px;font-weight:700;font-size:13.5px}
.how{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}
.how .card b{display:block;font-size:30px;color:var(--blue)}
details{border-bottom:1px solid #e5edf5;padding:14px 0}summary{font-weight:700;cursor:pointer;font-size:17px}
details p{color:var(--grey);margin:8px 0 0}
footer{background:var(--navy);color:#b8cfe7;padding:40px 0 100px;font-size:14px}
.sticky{position:fixed;left:12px;right:12px;bottom:12px;display:none;gap:10px;z-index:9}
.sticky a{flex:1;text-align:center;justify-content:center}
@media(max-width:820px){.herogrid,.exgrid,.warm,.trust{grid-template-columns:1fr}.price,.how{grid-template-columns:1fr}.pc.hot{transform:none}
 .incl{columns:1}.sticky{display:flex}.nav .chip,.brand small{display:none}.ring{margin:0 auto}section{padding:54px 0}.hero{padding-bottom:50px}}
</style></head><body>
<div class="previewbar">PREVIEW ONLY · not live · prices and wording to be approved</div>

<header class="hero"><canvas id="wave"></canvas><div class="wrap">
 <div class="nav"><div class="brand"><img src="data:image/png;base64,__MARK__" alt="">VOCALZZ<small>Speech &amp; Audio</small></div>
 <span class="chip">● Online · All India</span></div>
 <div class="herogrid"><div>
  <span class="chip">For students &amp; young professionals</span>
  <h1>Speak with more ease in <span class="glow">interviews, calls &amp; meetings.</span></h1>
  <p class="lead">A one-to-one online stammering programme with an RCI-registered speech therapist. Hindi or English. Evening and weekend slots.</p>
  <div class="btns"><a class="btn wa" href="__WA__[Online Programme] Hi Vocalzz, I'd like to know about the online stammering programme. My city: ">WhatsApp us</a>
  <a class="btn ghost" href="#check">Take the 60-sec self-check →</a></div>
 </div>
 <div class="glass">
  <div class="stat"><span>Google rating</span><b>4.9★ <small style="font-size:13px;color:#c7dcf2">130 reviews</small></b></div>
  <div class="stat"><span>Therapist</span><b style="font-size:17px">RCI registered · BASLP</b></div>
  <div class="stat"><span>Experience</span><b>10+ yrs</b></div>
  <div class="stat"><span>Sessions</span><b style="font-size:17px">Zoom / Google Meet</b></div>
 </div></div></div></header>

<section id="check"><div class="wrap">
 <div class="eyebrow">60-second self-check</div><h2>Where does speaking feel hard for you?</h2>
 <p class="sub">Tap your answers. This is not a test or a diagnosis. It helps us understand you before we talk.</p>
 <div class="card">
  <div class="tabs" id="tabs"></div><div id="qs"></div>
  <div class="meter"><i id="bar"></i></div><div class="small" id="prog">0 of 4 answered</div>
  <div class="result" id="res"><b id="rtitle"></b><p id="rtext" style="margin:6px 0 12px"></p>
   <a class="btn wa" id="rwa" href="#">Send my answers on WhatsApp</a></div>
 </div></div></section>

<section class="dark"><div class="wrap">
 <div class="eyebrow" style="color:#7fd3ff">Inside the programme</div><h2>See what your tongue is doing</h2>
 <p class="sub">In a stammering block, the tongue often presses too hard and the air stops. Tap a sound, then switch between "hard press" and "light contact".</p>
 <div class="exgrid"><div class="stage"><div class="scan"></div><svg id="mouth" viewBox="0 0 300 240"></svg></div>
 <div><div class="sounds" id="sounds"></div>
  <div class="toggle" id="mode"><button data-m="bad">✗ Hard press</button><button data-m="ok" class="on ok">✓ Light contact</button></div>
  <p class="howto" id="howto"></p>
  <p class="small" style="color:#9fbfdf">Diagrams from your weekly practice handbook (PDF), shared step by step during the programme.</p></div></div>
</div></section>

<section><div class="wrap">
 <div class="eyebrow">Interview warm-up</div><h2>Try a 60-second practice</h2>
 <p class="sub">Read the question, press start and answer out loud. Tips appear as you go.</p>
 <div class="card warm"><div class="ring"><svg width="190" height="190"><circle cx="95" cy="95" r="84" stroke="#e6eef7" stroke-width="12" fill="none"/>
  <circle id="arc" cx="95" cy="95" r="84" stroke="url(#g)" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="528" stroke-dashoffset="0"/>
  <defs><linearGradient id="g"><stop offset="0" stop-color="#5cc8ff"/><stop offset="1" stop-color="#2f8fdc"/></linearGradient></defs></svg>
  <div class="t"><span id="sec">60</span><small>seconds</small></div></div>
 <div><div class="prompt">“Tell me about yourself.”</div><div class="tip" id="tip">Tip: start with your name, slowly and softly. There is no rush.</div>
 <div class="btns"><button class="btn blue" id="go">▶ Start</button></div></div></div>
</div></section>

<section style="background:var(--soft)"><div class="wrap">
 <div class="eyebrow">How the programme works</div><h2>Not just sessions. A complete programme.</h2>
 <div class="tl">
  <div class="step"><b>1 · Online consultation</b><p>We understand your speech, your goals (interviews, calls, college) and plan your sessions.</p></div>
  <div class="step"><b>2 · 15 one-to-one sessions (30 min)</b><p>On Zoom or Google Meet, in Hindi or English, within 3 months, at your pace.</p></div>
  <div class="step"><b>3 · Weekly practice handbook (PDF)</b><p>Clear pictures and day-by-day practice, shared week by week.</p></div>
  <div class="step"><b>4 · Real-life practice</b><p>Mock interviews, phone calls, introductions and group discussions.</p></div>
  <div class="step"><b>5 · Up to 4 follow-up calls in 6 months</b><p>Doubt-solving calls after the programme, so you're not on your own.</p></div>
 </div></div></section>

<section><div class="wrap">
 <div class="eyebrow">Fees</div><h2>Simple, honest pricing</h2>
 <div class="price">
  <div class="pc"><div class="small">Regular</div><div class="amt">₹15,000</div><div class="small">15 sessions · 3 months</div></div>
  <div class="pc hot"><span class="tag">Christmas &amp; New Year · 20 Dec – 5 Jan</span><div class="amt">₹11,500</div><div class="small">Pay in full by 5 Jan 2027</div>
   <div class="btns"><a class="btn wa" href="__WA__[Online Programme ₹11,500 offer] Hi Vocalzz, I'd like to join the online programme. My city: ">Book on WhatsApp</a></div></div>
  <div class="pc"><div class="small">Pay upfront</div><div class="amt">₹12,500</div><div class="small">Full payment at the start</div></div>
 </div>
 <ul class="incl"><li>15 one-to-one sessions, 30 min each</li><li>Weekly practice handbook (PDF)</li><li>Evening and weekend slots</li><li>Hindi or English</li><li>Up to 4 follow-up calls in 6 months</li><li>Interview and phone-call practice</li></ul>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="card trust">
 <div class="avatar">TG</div>
 <div><div class="eyebrow">Your therapist</div><h2 style="margin-top:4px">Dr. Tanu Garg</h2>
 <p class="sub" style="margin:0">Speech-Language Therapist with 10+ years of experience, previously at BL Kapoor Hospital and Fortis Noida. Sessions may also be taken by our clinic speech therapists.</p>
 <div class="badges"><span>RCI registered</span><span>BASLP</span><span>Hindi &amp; English</span><span>4.9★ from 130 Google reviews</span></div></div></div>
 <div class="how">
  <div class="card"><b>01</b>WhatsApp us and pick a time</div>
  <div class="card"><b>02</b>Join from your phone or laptop on Zoom or Google Meet</div>
  <div class="card"><b>03</b>Practise with your weekly handbook between sessions</div>
 </div>
 <div style="margin-top:34px">
  <details><summary>Can stammering be cured?</summary><p>No one can honestly promise a cure. Every person is different. Therapy teaches practical techniques that help many people speak with more ease and less fear.</p></details>
  <details><summary>I'm under 18. Can I join?</summary><p>Yes, with a parent's permission. A parent joins the first call.</p></details>
  <details><summary>What do I need?</summary><p>A phone or laptop, earphones and a quiet place. That's it.</p></details>
  <details><summary>Do you also help with voice or unclear sounds?</summary><p>Yes. Our voice and clear-sounds programmes are coming soon. WhatsApp us to ask.</p></details>
 </div></div></section>

<footer><div class="wrap"><b style="color:#fff">Vocalzz Speech &amp; Audio</b><br>Tower E-004, Logix Blossom County, Sector 137, Noida 201304 · WhatsApp us 7 days a week: +91 99106 71188 · contactus@vocalzz.com</div></footer>
<div class="sticky"><a class="btn wa" href="__WA__[Online Programme] Hi Vocalzz, I'd like to know about the online stammering programme. My city: ">WhatsApp</a><a class="btn blue" href="tel:+919910671188">Call</a></div>

<script>
/* ---------- hero waves ---------- */
(function(){const c=document.getElementById('wave'),x=c.getContext('2d');let w,h,t=0;
function rs(){w=c.width=c.offsetWidth*devicePixelRatio;h=c.height=c.offsetHeight*devicePixelRatio}rs();addEventListener('resize',rs);
const red=matchMedia('(prefers-reduced-motion: reduce)').matches;
function d(){x.clearRect(0,0,w,h);for(let k=0;k<4;k++){x.beginPath();for(let i=0;i<=w;i+=6){const y=h*.62+Math.sin(i*.004+t*(.6+k*.15)+k)*h*.07*(1+k*.3)+Math.sin(i*.011+t)*h*.02;i?x.lineTo(i,y):x.moveTo(i,y)}
x.strokeStyle=`rgba(${90+k*30},${180+k*15},255,${.5-k*.09})`;x.lineWidth=(2.2-k*.3)*devicePixelRatio;x.stroke()}t+=.012;if(!red)requestAnimationFrame(d)}d()})();

/* ---------- self-check ---------- */
const WA="__WA__";
const SETS={stam:{name:"Stammering",qs:["Do words get stuck, repeat or stretch when you talk?","Do you switch words or avoid phone calls?","Does it get harder in interviews or meetings?","Do you plan what to say to avoid certain words?"]},
voice:{name:"Voice",qs:["Does your voice sound higher than you'd like?","Do people on the phone mistake your voice?","Does your voice feel tired or strained after talking?","Do you avoid speaking up because of your voice?"]},
clear:{name:"Clear sounds",qs:["Are some sounds (s, r, sh, t) hard to say clearly?","Do people ask you to repeat yourself?","Do you avoid some words because of a sound?","Does it bother you in interviews or presentations?"]}};
const OPTS=["Often","Sometimes","Rarely"];let cur="stam",ans={};
const tabs=document.getElementById('tabs'),qs=document.getElementById('qs');
Object.entries(SETS).forEach(([k,v])=>{const b=document.createElement('button');b.className='tab'+(k==cur?' on':'');b.textContent=v.name;b.onclick=()=>{cur=k;ans={};[...tabs.children].forEach(n=>n.classList.remove('on'));b.classList.add('on');draw()};tabs.appendChild(b)});
function draw(){qs.innerHTML='';SETS[cur].qs.forEach((q,i)=>{const d=document.createElement('div');d.className='q';d.innerHTML='<p>'+(i+1)+'. '+q+'</p><div class="opts"></div>';
OPTS.forEach(o=>{const b=document.createElement('button');b.className='opt';b.textContent=o;b.onclick=()=>{ans[i]=o;[...b.parentNode.children].forEach(n=>n.classList.remove('on'));b.classList.add('on');upd()};d.lastChild.appendChild(b)});qs.appendChild(d)});upd()}
function upd(){const n=Object.keys(ans).length,bar=document.getElementById('bar');bar.style.width=n*25+'%';document.getElementById('prog').textContent=n+' of 4 answered';
const r=document.getElementById('res');if(n<4){r.classList.remove('show');return}
const often=Object.values(ans).filter(a=>a!='Rarely').length,s=SETS[cur];
document.getElementById('rtitle').textContent=often>=2?s.name+' seems to affect moments that matter to you.':'Thanks. It sounds like this comes up now and then.';
document.getElementById('rtext').textContent=(cur=='voice'?'For voice concerns we suggest an ENT check first. ':'')+'An online consultation helps you understand it and plan practice. Every person is different, so we start by listening.';
const txt='[Online Programme · '+s.name+' self-check] Hi Vocalzz. My answers: '+s.qs.map((q,i)=>(i+1)+') '+ans[i]).join(', ')+'. My city: ';
document.getElementById('rwa').href=WA+encodeURIComponent(txt);r.classList.add('show')}
draw();

/* ---------- mouth explorer ---------- */
const S={rest:{tip:[66,142],m:[132,132],b:[132,152,196]},
T:{label:"T / D",tip:[80,99],m:[128,128],b:[128,148,190],c:[80,99],air:1,ok:"Tongue tip <b>taps lightly</b> on the ridge just behind your top teeth, then lets go. Air keeps flowing.",bad:"Tongue <b>presses hard</b> on the ridge. Air gets stuck and the word won't start: a block."},
P:{label:"त / द",tip:[63,110],m:[126,126],b:[126,146,188],c:[62,110],air:1,ok:"Hindi त and द: tip <b>touches lightly</b> on the back of your top teeth.",bad:"Tip <b>pushes hard</b> against the teeth. Jaw and throat tighten."},
R:{label:"ट / ड",tip:[100,90],m:[124,124],b:[124,144,186],c:[100,89],air:1,ok:"Hindi ट and ड: tip lifts <b>a little further back</b> on the roof, with a soft touch.",bad:"Tip <b>jams</b> into the roof. Sound gets stuck."},
K:{label:"K / G",tip:[66,140],m:[130,112],b:[88,104,170],c:[205,90],air:1,ok:"The <b>back</b> of the tongue touches the soft roof gently, then releases.",bad:"Back of the tongue <b>locks</b> against the roof. Often felt as a stuck throat."},
S:{label:"S",tip:[74,110],m:[120,120],b:[120,140,184],c:[79,103],air:2,ok:"Tip <b>close to</b> the ridge but not touching. A thin line of air flows over it.",bad:"Tongue <b>squeezes</b> the ridge, so no air can flow and the S gets stuck."}};
function tp(p,hard){const[tx,ty]=p.tip;let m=p.m.slice(),b=p.b.slice();if(hard){m=m.map(v=>v-16);b=b.map((v,i)=>i<2?v-10:v)}
return[64,214,64,184,tx-8,ty+18,tx,ty,tx+14,ty-6,110,m[0],160,m[1],205,b[0],232,b[1],236,b[2]]}
function pathOf(a){return`M${a[0]},${a[1]} C${a[2]},${a[3]} ${a[4]},${a[5]} ${a[6]},${a[7]} C${a[8]},${a[9]} ${a[10]},${a[11]} ${a[12]},${a[13]} C${a[14]},${a[15]} ${a[16]},${a[17]} ${a[18]},${a[19]} L236,240 L64,240 Z`}
const svg=document.getElementById('mouth');
svg.innerHTML=`<defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#7fd3ff"/></marker>
<filter id="gl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<path d="M52,20 L250,20 L250,124 L226,124 C228,106 222,92 205,86 C165,76 105,84 82,97 C76,93 70,94 62,99 L52,99 Z" fill="#1d4d80" opacity=".85"/>
<path d="M62,99 C70,94 76,93 82,97 C105,84 165,76 205,86 C222,92 228,108 224,124" fill="none" stroke="#7fd3ff" stroke-width="3" filter="url(#gl)"/>
<rect x="252" y="20" width="48" height="220" fill="#1d4d80" opacity=".85"/>
<path d="M20,150 Q30,205 64,240 L64,156 L52,156 Z" fill="#1d4d80" opacity=".85"/>
<path id="tg" fill="#f08e9b" stroke="#ffd0d6" stroke-width="2" filter="url(#gl)"/>
<path d="M52,95 L62,95 L62,121 Q57,128 52,121 Z" fill="#fff"/><path d="M52,134 Q57,127 62,134 L62,157 L52,157 Z" fill="#fff"/>
<path d="M14,97 Q28,86 52,91 L53,114 Q34,118 18,110 Z" fill="#e59a9a"/><path d="M18,139 Q34,132 53,135 L53,154 Q30,163 16,152 Z" fill="#e59a9a"/>
<circle id="ct" r="11" fill="none" stroke-width="3"/>
<path id="air" fill="none" stroke="#7fd3ff" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#ar)"><animate attributeName="stroke-dashoffset" from="26" to="0" dur=".7s" repeatCount="indefinite"/></path>
<g id="x" stroke="#ff6b6f" stroke-width="4" stroke-linecap="round" opacity="0"><path d="M150,165 l16,16 M166,165 l-16,16"/></g>
<text x="150" y="232" text-anchor="middle" fill="#9fc6ee" font-size="10" font-family="Inter,sans-serif">side view · facing left</text>`;
let curS="T",mode="ok",now=tp(S.rest,false);
function go(){const p=S[curS],hard=mode=="bad",to=tp(p,hard),from=now.slice(),t0=performance.now();
(function f(t){const k=Math.min(1,(t-t0)/600),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;now=from.map((v,i)=>v+(to[i]-v)*e);
document.getElementById('tg').setAttribute('d',pathOf(now));if(k<1)requestAnimationFrame(f)})(t0);
const ct=document.getElementById('ct');ct.setAttribute('cx',p.c[0]);ct.setAttribute('cy',p.c[1]);ct.setAttribute('stroke',hard?'#ff6b6f':'#4ee39b');
const air=document.getElementById('air');air.setAttribute('d',hard?'':(p.air==2?'M244,228 L244,160 C244,118 205,106 150,106 C108,106 88,104 79,104 C67,108 60,124 10,126':'M244,228 L244,165 C244,126 205,116 150,116 C112,116 96,114 86,115 C74,118 62,124 10,124'));
document.getElementById('x').setAttribute('opacity',hard?1:0);
document.getElementById('howto').innerHTML=hard?p.bad:p.ok}
const sd=document.getElementById('sounds');["T","P","R","K","S"].forEach(k=>{const b=document.createElement('button');b.className='snd'+(k==curS?' on':'');b.textContent=S[k].label;
b.onclick=()=>{curS=k;[...sd.children].forEach(n=>n.classList.remove('on'));b.classList.add('on');go()};sd.appendChild(b)});
document.querySelectorAll('#mode button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(n=>n.className='');b.className='on '+mode;go()});
setTimeout(go,300);

/* ---------- warm-up timer ---------- */
const TIPS=["Tip: start with your name, slowly and softly. There is no rush.","Pause after each sentence. Pauses sound confident.","Use a light touch on the first sound of each sentence.","Talk about one thing you're proud of.","Finish strong: “That's a little about me.” Then smile."];
let timer=null;document.getElementById('go').onclick=function(){if(timer){clearInterval(timer);timer=null;this.textContent='▶ Start';return}
let s=60;this.textContent='■ Stop';const arc=document.getElementById('arc'),tip=document.getElementById('tip'),sec=document.getElementById('sec');
timer=setInterval(()=>{s--;sec.textContent=s;arc.style.strokeDashoffset=528*(1-s/60);const i=Math.min(4,Math.floor((60-s)/12));if(tip.dataset.i!=i){tip.style.opacity=0;setTimeout(()=>{tip.textContent=TIPS[i];tip.style.opacity=1},250);tip.dataset.i=i}
if(s<=0){clearInterval(timer);timer=null;document.getElementById('go').textContent='↺ Again';tip.textContent='Well done. In the programme we practise this with your therapist, step by step.';sec.textContent=60;arc.style.strokeDashoffset=0}},1000)};

/* ---------- timeline reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.3});
document.querySelectorAll('.step').forEach((s,i)=>{s.style.transitionDelay=(i*.12)+'s';io.observe(s)});
</script></body></html>"""

out = HERE / "online-programme-preview.html"
out.write_text(HTML.replace("__MARK__", MARK).replace("__WA__", WA), encoding="utf-8")
print(out)
