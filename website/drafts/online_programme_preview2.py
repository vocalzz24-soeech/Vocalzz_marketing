"""PREVIEW 2 (not live): more advanced interactive features for the online programme pages.
Owner, 14 Dec 2026: "more tech savvy, more advanced, in the same line as the tongue explorer, with moving blocks".
Run: python3 online_programme_preview2.py -> online-programme-preview-2.html (single self-contained file)
Features: floating 3D hero tiles, animated-border bento grid, voice box explorer, live pitch meter (on-device),
pacing coach, fear ladder builder (stacking blocks) -> WhatsApp.
"""
import base64, pathlib

HERE = pathlib.Path(__file__).parent
MARK = base64.b64encode((HERE / "../../brand/vocalzz-mark.png").resolve().read_bytes()).decode()
WA = "https://wa.me/919910671188?text="

HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vocalzz online programme · preview 2</title><meta name="robots" content="noindex">
<style>
:root{--bg:#040f1f;--navy:#071b35;--blue:#2f8fdc;--cyan:#5cc8ff;--ok:#2fe39a;--bad:#ff5c63;--txt:#e8f3ff;--mut:#9db8d6}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--txt);font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;line-height:1.5;overflow-x:hidden}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px}
.previewbar{background:#ffd54a;color:#4a3a00;text-align:center;font-size:13px;font-weight:700;padding:6px;position:relative;z-index:5}
#progress{position:fixed;top:0;left:0;height:3px;background:linear-gradient(90deg,var(--cyan),var(--blue));width:0;z-index:20;box-shadow:0 0 12px var(--cyan)}
#net{position:fixed;inset:0;width:100%;height:100%;z-index:0;opacity:.5;pointer-events:none}
main{position:relative;z-index:1}
.nav{display:flex;justify-content:space-between;align-items:center;padding:18px 0}
.brand{display:flex;gap:10px;align-items:center;font-weight:800;letter-spacing:.14em}
.brand img{width:34px;height:34px;border-radius:10px;background:#fff;padding:3px}
.pill{border:1px solid rgba(92,200,255,.4);background:rgba(47,143,220,.12);border-radius:30px;padding:5px 12px;font-size:12.5px;font-weight:700;color:#cfeaff}
/* hero */
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:20px;align-items:center;min-height:560px;padding:30px 0 40px}
h1{font-size:clamp(34px,5.2vw,58px);line-height:1.05;margin:16px 0;letter-spacing:-.02em}
.grad{background:linear-gradient(90deg,#9be3ff,#2f8fdc 60%,#7f7bff);-webkit-background-clip:text;background-clip:text;color:transparent}
.typing{color:var(--cyan);font-weight:700;min-height:28px;font-size:19px}
.typing:after{content:"▍";animation:blink 1s steps(1) infinite;margin-left:2px}@keyframes blink{50%{opacity:0}}
.lead{color:var(--mut);font-size:18px;max-width:540px}
.btn{display:inline-flex;align-items:center;gap:8px;border-radius:14px;padding:14px 20px;font-weight:800;text-decoration:none;border:0;cursor:pointer;font-size:15.5px}
.wa{background:#25d366;color:#04310f}.ghost{background:rgba(255,255,255,.06);color:#fff;border:1px solid rgba(255,255,255,.2)}
.blue{background:var(--blue);color:#fff}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.scene{position:relative;height:460px;perspective:1000px}
.tilt{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .2s ease-out}
.tile{position:absolute;border-radius:20px;padding:14px 16px;background:linear-gradient(150deg,rgba(255,255,255,.12),rgba(255,255,255,.03));
 border:1px solid rgba(140,210,255,.35);backdrop-filter:blur(10px);box-shadow:0 20px 50px -20px rgba(0,0,0,.8),inset 0 0 20px rgba(92,200,255,.08);animation:float 6s ease-in-out infinite}
.tile small{display:block;color:var(--mut);font-size:11.5px;font-weight:600;letter-spacing:.05em;text-transform:uppercase}
.tile b{font-size:22px}
@keyframes float{0%,100%{translate:0 0}50%{translate:0 -14px}}
.t1{left:4%;top:4%;width:210px;transform:translateZ(60px)}.t2{right:2%;top:12%;width:190px;transform:translateZ(110px);animation-delay:-2s}
.t3{left:14%;bottom:8%;width:230px;transform:translateZ(90px);animation-delay:-4s}.t4{right:8%;bottom:2%;width:180px;transform:translateZ(40px);animation-delay:-1s}
.core{position:absolute;left:50%;top:50%;width:210px;height:210px;margin:-105px 0 0 -105px;border-radius:50%;transform:translateZ(0);
 background:radial-gradient(circle,#1d6fc2 0%,#0b2d57 55%,transparent 70%);display:flex;align-items:center;justify-content:center}
.core canvas{width:210px;height:210px}
.mini{height:34px;display:flex;gap:3px;align-items:flex-end;margin-top:6px}.mini i{flex:1;background:var(--cyan);border-radius:2px;animation:eq 1.2s ease-in-out infinite}
@keyframes eq{0%,100%{height:20%}50%{height:100%}}
/* sections */
section{padding:70px 0}
.eyebrow{color:var(--cyan);font-weight:800;font-size:12.5px;letter-spacing:.16em;text-transform:uppercase}
h2{font-size:clamp(26px,3.8vw,40px);margin:8px 0 10px;letter-spacing:-.01em}
.sub{color:var(--mut);max-width:660px;font-size:17px}
.reveal{opacity:0;transform:translateY(30px);transition:opacity .7s,transform .7s}.reveal.in{opacity:1;transform:none}
/* bento */
.bento{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:150px;gap:14px;margin-top:28px}
.bx{position:relative;border-radius:20px;padding:18px;background:#0a2240;overflow:hidden;transition:transform .25s}
.bx:before{content:"";position:absolute;inset:-2px;border-radius:22px;background:conic-gradient(from var(--a,0deg),transparent 0 70%,var(--cyan) 85%,var(--blue) 95%,transparent);animation:spin 5s linear infinite;z-index:-1}
.bx:after{content:"";position:absolute;inset:1.5px;border-radius:19px;background:linear-gradient(160deg,#0c2a4f,#061730);z-index:-1}
.bx{isolation:isolate}.bx:hover{transform:translateY(-6px) rotateX(4deg)}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}@keyframes spin{to{--a:360deg}}
.bx .ic{font-size:26px}.bx b{display:block;font-size:17px;margin-top:6px}.bx span{color:var(--mut);font-size:13.5px}
.w2{grid-column:span 2}.h2{grid-row:span 2}
/* lab panels */
.lab{display:grid;grid-template-columns:1.1fr .9fr;gap:26px;align-items:center;margin-top:24px}
.screen{position:relative;border-radius:24px;background:radial-gradient(circle at 50% 40%,#0f3460,#05152b);border:1px solid rgba(120,200,255,.3);overflow:hidden;box-shadow:0 0 60px -20px rgba(47,143,220,.6)}
.screen canvas{display:block;width:100%}
.hud{position:absolute;left:14px;top:12px;font:700 11px/1.3 ui-monospace,Menlo,monospace;color:#7fd3ff;letter-spacing:.08em}
.hud.r{left:auto;right:14px;text-align:right}
.seg{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.seg button{border-radius:12px;padding:10px 14px;font-weight:800;background:rgba(255,255,255,.06);color:#fff;border:1px solid rgba(140,200,255,.3);cursor:pointer}
.seg button.on{background:var(--blue);box-shadow:0 0 20px rgba(47,143,220,.7)}
.seg button.on.badb{background:var(--bad);box-shadow:0 0 20px rgba(255,92,99,.6)}
.explain{font-size:17px;min-height:80px}.explain b{color:var(--cyan)}
.note{font-size:12.5px;color:#7f9bbb}
/* pacing coach */
.coach{border-radius:24px;background:#0a2240;border:1px solid rgba(120,200,255,.25);padding:26px;margin-top:22px}
.line{font-size:clamp(20px,2.6vw,28px);line-height:1.7;font-weight:600;color:#56718f}
.line span{transition:color .2s,text-shadow .2s}.line span.on{color:#fff;text-shadow:0 0 14px var(--cyan)}
.line span.done{color:#cfe6ff}.line .br{display:inline-block;font-size:13px;color:var(--cyan);border:1px dashed var(--cyan);border-radius:20px;padding:0 8px;margin:0 6px;vertical-align:middle;opacity:.35}
.line .br.on{opacity:1;box-shadow:0 0 14px var(--cyan)}
.line .first{color:#7fd3ff}
.ctrl{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:18px}
input[type=range]{accent-color:var(--cyan);width:180px}
/* ladder */
.ladder{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:24px}
.pool{display:flex;flex-wrap:wrap;gap:10px;align-content:flex-start}
.pool button{border-radius:14px;padding:12px 14px;background:#0c2a4f;color:#fff;border:1px solid rgba(140,200,255,.35);font-weight:700;cursor:pointer;font-size:14.5px}
.pool button.used{opacity:.25;pointer-events:none}
.stack{display:flex;flex-direction:column-reverse;gap:8px;min-height:330px;padding:14px;border-radius:20px;border:1px dashed rgba(120,200,255,.35);background:rgba(6,23,48,.6)}
.blk{border-radius:12px;padding:11px 14px;font-weight:800;color:#04213f;animation:drop .5s cubic-bezier(.2,1.4,.4,1)}
@keyframes drop{from{transform:translateY(-60px) scale(.9);opacity:0}to{transform:none;opacity:1}}
.blk small{float:right;font-weight:700;opacity:.7}
footer{padding:40px 0 100px;color:var(--mut);font-size:14px;border-top:1px solid rgba(255,255,255,.08)}
.sticky{position:fixed;left:12px;right:12px;bottom:12px;display:none;gap:10px;z-index:9}.sticky a{flex:1;justify-content:center}
@media(max-width:860px){.hero,.lab,.ladder{grid-template-columns:1fr}.scene{height:380px}.bento{grid-template-columns:1fr 1fr;grid-auto-rows:140px}
 .w2{grid-column:span 2}.h2{grid-row:span 1}.sticky{display:flex}.nav .pill{display:none}.t1{width:170px}.t3{width:190px}.t2,.t4{width:150px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body>
<div id="progress"></div><canvas id="net"></canvas>
<div class="previewbar">PREVIEW 2 · not live · new interactive ideas · wording and prices to be approved</div>
<main><div class="wrap">
<div class="nav"><div class="brand"><img src="data:image/png;base64,__MARK__" alt="">VOCALZZ</div><span class="pill">● Online programme · All India</span></div>

<div class="hero">
 <div>
  <span class="pill">Stammering · Voice · Clear sounds</span>
  <h1>See how your speech works. <span class="grad">Practise with a plan.</span></h1>
  <div class="typing" id="typing"></div>
  <p class="lead">One-to-one online programme with an RCI-registered speech therapist. Interactive tools, a weekly practice handbook, and real interview practice.</p>
  <div class="btns"><a class="btn wa" href="__WA__[Online Programme] Hi Vocalzz, I'd like to know about the online programme. My city: ">WhatsApp us</a><a class="btn ghost" href="#lab">Open the speech lab →</a></div>
 </div>
 <div class="scene" id="scene"><div class="tilt" id="tilt">
  <div class="core"><canvas id="orb" width="420" height="420"></canvas></div>
  <div class="tile t1"><small>Google rating</small><b>4.9★</b> <span style="color:var(--mut);font-size:13px">130 reviews</span></div>
  <div class="tile t2"><small>Live pitch</small><b id="fakeHz">128 Hz</b><div class="mini"><i></i><i style="animation-delay:-.2s"></i><i style="animation-delay:-.5s"></i><i style="animation-delay:-.8s"></i><i style="animation-delay:-.3s"></i><i style="animation-delay:-.6s"></i></div></div>
  <div class="tile t3"><small>Programme</small><b>15 sessions</b><div style="color:var(--mut);font-size:13px">+ weekly PDF · up to 4 follow-ups</div></div>
  <div class="tile t4"><small>Therapist</small><b style="font-size:17px">RCI · BASLP</b><div style="color:var(--mut);font-size:13px">Hindi &amp; English</div></div>
 </div></div>
</div>

<section class="reveal"><div class="eyebrow">Inside the programme</div><h2>Not a video course. A guided programme.</h2>
<div class="bento">
 <div class="bx w2 h2"><div class="ic">🎙️</div><b>Voice box explorer</b><span>See what happens in your throat during a block, and how an easy start feels different.</span></div>
 <div class="bx"><div class="ic">👅</div><b>Tongue explorer</b><span>Light contact vs hard press</span></div>
 <div class="bx"><div class="ic">📈</div><b>Live pitch meter</b><span>See your voice, on your phone</span></div>
 <div class="bx"><div class="ic">⏱️</div><b>Pacing coach</b><span>Pauses that sound confident</span></div>
 <div class="bx"><div class="ic">🪜</div><b>Fear ladder</b><span>Step by step, easy to hard</span></div>
 <div class="bx w2"><div class="ic">📘</div><b>Weekly practice handbook</b><span>Clear pictures, English / हिंदी / Hinglish</span></div>
 <div class="bx w2"><div class="ic">💼</div><b>Mock interviews &amp; calls</b><span>Practise the moments that matter, with your therapist</span></div>
</div></section>

<section id="lab" class="reveal"><div class="eyebrow">Speech lab · 01</div><h2>Voice box explorer</h2>
<p class="sub">Your vocal folds sit in your throat. Watch the air (blue dots) and the folds in four situations.</p>
<div class="lab"><div class="screen"><span class="hud" id="hudL">MODE: EASY START</span><span class="hud r" id="hudR">AIRFLOW ▲</span><canvas id="vb" width="720" height="560"></canvas></div>
<div><div class="seg" id="vbmodes"><button data-m="breath">Breathing</button><button data-m="easy" class="on">✓ Easy start</button><button data-m="hard">✗ Hard start</button><button data-m="block">✗ Block</button></div>
<p class="explain" id="vbtext"></p><p class="note">Simplified front view of the voice box. In the programme your therapist teaches easy starts step by step.</p></div></div></section>

<section class="reveal"><div class="eyebrow">Speech lab · 02</div><h2>Live pitch meter</h2>
<p class="sub">Say "aaah" or read a line. Your voice draws a live line. It works only on your phone: <b>nothing is recorded or sent</b>.</p>
<div class="lab"><div class="screen"><span class="hud" id="pmode">DEMO</span><span class="hud r" id="phz">— Hz</span><canvas id="pm" width="720" height="400"></canvas></div>
<div><div class="btns"><button class="btn blue" id="mic">🎙️ Use my microphone</button><button class="btn ghost" id="demo">▶ Demo</button></div>
<p class="explain" style="margin-top:16px">Useful for <b>voice practice</b>, e.g. finding a relaxed, natural pitch. For practice only; it's not a test.</p></div></div></section>

<section class="reveal"><div class="eyebrow">Speech lab · 03</div><h2>Pacing coach</h2>
<p class="sub">Read along as each word lights up. Notice the pauses: short pauses make you sound calm and confident in interviews.</p>
<div class="coach"><div class="line" id="line"></div>
<div class="ctrl"><button class="btn blue" id="play">▶ Read with me</button><label class="note">Speed <input type="range" id="spd" min="1" max="3" value="1"> <span id="spdl">Slow</span></label>
<span class="note">Soft first sounds are in light blue.</span></div></div></section>

<section class="reveal"><div class="eyebrow">Speech lab · 04</div><h2>Build your fear ladder</h2>
<p class="sub">Tap situations from <b>easiest</b> to <b>hardest</b>. Your ladder stacks up. We start practice from the bottom step.</p>
<div class="ladder"><div class="pool" id="pool"></div><div><div class="stack" id="stack"></div>
<div class="btns"><button class="btn ghost" id="reset">↺ Reset</button><a class="btn wa" id="sendL" href="#">Send my ladder on WhatsApp</a></div></div></div></section>

<footer>Vocalzz Speech &amp; Audio · Tower E-004, Logix Blossom County, Sector 137, Noida 201304 · WhatsApp us 7 days a week: +91 99106 71188</footer>
</div></main>
<div class="sticky"><a class="btn wa" href="__WA__[Online Programme] Hi Vocalzz, I'd like to know about the online programme. My city: ">WhatsApp</a><a class="btn blue" href="tel:+919910671188">Call</a></div>

<script>
const WA="__WA__",DPR=Math.min(2,devicePixelRatio||1);
/* scroll progress + reveal */
addEventListener('scroll',()=>{const h=document.documentElement;document.getElementById('progress').style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%'});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in')}}),{threshold:.12});document.querySelectorAll('.reveal').forEach(r=>io.observe(r));
/* background network */
(()=>{const c=document.getElementById('net'),x=c.getContext('2d');let P=[];function rs(){c.width=innerWidth*DPR;c.height=innerHeight*DPR;P=Array.from({length:Math.min(70,innerWidth/18)},()=>({x:Math.random()*c.width,y:Math.random()*c.height,vx:(Math.random()-.5)*.3*DPR,vy:(Math.random()-.5)*.3*DPR}))}rs();addEventListener('resize',rs);
(function f(){x.clearRect(0,0,c.width,c.height);for(const p of P){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>c.width)p.vx*=-1;if(p.y<0||p.y>c.height)p.vy*=-1;x.fillStyle='rgba(92,200,255,.6)';x.fillRect(p.x,p.y,2*DPR,2*DPR)}
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const d=Math.hypot(P[i].x-P[j].x,P[i].y-P[j].y);if(d<130*DPR){x.strokeStyle=`rgba(47,143,220,${.25*(1-d/(130*DPR))})`;x.beginPath();x.moveTo(P[i].x,P[i].y);x.lineTo(P[j].x,P[j].y);x.stroke()}}requestAnimationFrame(f)})()})();
/* typing */
(()=>{const L=["Crack the interview.","Make the call.","Say your name with ease.","Speak up in meetings."],el=document.getElementById('typing');let i=0,j=0,del=false;
(function t(){const s=L[i];el.textContent=s.slice(0,j);if(!del&&j<s.length)j++;else if(!del){del=true;return setTimeout(t,1400)}else if(j>0)j--;else{del=false;i=(i+1)%L.length}setTimeout(t,del?35:70)})()})();
/* hero tilt */
(()=>{const s=document.getElementById('scene'),t=document.getElementById('tilt');s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect(),dx=(e.clientX-r.left)/r.width-.5,dy=(e.clientY-r.top)/r.height-.5;t.style.transform=`rotateY(${dx*18}deg) rotateX(${-dy*18}deg)`});
s.addEventListener('pointerleave',()=>t.style.transform='');let a=0;setInterval(()=>{if(!s.matches(':hover')){a+=.02;t.style.transform=`rotateY(${Math.sin(a)*8}deg) rotateX(${Math.cos(a)*5}deg)`}},50);
setInterval(()=>document.getElementById('fakeHz').textContent=(118+Math.round(Math.random()*22))+' Hz',900)})();
/* orb */
(()=>{const c=document.getElementById('orb'),x=c.getContext('2d');let t=0;(function f(){x.clearRect(0,0,420,420);for(let k=0;k<3;k++){x.beginPath();for(let a=0;a<=Math.PI*2+.01;a+=.05){const r=120+Math.sin(a*6+t*(1+k*.4)+k)*10+Math.sin(a*3-t)*6;const px=210+Math.cos(a)*r,py=210+Math.sin(a)*r;a?x.lineTo(px,py):x.moveTo(px,py)}
x.strokeStyle=`rgba(${120+k*40},${200+k*15},255,${.8-k*.2})`;x.lineWidth=3-k*.6;x.shadowColor='#5cc8ff';x.shadowBlur=18;x.stroke()}t+=.03;requestAnimationFrame(f)})()})();

/* ---------- voice box explorer ---------- */
(()=>{const c=document.getElementById('vb'),x=c.getContext('2d'),W=720,H=560,CX=360,FY=300,TL=200,TR=520;
const TXT={breath:"<b>Breathing:</b> the vocal folds are wide open. Air moves in and out freely. No sound.",
easy:"<b>Easy start:</b> air starts flowing <b>first</b>, then the folds come together gently and vibrate. The word begins softly.",
hard:"<b>Hard start:</b> the folds <b>snap shut</b> before the air flows. Pressure builds, then the sound bursts out with force.",
block:"<b>Block:</b> the folds <b>lock tight</b>. Air can't get through, so no sound comes. This is the \"stuck in the throat\" feeling many people describe."};
let mode='easy',t0=performance.now(),gap=120,P=[];
for(let i=0;i<140;i++){const hx=TL+16+Math.random()*(TR-TL-32);P.push({hx,x:hx,y:40+Math.random()*(H-40),s:1+Math.random(),k:i})}
function target(e){const T=(e%3600)/1000;if(mode=='breath')return{g:130,vib:0};
if(mode=='easy')return T<1?{g:120,vib:0}:T<1.6?{g:120-(T-1)/.6*112,vib:0}:{g:8,vib:1};
if(mode=='hard')return T<1.4?{g:0,vib:0,press:T/1.4}:T<1.7?{g:60,vib:0,burst:1}:{g:8,vib:1};
return{g:0,vib:0,press:Math.min(1,T/1.2),lock:1}}
function fold(side,g){const w=(TR-TL)/2-g/2;x.beginPath();if(side<0){x.moveTo(TL,FY-34);x.quadraticCurveTo(TL+w*.6,FY-24,TL+w,FY);x.quadraticCurveTo(TL+w*.6,FY+24,TL,FY+34)}
else{x.moveTo(TR,FY-34);x.quadraticCurveTo(TR-w*.6,FY-24,TR-w,FY);x.quadraticCurveTo(TR-w*.6,FY+24,TR,FY+34)}x.closePath();x.fill();x.stroke()}
(function f(now){const e=now-t0,tg=target(e);gap+=(tg.g-gap)*(tg.burst?.5:.12);let g=gap;if(tg.vib)g=Math.max(0,gap+Math.sin(now/22)*7);
x.clearRect(0,0,W,H);
// tube
const gr=x.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(92,200,255,.05)');gr.addColorStop(1,'rgba(92,200,255,.12)');x.fillStyle=gr;x.fillRect(TL,40,TR-TL,H-40);
x.strokeStyle='rgba(127,211,255,.6)';x.lineWidth=3;x.beginPath();x.moveTo(TL,40);x.lineTo(TL,H);x.moveTo(TR,40);x.lineTo(TR,H);x.stroke();
x.fillStyle='#7fd3ff';x.font='700 18px Inter,sans-serif';x.textAlign='center';x.fillText('▲ towards mouth',CX,30);x.fillText('from lungs',CX,H-12);
// pressure glow
if(tg.press){const pg=x.createRadialGradient(CX,FY+70,10,CX,FY+70,170);pg.addColorStop(0,`rgba(255,92,99,${.55*tg.press})`);pg.addColorStop(1,'rgba(255,92,99,0)');x.fillStyle=pg;x.fillRect(TL,FY,TR-TL,H-FY)}
// particles
for(const p of P){const open=g>6,stop=FY+30+(p.k%9)*11;
 if(open||p.y>stop){p.y-=p.s*(tg.burst?7:(mode=='breath'?2.6:2))}else{p.y=stop}
 const sq=Math.max(.04,g/(TR-TL));
 if(p.y>FY+40)p.x=p.hx;else if(p.y>FY-40)p.x=CX+(p.hx-CX)*sq;else p.x=CX+(p.hx-CX)*Math.min(1,sq+(FY-40-p.y)/160);
 if(p.y<40){p.y=H;p.hx=TL+16+Math.random()*(TR-TL-32);p.x=p.hx}
 x.fillStyle=(tg.lock||tg.press)&&p.y>FY?'rgba(255,140,145,.95)':'rgba(92,200,255,.95)';x.beginPath();x.arc(p.x,p.y,4,0,7);x.fill()}
// folds
x.fillStyle=tg.lock||tg.press?'#ff7a80':'#f08e9b';x.strokeStyle='#ffd0d6';x.lineWidth=2;x.shadowColor=tg.lock||tg.press?'#ff5c63':'#5cc8ff';x.shadowBlur=20;fold(-1,g);fold(1,g);x.shadowBlur=0;
// sound waves
if(tg.vib){for(let k=0;k<4;k++){const r=((now/8+k*40)%160);x.strokeStyle=`rgba(127,211,255,${1-r/160})`;x.lineWidth=3;x.beginPath();x.arc(CX,FY-30,r,Math.PI*1.15,Math.PI*1.85);x.stroke()}}
x.fillStyle='#cfeaff';x.font='600 16px Inter,sans-serif';x.textAlign='left';x.fillText('vocal folds',TR+12,FY+6);
document.getElementById('hudR').textContent=tg.vib?'VOICE ON ◉':(g>6?'AIRFLOW ▲':'AIR STOPPED ■');
requestAnimationFrame(f)})(performance.now());
const btns=document.querySelectorAll('#vbmodes button');function set(m){mode=m;t0=performance.now();btns.forEach(b=>{b.className=b.dataset.m==m?('on'+(m=='hard'||m=='block'?' badb':'')):''});
document.getElementById('vbtext').innerHTML=TXT[m];document.getElementById('hudL').textContent='MODE: '+({breath:'BREATHING',easy:'EASY START',hard:'HARD START',block:'BLOCK'})[m]}
btns.forEach(b=>b.onclick=()=>set(b.dataset.m));set('easy')})();

/* ---------- pitch meter ---------- */
(()=>{const c=document.getElementById('pm'),x=c.getContext('2d'),W=720,H=400;let hist=[],src='demo',an,buf,ac,ph=0;
function y(hz){return H-30-(Math.log2(hz/60)/Math.log2(400/60))*(H-70)}
function grid(){x.strokeStyle='rgba(127,211,255,.12)';x.fillStyle='rgba(127,211,255,.6)';x.font='12px ui-monospace,monospace';
[80,120,160,220,300].forEach(h=>{x.beginPath();x.moveTo(50,y(h));x.lineTo(W,y(h));x.stroke();x.fillText(h+' Hz',4,y(h)+4)})}
function detect(){an.getFloatTimeDomainData(buf);let rms=0;for(const v of buf)rms+=v*v;rms=Math.sqrt(rms/buf.length);if(rms<.012)return 0;
let best=0,bo=-1;const sr=ac.sampleRate;for(let o=Math.floor(sr/400);o<Math.floor(sr/60);o++){let s=0;for(let i=0;i<buf.length-o;i++)s+=buf[i]*buf[i+o];if(s>best){best=s;bo=o}}return bo>0?sr/bo:0}
(function f(){let hz=0;if(src=='mic'&&an)hz=detect();else{ph+=.03;const on=Math.sin(ph*.7)>-.4;hz=on?125+Math.sin(ph)*18+Math.sin(ph*3.1)*6:0}
hist.push(hz);if(hist.length>220)hist.shift();x.clearRect(0,0,W,H);grid();
x.lineWidth=4;x.strokeStyle='#5cc8ff';x.shadowColor='#5cc8ff';x.shadowBlur=14;x.beginPath();let pen=false;
hist.forEach((h,i)=>{const px=50+i*((W-60)/220);if(h>0){pen?x.lineTo(px,y(h)):x.moveTo(px,y(h));pen=true}else pen=false});x.stroke();x.shadowBlur=0;
const last=hist.filter(h=>h>0).slice(-5);document.getElementById('phz').textContent=last.length?Math.round(last.reduce((a,b)=>a+b)/last.length)+' Hz':'— Hz';requestAnimationFrame(f)})();
document.getElementById('demo').onclick=()=>{src='demo';document.getElementById('pmode').textContent='DEMO'};
document.getElementById('mic').onclick=async()=>{try{const s=await navigator.mediaDevices.getUserMedia({audio:true});ac=new AudioContext();an=ac.createAnalyser();an.fftSize=2048;buf=new Float32Array(an.fftSize);
ac.createMediaStreamSource(s).connect(an);src='mic';document.getElementById('pmode').textContent='LIVE · ON DEVICE'}catch(e){document.getElementById('pmode').textContent='MIC NOT AVAILABLE · DEMO'}}})();

/* ---------- pacing coach ---------- */
(()=>{const S="Hello, | my name is Aman. | I finished my degree in commerce, | and I am excited | about this role.";
const line=document.getElementById('line');const toks=[];S.split(' ').forEach(w=>{if(w=='|'){const b=document.createElement('span');b.className='br';b.textContent='pause';line.appendChild(b);toks.push(b)}
else{const sp=document.createElement('span');const prev=toks[toks.length-1];if(!prev||prev.className=='br'){sp.innerHTML='<span class="first">'+w[0]+'</span>'+w.slice(1)}else sp.textContent=w;line.appendChild(sp);line.appendChild(document.createTextNode(' '));toks.push(sp)}});
const sp=document.getElementById('spd'),lab=document.getElementById('spdl');sp.oninput=()=>lab.textContent=['Slow','Comfortable','Brisk'][sp.value-1];let run=null;
document.getElementById('play').onclick=function(){if(run){clearTimeout(run);run=null;this.textContent='▶ Read with me';toks.forEach(t=>t.classList.remove('on','done'));return}
this.textContent='■ Stop';let i=0;const base=[560,420,320][sp.value-1];
(function step(){toks.forEach((t,k)=>{t.classList.toggle('on',k==i);t.classList.toggle('done',k<i)});if(i>=toks.length){document.getElementById('play').textContent='↺ Again';run=null;return}
const isP=toks[i].className.includes('br');i++;run=setTimeout(step,isP?base*2.2:base)})()}})();

/* ---------- fear ladder ---------- */
(()=>{const items=["Ordering food","Saying my name","Answering in class","Asking a stranger for directions","Phone call to a friend","Calling customer care","Group discussion","Presentation","Job interview"];
const pool=document.getElementById('pool'),stack=document.getElementById('stack'),cols=['#5cc8ff','#4fb6f6','#45a4ec','#3c94e2','#4a86e0','#6a7fe0','#8a79dc','#ac73d6','#cf6dc9'];let order=[];
function draw(){pool.innerHTML='';items.forEach(t=>{const b=document.createElement('button');b.textContent=t;if(order.includes(t))b.className='used';b.onclick=()=>{order.push(t);add(t);draw()};pool.appendChild(b)})}
function add(t){const d=document.createElement('div');d.className='blk';const n=order.length;d.style.background=cols[n-1];d.style.width=(100-(n-1)*4)+'%';d.innerHTML=t+'<small>Step '+n+'</small>';stack.appendChild(d);
document.getElementById('sendL').href=WA+encodeURIComponent('[Online Programme · Fear ladder] Hi Vocalzz, my ladder (easy → hard): '+order.join(' → ')+'. My city: ')}
document.getElementById('reset').onclick=()=>{order=[];stack.innerHTML='';draw()};draw()})();
</script></body></html>"""

out = HERE / "online-programme-preview-2.html"
out.write_text(HTML.replace("__MARK__", MARK).replace("__WA__", WA), encoding="utf-8")
print(out)
