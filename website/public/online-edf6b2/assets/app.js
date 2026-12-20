{

const WA="https://wa.me/919910671188?text=";
let cur=null,stop=[];
const P=window.PAGE,LANGS=["en","hi","hl"];
let lang=(new URLSearchParams(location.search).get("lang")||(()=>{try{return localStorage.getItem("vz-lang")}catch(e){}})()||"en");if(!LANGS.includes(lang))lang="en";
const T=k=>(P.L[lang]&&P.L[lang][k]!=null)?P.L[lang][k]:P.L.en[k];
const loop=fn=>{let on=true,r;const t=now=>{if(!on)return;fn(now);r=requestAnimationFrame(t)};r=requestAnimationFrame(t);stop.push(()=>{on=false;cancelAnimationFrame(r)})};
const every=(fn,ms)=>{const h=setInterval(fn,ms);stop.push(()=>clearInterval(h))};
const later=(fn,ms)=>{const h=setTimeout(fn,ms);stop.push(()=>clearTimeout(h));return h};
const acc=()=>getComputedStyle(document.getElementById("stage")||document.body).getPropertyValue("--acc2").trim()||"#2f8fdc";
const guide=(steps,good)=>`<div class="tg"><ol>${steps.map(x=>`<li>${x}</li>`).join("")}</ol>${good?`<p class="tg-ok">✅ ${good}</p>`:""}</div>`;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

/* ---------- microphone (real, on-device) ---------- */
let MIC=null;
async function mic(){if(MIC)return MIC;if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia)throw new Error("nomic");
 const st=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}});
 const ac=new (window.AudioContext||window.webkitAudioContext)();await ac.resume();const an=ac.createAnalyser();an.fftSize=2048;an.smoothingTimeConstant=0;
 ac.createMediaStreamSource(st).connect(an);MIC={st,ac,an,buf:new Float32Array(2048),fb:new Uint8Array(an.frequencyBinCount)};return MIC}
function micOff(){if(MIC){MIC.st.getTracks().forEach(t=>t.stop());try{MIC.ac.close()}catch(e){}MIC=null}}
function rms(){const m=MIC;if(!m)return 0;m.an.getFloatTimeDomainData(m.buf);let r=0;for(const v of m.buf)r+=v*v;return Math.sqrt(r/m.buf.length)}
/* pitch by the YIN method (de Cheveigné & Kawahara 2002): fewer octave mistakes than plain autocorrelation */
function pitch(){const m=MIC;if(!m)return 0;const b=m.buf;m.an.getFloatTimeDomainData(b);let r=0;for(const v of b)r+=v*v;if(Math.sqrt(r/b.length)<.008)return 0;
 const sr=m.ac.sampleRate,tMin=Math.floor(sr/400),tMax=Math.min(Math.floor(sr/60),b.length>>1),Wn=b.length-tMax;const d=new Float32Array(tMax+1);
 for(let t=1;t<=tMax;t++){let s=0;for(let j=0;j<Wn;j+=2){const q=b[j]-b[j+t];s+=q*q}d[t]=s}
 let run=0,tau=-1,bestV=1,bestT=-1;const c=new Float32Array(tMax+1);c[0]=1;for(let t=1;t<=tMax;t++){run+=d[t];c[t]=run?d[t]*t/run:1}
 for(let t=tMin;t<=tMax;t++){if(c[t]<bestV){bestV=c[t];bestT=t}if(c[t]<.15){while(t+1<=tMax&&c[t+1]<c[t])t++;tau=t;break}}
 if(tau<0){if(bestV<.3)tau=bestT;else return 0}
 const x0=c[tau-1]??c[tau],x2=c[tau+1]??c[tau],den=x0+x2-2*c[tau],sh=den?(x0-x2)/(2*den):0;return sr/(tau+(Math.abs(sh)<1?sh:0))}
const micMsg=e=>e&&e.name==="NotAllowedError"?"Microphone permission was blocked. Allow it in the browser's site settings and tap again.":"Microphone isn't available here. Open the page on vocalzz.com in Chrome or Safari.";


const D={};
D.tongue=el=>{const P={rest:{tip:[66,142],m:[132,132],b:[132,152,196]},
 T:{l:"T / D",tip:[80,99],m:[128,128],b:[128,148,190],c:[80,99],ok:"Tongue tip <b>taps lightly</b> behind the top teeth, then lets go. Air keeps flowing.",bad:"Tongue <b>presses hard</b>. Air gets stuck: a block."},
 P:{l:"त / द",tip:[63,110],m:[126,126],b:[126,146,188],c:[62,110],ok:"Hindi त, द: tip <b>touches lightly</b> on the back of the top teeth.",bad:"Tip <b>pushes hard</b> on the teeth. Jaw tightens."},
 R:{l:"ट / ड",tip:[100,90],m:[124,124],b:[124,144,186],c:[100,89],ok:"Hindi ट, ड: tip lifts <b>further back</b> with a soft touch.",bad:"Tip <b>jams</b> into the roof."},
 K:{l:"K / G",tip:[66,140],m:[130,112],b:[88,104,170],c:[205,90],ok:"The <b>back</b> of the tongue touches the soft roof gently.",bad:"Back of the tongue <b>locks</b>: a stuck throat feeling."},
 S:{l:"S",tip:[74,110],m:[120,120],b:[120,140,184],c:[79,103],air:2,ok:"Tip <b>close to</b> the ridge, not touching. Thin air flows.",bad:"Tongue <b>squeezes</b> the ridge. No air, the S gets stuck."}};
 const tp=(p,h)=>{const[tx,ty]=p.tip;let m=p.m.slice(),b=p.b.slice();if(h){m=m.map(v=>v-16);b=b.map((v,i)=>i<2?v-10:v)}return[64,214,64,184,tx-8,ty+18,tx,ty,tx+14,ty-6,110,m[0],160,m[1],205,b[0],232,b[1],236,b[2]]};
 const pd=a=>`M${a[0]},${a[1]} C${a[2]},${a[3]} ${a[4]},${a[5]} ${a[6]},${a[7]} C${a[8]},${a[9]} ${a[10]},${a[11]} ${a[12]},${a[13]} C${a[14]},${a[15]} ${a[16]},${a[17]} ${a[18]},${a[19]} L236,240 L64,240 Z`;
 el.innerHTML=`${guide(["Tap a sound, for example <b>T / D</b>.","Tap <b>✗ Hard press</b>: the tongue pushes and the air stops.","Tap <b>✓ Light contact</b>, then say “ta-ta-ta” yourself with the same feather-light touch."],"The sound comes out easily and the air never stops.")}<div class="two"><div><p class="tx-cap">👄 <b>Side view of the mouth</b>, as if the head is cut in half. <b>Lips on the left</b>, throat on the right.</p><svg viewBox="-128 0 480 252" id="mo" style="width:100%;background:#071c36;border-radius:14px"><defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#7fd3ff"/></marker></defs>
 <style>.tl{font:700 17px Inter,system-ui,sans-serif;paint-order:stroke;stroke:#071c36;stroke-width:4px}</style>
 <text x="-122" y="20" class="tl" fill="#9fc6ee">◀ FRONT (face)</text><text x="346" y="20" text-anchor="end" class="tl" fill="#9fc6ee">BACK ▶</text>
 <path d="M52,30 C44,40 14,58 5,74 C1,82 8,88 16,88 L14,97 Q28,86 52,91 Z" fill="#1d4d80"/>
 <path d="M52,20 L250,20 L250,124 L226,124 C228,106 222,92 205,86 C165,76 105,84 82,97 C76,93 70,94 62,99 L52,99 Z" fill="#1d4d80"/><path d="M62,99 C70,94 76,93 82,97 C105,84 165,76 205,86 C222,92 228,108 224,124" fill="none" stroke="#7fd3ff" stroke-width="4"/>
 <rect x="252" y="20" width="48" height="232" fill="#1d4d80"/><path d="M20,150 Q30,205 64,252 L64,156 L52,156 Z" fill="#1d4d80"/><path id="tg" fill="#ff7a8c" stroke="#ffe0e5" stroke-width="2.5"/>
 <text x="150" y="234" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-weight="800" font-size="22" fill="#7a1d2b" letter-spacing="2">TONGUE</text>
 <path d="M52,95 L62,95 L62,121 Q57,128 52,121 Z" fill="#fff" stroke="#c9d6e3"/><path d="M52,134 Q57,127 62,134 L62,157 L52,157 Z" fill="#fff" stroke="#c9d6e3"/><path d="M14,97 Q28,86 52,91 L53,114 Q34,118 18,110 Z" fill="#ff9a9a" stroke="#ffd0d0"/><path d="M18,139 Q34,132 53,135 L53,154 Q30,163 16,152 Z" fill="#ff9a9a" stroke="#ffd0d0"/>
 <line x1="-4" y1="92" x2="22" y2="101" stroke="#ffb3b3" stroke-width="1.5" opacity=".8"/><circle cx="22" cy="101" r="3" fill="#ffb3b3"/><text x="-8" y="97" text-anchor="end" class="tl" fill="#ffb3b3">Upper lip</text><line x1="-4" y1="121" x2="57" y2="118" stroke="#ffffff" stroke-width="1.5" opacity=".8"/><circle cx="57" cy="118" r="3" fill="#ffffff"/><text x="-8" y="126" text-anchor="end" class="tl" fill="#ffffff">Top teeth</text><line x1="-4" y1="146" x2="57" y2="141" stroke="#ffffff" stroke-width="1.5" opacity=".8"/><circle cx="57" cy="141" r="3" fill="#ffffff"/><text x="-8" y="151" text-anchor="end" class="tl" fill="#ffffff">Bottom teeth</text><line x1="-4" y1="172" x2="24" y2="151" stroke="#ffb3b3" stroke-width="1.5" opacity=".8"/><circle cx="24" cy="151" r="3" fill="#ffb3b3"/><text x="-8" y="177" text-anchor="end" class="tl" fill="#ffb3b3">Lower lip</text><line x1="96" y1="40" x2="82" y2="96" stroke="#9fe0ff" stroke-width="1.5" opacity=".8"/><circle cx="82" cy="96" r="3" fill="#9fe0ff"/><text x="100" y="45" text-anchor="start" class="tl" fill="#9fe0ff">Gum ridge</text><line x1="170" y1="64" x2="160" y2="82" stroke="#9fe0ff" stroke-width="1.5" opacity=".8"/><circle cx="160" cy="82" r="3" fill="#9fe0ff"/><text x="150" y="62" text-anchor="start" class="tl" fill="#9fe0ff">Roof of mouth</text><line x1="262" y1="96" x2="222" y2="102" stroke="#9fe0ff" stroke-width="1.5" opacity=".8"/><circle cx="222" cy="102" r="3" fill="#9fe0ff"/><text x="266" y="101" text-anchor="start" class="tl" fill="#9fe0ff">Soft roof</text><line x1="262" y1="196" x2="244" y2="196" stroke="#9fe0ff" stroke-width="1.5" opacity=".8"/><circle cx="244" cy="196" r="3" fill="#9fe0ff"/><text x="266" y="201" text-anchor="start" class="tl" fill="#9fe0ff">Throat</text>
 <circle id="ct" r="12" fill="none" stroke-width="4"/><path id="air" fill="none" stroke="#7fd3ff" stroke-width="3.5" stroke-dasharray="7 6" marker-end="url(#ar)"><animate attributeName="stroke-dashoffset" from="26" to="0" dur=".7s" repeatCount="indefinite"/></path>
 <g id="x" stroke="#ff6b6f" stroke-width="5" stroke-linecap="round" opacity="0"><path d="M100,150 l18,18 M118,150 l-18,18"/></g><text id="xt2" x="82" y="192" class="tl" fill="#ff8a8d" opacity="0">Air stuck!</text></svg>
 <div class="tx-key"><span><i style="background:#ff7a8c"></i>Tongue</span><span><i style="background:#ff9a9a"></i>Lips</span><span><i style="background:#fff"></i>Teeth</span><span><i class="ring" style="border-color:#4ee39b"></i>Light touch</span><span><i class="ring" style="border-color:#ff6b6f"></i>Pressing too hard</span><span><i class="dash"></i>Air flowing out</span></div><div class="row" style="margin-top:8px"><button class="chip" id="txf">⤢ Enlarge picture</button><span class="tx-rot">Turn your phone sideways for the biggest view</span></div></div>
 <div><div class="row" id="snd">${["T","P","R","K","S"].map(k=>`<button class="chip${k==="T"?" on":""}" data-k="${k}">${P[k].l}</button>`).join("")}</div>
 <div class="row" style="margin-top:8px" id="md"><button class="chip" data-m="bad">✗ Hard press</button><button class="chip on" data-m="ok">✓ Light contact</button></div><p class="explain" id="ex"></p></div></div>`;
 el.querySelector("#txf").onclick=function(){const on=el.classList.toggle("tx-full");this.textContent=on?"✕ Close":"⤢ Enlarge picture";if(on)el.scrollTop=0};
 let k="T",mode="ok",now=tp(P.rest,false);
 const run=()=>{const p=P[k],h=mode==="bad",to=tp(p,h),from=now.slice(),t0=performance.now(),tg=el.querySelector("#tg");
  const f=t=>{const q=Math.min(1,(t-t0)/600),e=q<.5?2*q*q:1-((-2*q+2)**2)/2;now=from.map((v,i)=>v+(to[i]-v)*e);tg.setAttribute("d",pd(now));if(q<1&&cur==="tongue")requestAnimationFrame(f)};requestAnimationFrame(f);
  const ct=el.querySelector("#ct");ct.setAttribute("cx",p.c[0]);ct.setAttribute("cy",p.c[1]);ct.setAttribute("stroke",h?"#ff6b6f":"#4ee39b");
  el.querySelector("#air").setAttribute("d",h?"":(p.air===2?"M244,228 L244,160 C244,118 205,106 150,106 C108,106 88,104 79,104 C67,108 60,124 10,126":"M244,228 L244,165 C244,126 205,116 150,116 C112,116 96,114 86,115 C74,118 62,124 10,124"));
  el.querySelector("#x").setAttribute("opacity",h?1:0);el.querySelector("#xt2").setAttribute("opacity",h?1:0);el.querySelector("#ex").innerHTML=h?p.bad:p.ok};
 el.querySelector("#snd").onclick=e=>{const b=e.target.closest(".chip");if(!b)return;k=b.dataset.k;el.querySelectorAll("#snd .chip").forEach(c=>c.classList.toggle("on",c===b));run()};
 el.querySelector("#md").onclick=e=>{const b=e.target.closest(".chip");if(!b)return;mode=b.dataset.m;el.querySelectorAll("#md .chip").forEach(c=>c.classList.toggle("on",c===b));run()};
 later(run,200)};

D.vbox=el=>{const TX={breath:"<b>Breathing:</b> folds wide open, air moves freely.",easy:"<b>Easy start:</b> air flows first, then the folds close gently and vibrate.",hard:"<b>Hard start:</b> folds snap shut first. Pressure builds, then the sound bursts out.",block:"<b>Block:</b> folds lock tight. Air can't pass, so no sound comes. (A block can also happen at the lips or tongue.)"};
 el.innerHTML=`${guide(["Tap <b>✓ Easy start</b> and watch: air moves first, then the voice starts gently.","Tap <b>✗ Hard start</b> and <b>✗ Block</b> to see the throat squeeze shut.","Try it: hand on your throat, breathe out a soft “h”, then say “aaa” gently."],"No push or click in the throat at the start of the sound.")}<canvas id="vb" width="720" height="520"></canvas><div class="row" id="vm" style="margin-top:10px"><button class="chip" data-m="breath">Breathing</button><button class="chip on" data-m="easy">✓ Easy start</button><button class="chip" data-m="hard">✗ Hard start</button><button class="chip" data-m="block">✗ Block</button></div><p class="explain" id="vt"></p>`;
 const c=el.querySelector("#vb"),x=c.getContext("2d"),W=720,H=520,CX=360,FY=280,TL=200,TR=520;let mode="easy",t0=performance.now(),gap=120;const P=[];
 for(let i=0;i<140;i++){const hx=TL+16+Math.random()*(TR-TL-32);P.push({hx,x:hx,y:40+Math.random()*(H-40),s:1+Math.random(),k:i})}
 const tgt=e=>{const T=(e%3600)/1000;if(mode==="breath")return{g:130};if(mode==="easy")return T<1?{g:120}:T<1.6?{g:120-(T-1)/.6*112}:{g:8,vib:1};if(mode==="hard")return T<1.4?{g:0,press:T/1.4}:T<1.7?{g:60,burst:1}:{g:8,vib:1};return{g:0,press:Math.min(1,T/1.2),lock:1}};
 const fold=(s,g)=>{const w=(TR-TL)/2-g/2;x.beginPath();if(s<0){x.moveTo(TL,FY-34);x.quadraticCurveTo(TL+w*.6,FY-24,TL+w,FY);x.quadraticCurveTo(TL+w*.6,FY+24,TL,FY+34)}else{x.moveTo(TR,FY-34);x.quadraticCurveTo(TR-w*.6,FY-24,TR-w,FY);x.quadraticCurveTo(TR-w*.6,FY+24,TR,FY+34)}x.closePath();x.fill();x.stroke()};
 loop(now=>{const tg=tgt(now-t0);gap+=(tg.g-gap)*(tg.burst?.5:.12);let g=tg.vib?Math.max(0,gap+Math.sin(now/22)*7):gap;const a2=acc();x.clearRect(0,0,W,H);
  x.fillStyle="rgba(92,200,255,.08)";x.fillRect(TL,30,TR-TL,H-30);x.strokeStyle="rgba(127,211,255,.6)";x.lineWidth=3;x.beginPath();x.moveTo(TL,30);x.lineTo(TL,H);x.moveTo(TR,30);x.lineTo(TR,H);x.stroke();
  x.fillStyle="#7fd3ff";x.font="700 18px Inter,sans-serif";x.textAlign="center";x.fillText("▲ towards mouth",CX,22);x.fillText("from lungs",CX,H-10);
  if(tg.press){const pg=x.createRadialGradient(CX,FY+70,10,CX,FY+70,170);pg.addColorStop(0,`rgba(255,92,99,${.55*tg.press})`);pg.addColorStop(1,"rgba(255,92,99,0)");x.fillStyle=pg;x.fillRect(TL,FY,TR-TL,H-FY)}
  for(const p of P){const open=g>6,stop=FY+30+(p.k%9)*11;if(open||p.y>stop)p.y-=p.s*(tg.burst?7:mode==="breath"?2.6:2);else p.y=stop;const sq=Math.max(.04,g/(TR-TL));
   if(p.y>FY+40)p.x=p.hx;else if(p.y>FY-40)p.x=CX+(p.hx-CX)*sq;else p.x=CX+(p.hx-CX)*Math.min(1,sq+(FY-40-p.y)/160);if(p.y<34){p.y=H;p.hx=TL+16+Math.random()*(TR-TL-32);p.x=p.hx}
   x.fillStyle=(tg.lock||tg.press)&&p.y>FY?"rgba(255,140,145,.95)":a2;x.beginPath();x.arc(p.x,p.y,4,0,7);x.fill()}
  x.fillStyle=tg.lock||tg.press?"#ff7a80":"#f08e9b";x.strokeStyle="#ffd0d6";x.lineWidth=2;x.shadowColor=tg.lock||tg.press?"#ff5c63":a2;x.shadowBlur=20;fold(-1,g);fold(1,g);x.shadowBlur=0;
  if(tg.vib)for(let k=0;k<4;k++){const r=(now/8+k*40)%160;x.strokeStyle=`rgba(127,211,255,${1-r/160})`;x.lineWidth=3;x.beginPath();x.arc(CX,FY-30,r,Math.PI*1.15,Math.PI*1.85);x.stroke()}
  x.fillStyle="#cfeaff";x.font="600 16px Inter,sans-serif";x.textAlign="left";x.fillText("vocal folds",TR+10,FY+6)});
 const set=m=>{mode=m;t0=performance.now();el.querySelectorAll("#vm .chip").forEach(b=>b.classList.toggle("on",b.dataset.m===m));el.querySelector("#vt").innerHTML=TX[m]};set("easy");
 el.querySelector("#vm").onclick=e=>{const b=e.target.closest(".chip");if(b)set(b.dataset.m)}};

D.breath=el=>{const WD=["Hello","I am ready","Okay","Yes, please","My name is …","Good morning"];
 el.innerHTML=`${guide(["Tap <b>Start</b> and follow the 3 steps under the circle.","Take a <b>normal</b> breath. No need for a big one.","Let a little air out (a soft “hhh”), then say the word <b>gently</b> as the circle shrinks."],"The word starts softly, with no push or squeeze in the throat.")}<div class="orbwrap"><div class="orb" id="orb"></div></div><div class="orbtxt" id="ot">Press start</div><div class="orbw" id="ow">Words: Hello · I am ready · Okay · Yes, please · My name is …</div><div class="row" style="justify-content:center;margin-top:12px"><button class="btn pri" id="go">▶ Start</button></div>`;
 const orb=el.querySelector("#orb"),ot=el.querySelector("#ot"),ow=el.querySelector("#ow");let run=false,h=[],n=0;
 const go=(sc,ms)=>{orb.style.transition="transform "+ms+"ms ease-in-out";orb.style.transform="scale("+sc+")"};
 const cycle=()=>{if(!run)return;const w=WD[n++%WD.length];ow.innerHTML="Word "+((n-1)%WD.length+1)+" of "+WD.length+": <b>"+w+"</b>";ot.textContent="1 · Breathe in normally…";go(1.5,2400);
  h.push(later(()=>{ot.textContent="2 · Let a little air out: hhh…";go(1.38,1100)},2500));
  h.push(later(()=>{ot.innerHTML="3 · Say it gently: “"+w+"”";go(1,2600)},3700));
  h.push(later(cycle,7600))};
 el.querySelector("#go").onclick=function(){run=!run;this.textContent=run?"■ Stop":"▶ Start";if(run)cycle();else{h.forEach(clearTimeout);h=[];go(1,600);ot.textContent="Press start"}};stop.push(()=>{run=false})};
D.pace=el=>{const LN={iv:["Interview","Hello, | my name is Aman. | I finished my degree in commerce, | and I am excited | about this role."],ph:["Phone call","Good evening, | this is Aman. | I am calling | about the job | I applied for."],ds:["Asking the way","Excuse me, | could you tell me | the way | to the metro station?"]};let ln0="iv";
 el.innerHTML=`${guide(["Pick a line and a speed. Start with <b>Slow</b>.","Tap <b>Read with me</b> and say each word out loud as it lights up.","At each <b>pause</b> bubble, stop for a moment, then go on gently."],"You finish the line smoothly, without rushing.")}<div class="row" id="lc">${Object.entries(LN).map(([k,v])=>`<button class="chip${k===ln0?" on":""}" data-l="${k}">${v[0]}</button>`).join("")}</div><div class="line" id="ln" style="margin-top:10px"></div><div class="row" style="margin-top:14px"><button class="btn pri" id="pl">▶ Read with me</button><label style="color:var(--mut);font-size:14px">Speed <input type="range" id="sp" min="1" max="3" value="1" style="accent-color:var(--cyan)"> <span id="spl">Slow</span></label></div>`;
 const ln=el.querySelector("#ln");let tk=[],r=null;
 const build=()=>{ln.innerHTML="";tk=[];LN[ln0][1].split(" ").forEach(w=>{const sp=document.createElement("span");if(w==="|"){sp.className="br";sp.textContent="pause"}else sp.textContent=w;ln.appendChild(sp);ln.appendChild(document.createTextNode(" "));tk.push(sp)})};
 const halt=()=>{if(r){clearTimeout(r);r=null}el.querySelector("#pl").textContent="▶ Read with me";tk.forEach(t=>t.classList.remove("on","done"))};
 el.querySelector("#lc").onclick=e=>{const b=e.target.closest(".chip");if(!b)return;ln0=b.dataset.l;el.querySelectorAll("#lc .chip").forEach(c=>c.classList.toggle("on",c===b));halt();build()};
 const sp=el.querySelector("#sp");sp.oninput=()=>el.querySelector("#spl").textContent=["Slow","Medium","Natural"][sp.value-1];build();
 el.querySelector("#pl").onclick=function(){if(r){halt();return}this.textContent="■ Stop";let i=0;const base=[560,420,320][sp.value-1];
  const st=()=>{tk.forEach((t,k)=>{t.classList.toggle("on",k===i);t.classList.toggle("done",k<i)});if(i>=tk.length){el.querySelector("#pl").textContent="↺ Again";r=null;return}const p=tk[i].className==="br";i++;r=later(st,p?base*2.2:base)};st()}};
D.warm=el=>{const PARTS=[["0–15 s","Your name and where you're from"],["15–30 s","What you studied or do now"],["30–45 s","One strength, with a small example"],["45–60 s","Why you want this job"]],TIPS=["Start with your name, slowly and softly.","Pause after each sentence. Pauses sound confident.","Light touch on the first sound of each sentence.","Finish strong, then smile."];
 el.innerHTML=`${guide(["Read the 4 parts below and think of one line for each.","Tap <b>Start</b> and answer out loud. The list moves every 15 seconds.","Speak slowly and pause between parts. A stuck word is fine: just carry on."],"You cover all 4 parts in about a minute.")}<div class="row" style="gap:22px;align-items:center"><div class="ring"><svg width="170" height="170"><circle cx="85" cy="85" r="74" stroke="rgba(255,255,255,.1)" stroke-width="12" fill="none"/><circle id="arc" cx="85" cy="85" r="74" stroke="var(--acc2)" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="465" stroke-dashoffset="0"/></svg><div class="t" id="sec">60</div></div>
 <div style="flex:1;min-width:220px"><div style="font-size:22px;font-weight:800">“Tell me about yourself.”</div><ul class="wparts" id="wp">${PARTS.map(([a,b])=>`<li><i>${a}</i>${b}</li>`).join("")}</ul><p class="explain" id="tip" style="min-height:0">💡 ${TIPS[0]}</p><button class="btn pri" id="go">▶ Start</button></div></div>`;
 const mark=k=>el.querySelectorAll("#wp li").forEach((li,j)=>{li.classList.toggle("on",j===k);li.classList.toggle("done",j<k)});
 let h=null;el.querySelector("#go").onclick=function(){if(h){clearInterval(h);h=null;this.textContent="▶ Start";mark(-1);return}let s=60;this.textContent="■ Stop";mark(0);
  h=setInterval(()=>{s--;const k=Math.min(3,Math.floor((60-s)/15));el.querySelector("#sec").textContent=s;el.querySelector("#arc").style.strokeDashoffset=465*(1-s/60);mark(k);el.querySelector("#tip").textContent="💡 "+TIPS[k];if(s<=0){clearInterval(h);h=null;mark(4);el.querySelector("#tip").textContent="✅ Done! Try it again and make it a little smoother.";el.querySelector("#go").textContent="↺ Again"}},1000);stop.push(()=>clearInterval(h))}};
D.phone=el=>{const C=[["Hello, am I speaking with you about the interview?","Yes, this is [your name]. Good evening.","Light touch on the first sound of ‘Yes’."],["We'd like to schedule your interview. Is Tuesday at 11 okay?","Yes, Tuesday at 11 works for me.","Pause after ‘Yes’. Pauses sound calm."],["Great. Could you confirm your email?","Sure. It's [your email].","Easy start on ‘Sure’: air first, then voice."],["Thank you. See you on Tuesday.","Thank you so much. Have a good day.","Smile as you say it. Your voice sounds warmer."]];
 el.innerHTML=`${guide(["Tap the <b>green button</b> to answer the call.","Read the <b>You:</b> line out loud, using the tip under it.","Tap <b>I said it →</b> for the next line, or tick the mic box to move on by itself."],"You get through the whole call, even if a word gets stuck. That is practice working.")}<div class="phone ringing" id="ph"><div style="color:var(--mut);font-size:13px" id="st">Incoming call</div><div class="avatar">HR</div><div style="font-weight:800;margin-top:10px">HR · Infotech Pvt Ltd</div><div id="body" style="width:100%;margin-top:10px"></div><label style="font-size:13px;color:var(--mut);margin-top:8px"><input type="checkbox" id="vad"> 🎙 Move on when I finish speaking</label><div id="vs" style="font-size:12px;color:var(--cyan);min-height:16px"></div><div class="callbtns" id="cb"><button class="round" style="background:#e0464a" id="no">✕</button><button class="round" style="background:#25d366" id="yes">✆</button></div></div>`;
 const ph=el.querySelector("#ph"),body=el.querySelector("#body"),cb=el.querySelector("#cb");let i=0,t=0,h;
 const step=()=>{if(i>=C.length){body.innerHTML+=`<div class="bubble" style="text-align:center">Call ended. Well done!</div>`;cb.innerHTML=`<button class="btn pri" id="again">↺ Practise again</button>`;cb.querySelector("#again").onclick=()=>D.phone(el);clearInterval(h);return}
  const c=C[i];body.innerHTML=`<div class="bubble">🗣 ${c[0]}</div><div class="bubble me">You: ${c[1]}</div><div style="font-size:13px;color:var(--cyan);text-align:left">Tip: ${c[2]}</div>`;cb.innerHTML=`<button class="btn pri" id="nx">I said it →</button>`;cb.querySelector("#nx").onclick=()=>{i++;step()};if(MIC)listen()};
 let spoke=0,quiet=0,lid=0;const listen=()=>{const my=++lid;spoke=0;quiet=0;const vs=el.querySelector("#vs");vs.textContent="Listening… say your line";
  const tick=()=>{if(my!==lid||cur!=="phone"||!MIC)return;const r=rms();if(r>.02)spoke++;else if(spoke>8)quiet++;if(spoke>8&&r>.02)quiet=0;
   if(spoke>8&&quiet>50){vs.textContent="Nice. Next line…";lid++;setTimeout(()=>{if(cur==="phone"){i++;step()}},500);return}requestAnimationFrame(tick)};requestAnimationFrame(tick)};
 el.querySelector("#vad").onchange=async e=>{if(e.target.checked){try{await mic();if(!ph.classList.contains("ringing")&&i<C.length)listen()}catch(er){e.target.checked=false;el.querySelector("#vs").textContent=micMsg(er)}}else{micOff();lid++;el.querySelector("#vs").textContent=""}};
 el.querySelector("#yes").onclick=()=>{ph.classList.remove("ringing");h=setInterval(()=>{t++;el.querySelector("#st").textContent="On call · 0:"+String(t).padStart(2,"0")},1000);stop.push(()=>clearInterval(h));step()};
 el.querySelector("#no").onclick=()=>{ph.classList.remove("ringing");el.querySelector("#st").textContent="Missed call";body.innerHTML=`<div class="bubble">Avoiding calls is common. Practising here first can make the real one easier.</div>`;cb.innerHTML=`<button class="btn pri" id="again">↺ Ring again</button>`;cb.querySelector("#again").onclick=()=>D.phone(el)}};

D.ladder=el=>{const items=["Ordering food","Saying my name","Answering in class","Asking for directions","Phone call to a friend","Calling customer care","Group discussion","Presentation","Job interview"];let order=[];
 el.innerHTML=`${guide(["Tap the situation that feels <b>easiest</b> for you first.","Keep tapping, from easier to harder, until the hardest is last.","Send it to us on WhatsApp if you would like a plan."],"In practice you start at step 1 and move up one step at a time.")}<div class="two"><div class="pool" id="pool"></div><div><div class="stack" id="stk"></div><div class="row" style="margin-top:8px"><button class="btn" id="rs">↺ Reset</button><a class="btn wa" id="sl" href="#">Send on WhatsApp</a></div></div></div>`;
 const pool=el.querySelector("#pool"),stk=el.querySelector("#stk");
 const draw=()=>{pool.innerHTML=items.map(t=>`<button class="${order.includes(t)?"used":""}">${t}</button>`).join("")};
 pool.onclick=e=>{const b=e.target.closest("button");if(!b)return;const t=b.textContent;order.push(t);const d=document.createElement("div");d.className="blk";const n=order.length;d.style.background=`color-mix(in srgb,var(--acc2) ${100-n*7}%,#ffffff)`;d.style.width=(100-(n-1)*4)+"%";d.innerHTML=`${esc(t)}<small>Step ${n}</small>`;stk.appendChild(d);
  el.querySelector("#sl").href=WA+encodeURIComponent("[Online Programme · Fear ladder] My ladder (easy → hard): "+order.join(" → ")+". My city: ");draw()};
 el.querySelector("#rs").onclick=()=>{order=[];stk.innerHTML="";draw()};draw()};

D.meters=el=>{
 const RANGES={m:{l:"Usual men's range",lo:85,hi:180,avg:115},f:{l:"Usual women's range",lo:165,hi:255,avg:199}};
 const HOW={pitch:{t:"Pitch: how high or low your voice is",s:["Tap <b>Start microphone</b> and allow it.","Say a long <b>“aaaa”</b> for 3 seconds in your normal voice. Then count <b>1 to 10</b>.","Watch the line: <b>higher on the screen = higher voice</b>.","The green band is the usual speaking range. Pick men's or women's range below."],c:[["#2fe39a","Inside the usual range"],["#ffb547","Higher than usual"],["#5cc8ff","Lower than usual"]]},
  game:{t:"Steady hum game: hold your voice on target",s:["Tap <b>Start microphone</b>.","Hum <b>“mmm”</b> gently on one note. The ball shows your voice.","Keep the ball <b>inside the green band</b>. It glows when you are on target.","Use <b>−</b> / <b>+</b> to move the target, or <b>Use my voice</b> to set it to your last hum."],c:[["#2fe39a","On target"],["#ffb547","Too high"],["#5cc8ff","Too low"]]},
  loud:{t:"Loudness: how strong your voice is",s:["Tap <b>Start microphone</b>, then stay <b>quiet for 2 seconds</b> while it measures your room.","Count <b>1 to 10</b> in your normal voice, about an arm's length from the phone.","Aim for the <b>green zone</b>. Grey = too soft, red = very loud.","For a soft voice: breathe in, sit tall, and push to green <b>without straining</b>."],c:[["#64748b","Too soft"],["#2fe39a","Good speaking level"],["#ff5c63","Very loud"]]}};
 el.innerHTML=`<p class="tg-which">👉 Voice too high or too low? Use <b>1</b>, then <b>2</b>. Voice too soft or weak? Use <b>3</b>.</p><div class="vm-modes" id="mm">${[["pitch","1","Pitch","How high or low"],["game","2","Hum game","Hold a steady note"],["loud","3","Loudness","How strong"]].map(([k,n,a,b],i)=>`<button class="vm-mode${i?"":" on"}" data-m="${k}"><i>${n}</i><b>${a}</b><small>${b}</small></button>`).join("")}</div>
 <div class="vm-grid"><div class="vm-how" id="vh"></div><div>
 <div class="row"><button class="btn pri" id="mic">🎙 Start microphone</button><button class="chip" id="rst">↺ Reset</button></div>
 <div class="row vm-opt" id="vo"></div>
 <div class="vm-big"><span class="vm-num" id="vn">–</span><span class="vm-say" id="vs">Tap “Start microphone”</span></div>
 <canvas id="cv" width="720" height="360" style="background:#061a33;margin-top:8px"></canvas>
 <div class="vm-stats" id="vst"></div>
 <p class="vm-note">For practice only, not a test or diagnosis. Background noise and phone mics change the numbers a little.<br>🩺 Hoarse, rough or painful voice for more than 4 weeks? Please see an ENT doctor first.</p></div></div>`;
 const c=el.querySelector("#cv"),x=c.getContext("2d"),W=720,H=c.clientWidth&&c.clientWidth<600?520:360;c.height=H;
 const $=s=>el.querySelector(s),vn=$("#vn"),vs=$("#vs");
 let mode="pitch",rk="m",tr=[],med=[],sm=0,stats=[],tgt=115,held=0,best=0,heldStart=0,lastHum=0,noise=null,calib=[],calStart=0,lv=0,ltr=[];
 const y=hz=>{const a=Math.log(60),b=Math.log(400);return H-30-(Math.log(Math.max(60,Math.min(400,hz)))-a)/(b-a)*(H-60)};
 function how(){const h=HOW[mode];$("#vh").innerHTML=`<h4>${h.t}</h4><ol>${h.s.map(s=>`<li>${s}</li>`).join("")}</ol><div class="vm-key">${h.c.map(([col,l])=>`<span><i style="background:${col}"></i>${l}</span>`).join("")}</div>`;
  $("#vo").innerHTML=mode==="loud"?"":`<span class="vm-lab">Compare with:</span>${Object.entries(RANGES).map(([k,r])=>`<button class="chip${k===rk?" on":""}" data-r="${k}">${r.l} <small>${r.lo}–${r.hi} Hz</small></button>`).join("")}`+(mode==="game"?`<span class="vm-lab">Target:</span><button class="chip" data-t="-10">−</button><b id="tv">${Math.round(tgt)} Hz</b><button class="chip" data-t="10">+</button><button class="chip" data-t="me">Use my voice</button>`:"")}
 function reset(){tr=[];med=[];sm=0;stats=[];held=0;best=0;heldStart=0;ltr=[];noise=null;calib=[];calStart=0;$("#vst").innerHTML=""}
 $("#mm").onclick=e=>{const b=e.target.closest(".vm-mode");if(!b)return;mode=b.dataset.m;el.querySelectorAll(".vm-mode").forEach(q=>q.classList.toggle("on",q===b));reset();how()};
 $("#vo").onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.dataset.r){rk=b.dataset.r;tgt=RANGES[rk].avg;reset();how()}
  else if(b.dataset.t==="me"){if(lastHum)tgt=lastHum;best=0;how()}else if(b.dataset.t){tgt=Math.max(70,Math.min(380,tgt+ +b.dataset.t));best=0;how()}};
 $("#rst").onclick=reset;
 $("#mic").onclick=async function(){try{await mic();this.textContent="● Listening";this.disabled=true;reset()}catch(e){vs.textContent=micMsg(e)}};
 how();
 let fr=0;
 loop(now=>{x.clearRect(0,0,W,H);
  if(!MIC){x.fillStyle="#9fc6ee";x.font="600 20px Inter,sans-serif";x.textAlign="center";x.fillText("Tap “Start microphone” to begin",W/2,H/2);x.textAlign="left";return}
  if(mode==="loud")return loud(now);
  // ---- pitch (smoothed: median of the last 5 readings, ignore single jumps) ----
  let hz=0;if(fr++%2===0){hz=pitch();if(hz){med.push(hz);if(med.length>5)med.shift()}else med=[]}else hz=sm?1:0;
  if(med.length>=3){const s=[...med].sort((a,b)=>a-b),m=s[s.length>>1];sm=sm?sm+(m-sm)*.35:m}else if(!hz)sm=0;
  const R=RANGES[rk],cz=v=>v>R.hi?"#ffb547":v<R.lo?"#5cc8ff":"#2fe39a";
  // grid + band
  x.font="16px Inter,sans-serif";x.fillStyle="#9fc6ee";[80,100,150,200,250,300].forEach(h=>{x.strokeStyle="rgba(127,211,255,.10)";x.beginPath();x.moveTo(58,y(h));x.lineTo(W,y(h));x.stroke();x.fillText(h+"",14,y(h)+5)});
  x.fillStyle="#cfe6ff";x.font="700 17px Inter,sans-serif";x.fillText("▲ higher voice",8,22);x.fillText("▼ lower voice",8,H-8);x.font="13px Inter,sans-serif";x.fillText("Hz",20,44);
  if(mode==="pitch"){
   x.fillStyle="rgba(47,227,154,.13)";x.fillRect(58,y(R.hi),W-58,y(R.lo)-y(R.hi));x.strokeStyle="rgba(47,227,154,.6)";x.setLineDash([6,5]);x.strokeRect(59,y(R.hi),W-60,y(R.lo)-y(R.hi));x.setLineDash([]);
   x.fillStyle="#2fe39a";x.font="800 21px Inter,sans-serif";x.textAlign="right";x.fillText(R.l,W-12,y(R.hi)+26);x.textAlign="left";
   tr.push(sm||0);if(tr.length>300)tr.shift();const dx=(W-70)/300;x.lineWidth=5;x.lineCap="round";
   for(let i=1;i<tr.length;i++){const a=tr[i-1],b=tr[i];if(!a||!b)continue;x.strokeStyle=cz(b);x.shadowColor=x.strokeStyle;x.shadowBlur=10;x.beginPath();x.moveTo(60+(i-1)*dx,y(a));x.lineTo(60+i*dx,y(b));x.stroke()}
   x.shadowBlur=0;
   if(sm){stats.push(sm);if(stats.length>3000)stats.shift();x.fillStyle=cz(sm);x.beginPath();x.arc(60+(tr.length-1)*dx,y(sm),9,0,7);x.fill();
    vn.textContent=Math.round(sm)+" Hz";vn.style.color=cz(sm);vs.textContent=sm>R.hi?"Higher than the "+R.l.toLowerCase():sm<R.lo?"Lower than the "+R.l.toLowerCase():"Inside the "+R.l.toLowerCase()+" ✓"}
   else{vn.textContent="–";vn.style.color="";vs.textContent="Listening… say “aaaa” or count 1 to 10"}
   if(stats.length>20){const s=[...stats].sort((a,b)=>a-b),q=p=>Math.round(s[Math.floor(p*(s.length-1))]),avg=Math.round(s.reduce((a,b)=>a+b,0)/s.length),inb=Math.round(s.filter(v=>v>=R.lo&&v<=R.hi).length/s.length*100);
    $("#vst").innerHTML=`<span>Average <b style="color:${cz(avg)}">${avg} Hz</b></span><span>Lowest <b>${q(.05)} Hz</b></span><span>Highest <b>${q(.95)} Hz</b></span><span>In the green band <b>${inb}%</b></span>`}}
  else{ // ---- hum game ----
   const lo=tgt*.93,hi=tgt*1.07,cx=W/2;x.fillStyle="rgba(47,227,154,.16)";x.fillRect(58,y(hi),W-58,y(lo)-y(hi));x.strokeStyle="#2fe39a";x.lineWidth=2;x.strokeRect(59,y(hi),W-60,y(lo)-y(hi));
   x.fillStyle="#2fe39a";x.font="800 21px Inter,sans-serif";x.fillText("Target "+Math.round(tgt)+" Hz",70,y(hi)-8);
   if(sm){lastHum=Math.round(sm);const on=sm>=lo&&sm<=hi,col=on?"#2fe39a":sm>hi?"#ffb547":"#5cc8ff";
    if(on){if(!heldStart)heldStart=now;held=(now-heldStart)/1000;best=Math.max(best,held)}else{heldStart=0;held=0}
    const r=on?26+4*Math.sin(now/120):22;x.fillStyle=col;x.shadowColor=col;x.shadowBlur=on?40:18;x.beginPath();x.arc(cx,y(sm),r,0,7);x.fill();x.shadowBlur=0;
    x.fillStyle=col;x.font="800 24px Inter,sans-serif";x.textAlign="center";x.fillText(on?"On target!":sm>hi?"▼ go a little lower":"▲ go a little higher",cx,y(sm)+(y(sm)>H/2?-40:52));x.textAlign="left";
    vn.textContent=Math.round(sm)+" Hz";vn.style.color=col;vs.textContent=on?"Hold it… steady breath":sm>hi?"A little lower":"A little higher"}
   else{heldStart=0;held=0;vn.textContent="–";vn.style.color="";vs.textContent="Hum “mmm” on one steady note"}
   $("#vst").innerHTML=`<span>Held on target <b style="color:#2fe39a">${held.toFixed(1)} s</b></span><span>Best <b>${best.toFixed(1)} s</b></span><span>Goal <b>5 s</b> ${best>=5?"✓":""}</span>`}});
 function loud(now){const r=rms(),db=20*Math.log10(r+1e-7);
  if(noise===null){if(!calStart)calStart=now;calib.push(db);const left=Math.max(0,2-(now-calStart)/1000);
   x.fillStyle="#cfe6ff";x.font="700 22px Inter,sans-serif";x.textAlign="center";x.fillText("Stay quiet… measuring your room ("+left.toFixed(1)+" s)",W/2,H/2);x.textAlign="left";vn.textContent="🤫";vn.style.color="";vs.textContent="Stay quiet for 2 seconds";
   if(left<=0){const s=calib.sort((a,b)=>a-b);noise=s[Math.floor(s.length*.5)]}return}
  const above=Math.max(0,db-noise);lv+=(above-lv)*.25;const SOFT=12,LOUD=32,MAX=45,col=lv<SOFT?"#64748b":lv>LOUD?"#ff5c63":"#2fe39a";
  // big horizontal meter with zones
  const X0=40,BW=W-80,Y0=40,BH=70,px=v=>X0+Math.min(1,v/MAX)*BW;
  [[0,SOFT,"rgba(100,116,139,.35)","Too soft"],[SOFT,LOUD,"rgba(47,227,154,.25)","Good"],[LOUD,MAX,"rgba(255,92,99,.25)","Very loud"]].forEach(([a,b,f,l])=>{x.fillStyle=f;x.fillRect(px(a),Y0,px(b)-px(a),BH);x.fillStyle="#cfe6ff";x.font="800 21px Inter,sans-serif";x.textAlign="center";x.fillText(l,(px(a)+px(b))/2,Y0+BH+28)});
  x.fillStyle=col;x.shadowColor=col;x.shadowBlur=20;x.fillRect(X0,Y0+14,px(lv)-X0,BH-28);x.shadowBlur=0;x.fillStyle="#fff";x.fillRect(px(lv)-2,Y0-6,4,BH+12);x.textAlign="left";
  // trace of the last ~10 s
  ltr.push(lv);if(ltr.length>300)ltr.shift();const T0=Y0+BH+52,TH=H-T0-14,ty=v=>T0+TH-Math.min(1,v/MAX)*TH,dx=(W-80)/300;
  x.fillStyle="rgba(47,227,154,.10)";x.fillRect(X0,ty(LOUD),BW,ty(SOFT)-ty(LOUD));x.fillStyle="#9fc6ee";x.font="16px Inter,sans-serif";x.fillText("Your last 10 seconds",X0,T0+2);
  x.lineWidth=3;for(let i=1;i<ltr.length;i++){const v=ltr[i];x.strokeStyle=v<SOFT?"#64748b":v>LOUD?"#ff5c63":"#2fe39a";x.beginPath();x.moveTo(X0+(i-1)*dx,ty(ltr[i-1]));x.lineTo(X0+i*dx,ty(v));x.stroke()}
  vn.textContent=Math.round(lv)+" dB";vn.style.color=col;vs.textContent=lv<4?"Silence… count 1 to 10":lv<SOFT?"Too soft: breathe in and speak up":lv>LOUD?"Very loud: ease off a little":"Good speaking level ✓";
  const sp=ltr.filter(v=>v>=4);if(sp.length>20){const g=Math.round(sp.filter(v=>v>=SOFT&&v<=LOUD).length/sp.length*100);$("#vst").innerHTML=`<span>Room noise measured ✓</span><span>Time in green <b style="color:#2fe39a">${g}%</b></span><span><small>dB = how much louder than your room</small></span>`}}
};

D.xray=el=>{
 const SND={
  s:{l:"S",w:"sun",c:"#22d3ee",zone:[4500,11000],how:["Smile a little. Bring your teeth almost together.","Put the tongue tip just behind the top teeth. Don't touch them.","Blow a thin stream of air: <b>sssss</b>, like air leaking from a tyre."],mis:"Tongue between the teeth gives a soft ‘th’ (a lisp): <i>thun</i> instead of <i>sun</i>.",see:"A bright <b>cyan band high up</b> in the S zone.",bad:"soft"},
  sh:{l:"SH",w:"shop",c:"#a78bfa",zone:[1800,4500],how:["Push your lips forward a little, like a kiss.","Pull the tongue slightly back from the teeth.","Blow: <b>shhhhh</b>, like asking someone to be quiet."],mis:"Flat lips and tongue too far forward turn SH into S: <i>sop</i> instead of <i>shop</i>.",see:"A <b>violet band in the middle</b>, lower than S.",bad:"s"},
  z:{l:"Z",w:"zero",c:"#34d399",zone:[4500,11000],voice:1,how:["Make the S position.","Now switch your voice on: hum while you hiss.","Hold it long: <b>zzzzz</b>, like a bee."],mis:"Many say a quick J: <i>jero</i> instead of <i>zero</i>.",see:"A <b>green band high up</b> plus a <b>green bar at the bottom</b>: that bar is your voice.",bad:"j"},
  j:{l:"J",w:"job",c:"#fbbf24",zone:[1800,4500],voice:1,how:["Press the tongue on the roof just behind the top teeth.","Release it quickly, with your voice on.","Keep it short: <b>j</b>-ob. A J cannot be held."],mis:"Holding it long turns J into a buzz (ZH or Z).",see:"A quick <b>amber flash</b>, a short middle band, then it stops.",bad:"z"},
  f:{l:"F",w:"fan",c:"#f472b6",zone:[1000,11000],soft:1,how:["Rest your top teeth lightly on your lower lip.","Keep the lips open at the sides.","Blow gently: <b>fffff</b>."],mis:"Closing both lips makes a pop: <i>phan</i> instead of <i>fan</i>.",see:"A <b>faint pink haze</b> spread from top to bottom, no sharp band.",bad:"burst"}};
 const CL={s:["S","#22d3ee"],sh:["SH","#a78bfa"],z:["Z","#34d399"],j:["J / ZH","#fbbf24"],soft:["Soft hiss (F or TH)","#f472b6"],voice:["Voice / vowel","#60a5fa"],burst:["Pop (P / Ph)","#fb923c"],none:["Silence","#475569"]};
 const TIP={s:{sh:"Too low: bring the tongue tip a little forward and smile.",soft:"Weak, spread hiss: keep the tongue behind the teeth, teeth almost closed.",z:"Switch your voice off: S is just air.",j:"Switch your voice off: S is just air."},
  sh:{s:"Too high: push your lips forward and pull the tongue back a little.",soft:"Make it stronger: lips forward, blow a steady shhh.",j:"Switch your voice off: SH is just air."},
  z:{s:"Add your voice: hum while you hiss.",j:"Make it long and steady: zzzzz.",burst:"Don't stop: make it long, zzzzz.",soft:"Stronger: tongue behind the teeth, voice on.",voice:"Add the hiss: tongue behind the teeth, then zzzz."},
  j:{z:"Too long: J is a quick touch-and-release.",sh:"Switch your voice on.",s:"Tongue further back, and keep it short."},
  f:{burst:"That's a pop (Ph): keep the lips open, teeth resting on the lip.",s:"Too sharp: relax the tongue; F comes from teeth on lip.",sh:"Relax the lips: top teeth lightly on the lower lip."}};
 const HEAR={none:["Nothing yet","Hold the sound for 3 seconds, phone about a hand away from your mouth."],
  voice:["Your voice (a vowel, like aaa)","There is buzz from your voice, but no hiss of air."],
  s:["S: a sharp, high hiss","Air is hissing through a small gap near the front teeth."],
  sh:["SH: a softer, lower hiss","Air is hissing with rounded lips and the tongue a little back."],
  z:["Z: hiss + voice buzz","A high hiss with your voice switched on at the same time."],
  j:["J / ZH: lower hiss + voice buzz","A lower hiss (like SH) with your voice switched on."],
  soft:["A weak, spread-out hiss","Sounds like F or TH. For S this usually means the tongue is too far forward (a lisp)."],
  burst:["A pop","The air was stopped and then released, like P or Ph."]};
 const DO={
  s:{sh:["Smile a little: pull the corners of your lips back (no kiss shape).","Slide the tongue tip forward, just behind the top teeth.","Keep the teeth almost closed and blow a thin sssss."],
   soft:["Keep the tongue tip <b>behind</b> the top teeth, not between them.","Close the teeth until there's only a tiny gap.","Blow a thin, sharp sssss through the gap. Check in a mirror: tongue hidden."],
   z:["Your voice is on. S is <b>air only</b>.","Put a hand on your throat: there should be no buzz.","Whisper it: sssss."],
   j:["Your voice is on and the hiss is too low.","Whisper (no throat buzz), smile, tongue tip forward, then sssss."],
   voice:["You're using your voice. Stop the voice.","Just let air hiss through the teeth: sssss, like a tyre leaking."],
   burst:["Don't stop the air. Keep it flowing for 3 seconds: sssss."],
   none:["Teeth almost closed, tongue tip behind the top teeth.","Blow a long sssss, close to the phone."]},
  sh:{s:["Round and push your lips forward, like a kiss.","Pull the tongue a little back from the teeth.","Blow a wider, softer shhhh, like telling someone to be quiet."],
   soft:["Make it stronger: lips forward and rounded.","Blow a steady, firm shhhh."],
   z:["Your voice is on. SH is <b>air only</b>. Whisper it.","Round the lips forward, tongue back: shhhh."],
   j:["Your voice is on. SH is <b>air only</b>.","Hand on throat: no buzz. Whisper shhhh."],
   voice:["You're using your voice. Stop the voice.","Round the lips and just blow air: shhhh."],
   burst:["Keep the air flowing for 3 seconds: shhhh."],
   none:["Round the lips forward, tongue a little back.","Blow a long shhhh, close to the phone."]},
  z:{s:["Good hiss! Now <b>switch your voice on</b> as well.","Hum while you hiss. Hand on throat: you should feel a buzz.","Hold it: zzzzz, like a bee."],
   sh:["Voice off and hiss too low.","Smile, tongue tip forward behind the top teeth, then hum while you hiss: zzzzz."],
   j:["The hiss is too low: smile and bring the tongue tip forward.","Keep the voice on and hold it long: zzzzz."],
   soft:["Tongue tip behind the teeth, teeth almost closed.","Voice on: zzzzz."],
   voice:["Voice is on. Now add the hiss.","Bring the teeth almost together, tongue tip behind them, and keep humming: zzzzz."],
   burst:["Don't stop: make it long, zzzzz."],
   none:["Make the S position, switch your voice on, and hold zzzzz close to the phone."]},
  j:{z:["J is <b>short</b>: touch and release, not a long buzz.","Tongue on the roof behind the top teeth, then release quickly with voice: “j-ob”."],
   sh:["Switch your voice on.","Make it short: j-ob, j-ob."],
   s:["Pull the tongue further back and switch the voice on.","Short: j-ob."],
   voice:["Start with the tongue pressed on the roof behind the top teeth.","Release it quickly with your voice: j-ob."],
   soft:["Press the tongue firmly on the roof, then release with voice: j-ob."],
   none:["Say “job” clearly, close to the phone. J is a quick touch-and-release."]},
  f:{s:["Too sharp. Relax the tongue: it does nothing for F.","Rest the top teeth lightly on the lower lip and blow gently: fffff."],
   sh:["Don't round the lips.","Top teeth lightly on the lower lip, then blow gently: fffff."],
   burst:["That's a pop (Ph): your lips closed.","Keep the lips apart. Top teeth rest on the lower lip, air flows all the time: fffff."],
   voice:["Your voice is on: that makes a V. F is <b>air only</b>. Whisper it."],
   z:["Your voice is on: that makes a V. F is <b>air only</b>. Whisper it."],
   j:["Your voice is on: that makes a V. F is <b>air only</b>. Whisper it."],
   none:["F is quiet. Hold the phone closer.","Top teeth on the lower lip, blow gently: fffff."]}};
 el.innerHTML=`<ol class="xr-steps"><li>Pick a sound</li><li>Read how to say it</li><li>Tap <b>Start microphone</b> and hold the sound for 3 seconds</li><li>Read the box under the picture: <b>what we hear</b> and <b>what to change</b>. Fix one thing at a time.</li></ol>
 <div class="xr-pick" id="xp">${Object.entries(SND).map(([k,v])=>`<button class="xr-card" data-k="${k}" style="--c:${v.c}"><b>${v.l}</b><small>${v.w}</small></button>`).join("")}</div>
 <div class="xr-grid"><div class="xr-how" id="xh"></div>
 <div><div class="row"><button class="btn pri" id="mic">🎙 Start microphone</button><button class="chip" id="xtune">🎯 Tune to my voice</button><button class="chip" id="exg">▶ Example: correct</button><button class="chip" id="exb">▶ Example: mistake</button></div>
 <div class="xr-cv"><canvas id="xc" width="720" height="320"></canvas><canvas id="xo" width="720" height="320"></canvas></div>
 <div class="xr-now"><span id="xd"></span><span id="xl">Tap “Start microphone”</span><span class="xr-m" id="xm"></span></div>
 <div class="meter"><i id="xbar"></i></div>
 <div class="xr-coach"><div class="xr-cr"><span>🎯 Target</span><div id="cT"></div></div>
 <div class="xr-cr"><span>👂 We hear</span><div id="cH"></div></div>
 <div class="xr-cr"><span>🔧 Do this</span><div id="cD"></div></div>
 <div class="xr-g" id="cG"><div class="xr-gl"><span>◀ SH side (lower)</span><span>S side (higher) ▶</span></div><div class="xr-gt"><i class="xr-gb" id="cGb"></i><i class="xr-gd" id="cGd"></i></div><div class="xr-gn" id="cGn"></div></div></div>
 <p class="xr-tip" id="xt"></p><p class="xr-tn" id="xtn"></p>
 <div class="xr-leg">${Object.entries(CL).filter(([k])=>k!=="none").map(([k,v])=>`<span><i style="background:${v[1]}"></i>${v[0]}</span>`).join("")}</div></div></div>`;
 const c=el.querySelector("#xc"),x=c.getContext("2d"),o=el.querySelector("#xo"),ox=o.getContext("2d"),W=720,H=c.clientWidth&&c.clientWidth<600?560:320,F0=80,F1=11000,LX=52;c.height=o.height=H;
 const yOf=f=>H*(1-Math.log(f/F0)/Math.log(F1/F0)),fOf=y=>F0*Math.pow(F1/F0,1-y/H);
 let tgt="s",mode="live",hist=[],prevT=[],burstUntil=0,jEnd=0,jStart=0,succ=0,lastC=0,tune=null;
 const LS="vz_xr_tune";let B=5200;try{const t=JSON.parse(localStorage.getItem(LS)||"null");if(t&&t.B)B=t.B,tune=t}catch(e){}
 const zoneOf=k=>k==="s"||k==="z"?[B,11000]:k==="sh"||k==="j"?[1500,B]:SND[k].zone;
 const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
 function overlay(){const v=SND[tgt];ox.clearRect(0,0,W,H);const zone=(lo,hi,lab)=>{const y1=yOf(hi),y2=yOf(lo);ox.fillStyle=v.c+"22";ox.fillRect(LX,y1,W-LX,y2-y1);ox.strokeStyle=v.c+"aa";ox.setLineDash([6,5]);ox.strokeRect(LX+1,y1,W-LX-2,y2-y1);ox.setLineDash([]);
   ox.fillStyle=v.c;ox.font="800 22px Inter,sans-serif";ox.textAlign="right";ox.fillText(lab,W-10,y1+26);ox.textAlign="left"};
  const zz=zoneOf(tgt);zone(zz[0],zz[1],v.l+" zone");
  if(tgt!=="f"){const yb=yOf(B);ox.strokeStyle="#ffffffcc";ox.lineWidth=2;ox.setLineDash([10,6]);ox.beginPath();ox.moveTo(LX,yb);ox.lineTo(W,yb);ox.stroke();ox.setLineDash([]);ox.lineWidth=1;ox.fillStyle="#fff";ox.font="700 15px Inter,sans-serif";ox.fillText("▲ S / Z",LX+8,yb-8);ox.fillText("▼ SH / J",LX+8,yb+20)}if(v.voice)zone(90,350,"voice");
  ox.fillStyle="#05121f";ox.fillRect(0,0,LX,H);ox.fillStyle="#9fc6ee";ox.font="700 15px Inter,sans-serif";
  [["high",8000],["",4000],["mid",2000],["",1000],["low",300]].forEach(([t,f])=>{const y=yOf(f);ox.fillText(t||(f/1000+"k"),4,y+4)});}
 function how(){const v=SND[tgt];el.querySelector("#xh").innerHTML=`<h4 style="color:${v.c}">How to say ${v.l} <span>(as in “${v.w}”)</span></h4><ol>${v.how.map(h=>`<li>${h}</li>`).join("")}</ol>
  <p class="xr-see">🎯 <b>What you should see:</b> ${v.see}</p><p class="xr-mis">⚠ <b>Common mistake:</b> ${v.mis}</p>`;
  el.querySelectorAll(".xr-card").forEach(b=>b.classList.toggle("on",b.dataset.k===tgt));overlay();hist=[];succ=0}
 el.querySelector("#xp").onclick=e=>{const b=e.target.closest(".xr-card");if(b){tgt=b.dataset.k;how()}};
 const setMode=m=>{mode=m;el.querySelector("#exg").classList.toggle("on",m==="good");el.querySelector("#exb").classList.toggle("on",m==="bad")};
 el.querySelector("#exg").onclick=()=>setMode(mode==="good"?"live":"good");el.querySelector("#exb").onclick=()=>setMode(mode==="bad"?"live":"bad");
 el.querySelector("#mic").onclick=async function(){try{await mic();this.textContent="● Listening";this.disabled=true;setMode("live");calib()}catch(e){el.querySelector("#xt").textContent=micMsg(e)}};
 how();tuneLine();
 /* ----- live analysis ----- */
 let fd=null,prevSb=0,prevMid=0,jHeld=0,nf=null,nfN=0,nr=0,calibUntil=0,blk=null,blkN=0,blkR=0,ring=[],ringR=[];
 /* background noise (fan, AC, traffic): rolling minimum of 1/4-second averages over the last 6 seconds,
    so it keeps adapting even if the person starts talking straight away (minimum-statistics method) */
 function calib(){nf=null;ring=[];ringR=[];blk=null;blkN=0;calibUntil=performance.now()+700}
 function noiseUpdate(P,r){const n=P.length;if(!blk||blk.length!==n){blk=new Float32Array(n);blkN=0;blkR=0}
  for(let i=0;i<n;i++)blk[i]+=P[i];blkN++;blkR+=r;
  if(blkN>=15){ring.push(blk.map(v=>v/blkN));ringR.push(blkR/blkN);if(ring.length>24){ring.shift();ringR.shift()}blk=new Float32Array(n);blkN=0;blkR=0;
   nf=new Float32Array(n);for(let i=0;i<n;i++){let m=Infinity;for(const b of ring)if(b[i]<m)m=b[i];nf[i]=m}nr=Math.min(...ringR)}}
 function tuneLine(){el.querySelector("#xtn").innerHTML=tune?`🎯 Tuned to your voice: S ≈ <b>${(tune.cs/1000).toFixed(1)} kHz</b>, SH ≈ <b>${(tune.csh/1000).toFixed(1)} kHz</b> · <a href="#" id="xun">reset</a>`:"Tip: tap <b>🎯 Tune to my voice</b> once. Every voice and phone is a little different, so this makes the match fairer.";
  const u=el.querySelector("#xun");if(u)u.onclick=e=>{e.preventDefault();tune=null;B=5200;try{localStorage.removeItem(LS)}catch(er){}tuneLine();overlay()}}
 /* ----- tune to my voice: say S, then SH ----- */
 let tuning=null;
 el.querySelector("#xtune").onclick=async function(){try{await mic()}catch(e){el.querySelector("#xt").textContent=micMsg(e);return}
  const mb=el.querySelector("#mic");mb.textContent="● Listening";mb.disabled=true;setMode("live");if(!nf||!nfN)calib();
  tuning={step:0,t0:performance.now()+(calibUntil>performance.now()?calibUntil-performance.now():0),cs:[],csh:[]};this.disabled=true};
 function tuneTick(now,k){const T=tuning,el2=el.querySelector("#xt");if(now<T.t0){el2.textContent="Stay quiet for a moment…";return}
  const t=(now-T.t0)/1000,hissy=k==="s"||k==="sh"||k==="soft";
  if(t<4){el2.innerHTML="🎯 Step 1 of 2: say a long <b>sssss</b> (as in “sun”) now… "+Math.ceil(4-t)+"s";if(t>.8&&hissy&&lastC)T.cs.push(lastC)}
  else if(t<5.5){el2.innerHTML="Good. Now get ready for <b>shhhh</b>…"}
  else if(t<9.5){el2.innerHTML="🎯 Step 2 of 2: say a long <b>shhhh</b> (as in “shop”) now… "+Math.ceil(9.5-t)+"s";if(t>6.3&&hissy&&lastC)T.csh.push(lastC)}
  else{const med=a=>{a=a.slice().sort((x,y)=>x-y);return a[Math.floor(a.length/2)]||0},cs=med(T.cs),csh=med(T.csh);tuning=null;el.querySelector("#xtune").disabled=false;
   if(T.cs.length<15||T.csh.length<15){el2.textContent="I couldn't hear the sounds clearly. Move closer to the phone and try again."}
   else if(cs<csh*1.12){el2.textContent="Your S and SH came out very close. Try again: smile with teeth almost closed for S, round the lips forward for SH."}
   else{B=Math.round(Math.sqrt(cs*csh));tune={B,cs:Math.round(cs),csh:Math.round(csh)};try{localStorage.setItem(LS,JSON.stringify(tune))}catch(e){}tuneLine();overlay();hist=[];succ=0;el2.textContent="✓ Tuned! The dividing line now fits your voice."}}}
 function analyse(now){const m=MIC;if(!fd||fd.length!==m.an.frequencyBinCount)fd=new Float32Array(m.an.frequencyBinCount);m.an.getFloatFrequencyData(fd);
  const n=fd.length,bw=m.ac.sampleRate/m.an.fftSize,r=rms(),P=new Float32Array(n);for(let i=0;i<n;i++)P[i]=Math.pow(10,fd[i]/10);
  noiseUpdate(P,r);if(now<calibUntil)return "calib";
  const NF=i=>nf&&nf.length===n?2.5*nf[i]:0,Q=i=>Math.max(0,P[i]-NF(i)),noiseR=nf?nr:0;
  const top=Math.min(10000,m.ac.sampleRate*.45),E=(lo,hi)=>{let s=0;for(let i=Math.max(1,Math.round(lo/bw));i<=Math.min(n-1,Math.round(hi/bw));i++)s+=Q(i);return s};
  const low=E(90,400),mid=E(400,1400),shb=E(1500,B),sb=E(B,top),hiss=shb+sb,tot=low+mid+hiss;
  const avg=prevT.length?prevT.reduce((a,b)=>a+b,0)/prevT.length:tot;prevT.push(tot);if(prevT.length>6)prevT.shift();
  const N=(lo,hi)=>{if(!nf||nf.length!==n)return 0;let s=0;for(let i=Math.max(1,Math.round(lo/bw));i<=Math.min(n-1,Math.round(hi/bw));i++)s+=nf[i];return s};
  const hissOn=hiss>.6*N(1500,top),voiceOn=low+mid>.6*N(90,1400);
  if(r<.005||tot<=0||(!hissOn&&!voiceOn)){lastC=0;return "none"}
  if(tot>8*avg&&avg>0&&sb>4*(prevSb||1e-12)&&mid>4*(prevMid||1e-12)){burstUntil=now+70}prevSb=sb;prevMid=mid;
  if(now<burstUntil)return "burst";
  // centre of the hiss (Hz) and how peaked it is (S/SH have a clear peak; F/TH is flat)
  let cf=0;for(let i=Math.round(1500/bw);i<=Math.min(n-1,Math.round(top/bw));i++)cf+=i*bw*Q(i);const C=hiss>0?cf/hiss:0;
  const bands=[];for(let f=1500;f*1.26<=top;f*=1.26)bands.push(E(f,f*1.26)/(f*.26));const bm=bands.reduce((a,b)=>a+b,0)/bands.length,pk=bm>0?Math.max(...bands)/bm:0;
  const hf=hiss/tot;lastC=hf>.3?C:0;
  window.__xr={C:Math.round(C),B,pk,hf,low,mid,hiss,r,noiseR};
  const i0=Math.round(3000/bw),i1=Math.min(n-1,Math.round(top/bw));let a=0;for(let i=i0;i<=i1;i++)a+=Q(i);const mq=a/(i1-i0+1),eps=mq*.001+1e-20;let g=0;for(let i=i0;i<=i1;i++)g+=Math.log(Q(i)+eps);const flat=mq>0?Math.exp(g/(i1-i0+1))/mq:0;
  window.__xr.flat=flat;
  const fric=hissOn&&flat>.1;if(!fric||(hf<.3&&!(hf>.06&&C>3500)))return pitch()>0||mid>hiss?"voice":"none";
  let k=pk<2.1?"soft":C>=B?"s":"sh";
  if(k!=="soft"&&low>.3*hiss&&pitch()>0)k=k==="s"?"z":"j";
  return k}
 /* ----- examples ----- */
 const R=Math.random,band=(f,lo,hi,s)=>f>=lo&&f<=hi?s*(.6+R()*.4):0;
 const EX={s:(f,t)=>t<1.6?["s",band(f,4500,10500,1)+.05*R()]:["none",0],
  sh:(f,t)=>t<1.6?["sh",band(f,1900,4400,.95)+.05*R()]:["none",0],
  z:(f,t)=>t<1.6?["z",band(f,4500,10000,.7)+band(f,95,330,1)+band(f,350,900,.25)]:["none",0],
  j:(f,t)=>{const u=t%1.2;return u<.06?["burst",.6+R()*.3]:u<.38?["j",band(f,1900,4400,.8)+band(f,95,330,.9)]:["none",0]},
  soft:(f,t)=>t<1.6?["soft",f>1000?.2+R()*.25:.05*R()]:["none",0],
  burst:(f,t)=>{const u=t%1.2;return u<.3?["none",0]:u<.35?["burst",.75+R()*.25]:u<.55?["burst",f<2500?.25+R()*.2:.05*R()]:["none",0]}};
 /* ----- draw loop ----- */
 loop(now=>{const img=x.getImageData(LX+4,0,W-LX-4,H);x.putImageData(img,LX,0);x.fillStyle="#000";x.fillRect(W-4,0,4,H);
  let k="none",col=(y)=>0;
  if(mode!=="live"){const key=mode==="good"?tgt:SND[tgt].bad,t=(now/1000)%2.4;const probe=EX[key](3000,t);k=probe[0];col=y=>EX[key](fOf(y),t)[1]}
  else if(MIC){k=analyse(now);if(tuning)tuneTick(now,k);if(k==="calib"){status("none","Stay quiet for 1 second…","");el.querySelector("#xt").textContent="Measuring the noise in your room (fan, AC, traffic)…";return}const m=MIC,bw=m.ac.sampleRate/m.an.fftSize;col=y=>{const i=Math.min(fd.length-1,Math.round(fOf(y)/bw));return Math.max(0,Math.min(1,(fd[i]+95)/60))}}
  if(k!=="none"){const [r,g,b]=rgb(CL[k][1]);for(let y=0;y<H;y+=3){const v=Math.min(1,col(y));if(v<.08)continue;x.fillStyle=`rgba(${r},${g},${b},${Math.min(1,v*1.25)})`;x.fillRect(W-4,y,4,3)}}
  if(mode==="live"&&lastC&&k!=="voice"){x.fillStyle="#fff";x.fillRect(W-4,yOf(lastC)-3,4,6)}
  // status
  if(mode==="live"&&!MIC){status("none","Tap “Start microphone”, then hold the sound","");return}
  if(k==="burst"&&mode==="live"&&tgt!=="f"&&tgt!=="j")k="none";
  hist.push(k);if(hist.length>14)hist.shift();const cnt={};hist.forEach(h=>cnt[h]=(cnt[h]||0)+1);const show=Object.entries(cnt).sort((a,b)=>b[1]-a[1])[0][0];
  coach(now,show);
  if(show!=="j")jHeld=now;
  // match meter
  if(mode==="live"){if(tgt==="j"){if(k==="burst")jStart=now;if((k==="j"||k==="voice")&&now-jStart<450)jEnd=now;if(jEnd&&k==="none"&&now-jStart<700&&now-jEnd<80){succ=Math.min(100,succ+40);jEnd=0}succ=Math.max(0,succ-.3)}
   else if(show!=="none")succ+=((matches(show)?100:near(show)?50:0)-succ)*.06}
  status(show,CL[show][0],mode==="live"?"Match: "+Math.round(succ)+"%":"Example");el.querySelector("#xbar").style.width=(mode==="live"?succ:0)+"%";if(!tuning&&mode==="live"&&MIC)el.querySelector("#xt").textContent=""});
 let cLast="",cAt=0,cAvg=0;
 function coach(now,show){const v=SND[tgt],hiss=["s","sh","z","j"].includes(tgt);
  if(lastC&&mode==="live")cAvg=cAvg?cAvg*.85+lastC*.15:lastC;
  // gauge (S/SH/Z/J only): where the centre of your hiss sits against the dividing line
  const g=el.querySelector("#cG");g.style.display=hiss?"":"none";
  if(hiss){const lo=2000,hi=9000,pos=f=>Math.max(0,Math.min(100,100*Math.log(f/lo)/Math.log(hi/lo)));
   el.querySelector("#cGb").style.left=pos(B)+"%";const d=el.querySelector("#cGd"),on=mode==="live"&&MIC&&lastC&&show!=="none"&&show!=="voice";
   d.style.opacity=on?1:.15;if(on)d.style.left=pos(cAvg)+"%";d.style.background=CL[show]?CL[show][1]:"#fff";
   const want=tgt==="s"||tgt==="z"?"right of":"left of";
   el.querySelector("#cGn").innerHTML=on?`Your hiss: <b>${(cAvg/1000).toFixed(1)} kHz</b> · the dot should be <b>${want}</b> the white line`:`The dot shows your hiss. For ${v.l} it should sit <b>${want}</b> the white line.`}
  const key=mode+show+tgt+(MIC?1:0);if(key===cLast&&now-cAt<400)return;cLast=key;cAt=now;
  el.querySelector("#cT").innerHTML=`<b style="color:${v.c}">${v.l}</b> as in “${v.w}”`;
  let H,D,ok=false;
  if(mode!=="live"){H=HEAR[show]||HEAR.none;D=[mode==="good"?"This is an example of a clear "+v.l+". Tap “Start microphone” and copy it.":"This is the common mistake. Compare it with the correct example."]}
  else if(!MIC){H=["Nothing yet","Tap “Start microphone” and allow the mic."];D=v.how}
  else{H=tgt==="f"&&show==="soft"?["F: a soft, spread-out hiss","Air is passing gently between the top teeth and the lower lip."]:HEAR[show]||HEAR.none;
   if(tgt==="j"&&show==="j"&&now-jHeld>600)D=DO.j.z;
   else if(matches(show)){ok=true;const edge=hiss&&lastC&&Math.abs(Math.log(cAvg/B))<.12;
    D=edge?[tgt==="s"||tgt==="z"?"It's an "+v.l+", but close to the SH line. Smile more and bring the tongue tip a little forward.":"It's an "+v.l+", but close to the S line. Push the lips further forward."]:["Correct! Hold it steady for 3 seconds.","Then say it in a word: “"+v.w+"”."]}
   else D=(DO[tgt]||{})[show]||DO[tgt].none}
  el.querySelector("#cH").innerHTML=`<b style="color:${(CL[show]||CL.none)[1]}">${(ok?"✓ ":"")+H[0]}</b><small>${H[1]}</small>`;
  el.querySelector("#cD").innerHTML=ok&&D.length>1?`<p class="xr-ok">${D.join(" ")}</p>`:D.length>1?`<ol>${D.map(d=>`<li>${d}</li>`).join("")}</ol>`:`<p>${D[0]}</p>`;
  el.querySelector("#cD").parentNode.classList.toggle("good",ok)}
 function matches(k){return tgt==="j"?k==="j":tgt==="f"?k==="soft":k===tgt}
 function near(k){if(!lastC)return false;const pair={s:"sh",sh:"s",z:"j",j:"z"}[tgt];return k===pair&&Math.abs(Math.log(lastC/B))<.12}
 function status(k,label,m){el.querySelector("#xd").style.background=CL[k][1];el.querySelector("#xl").innerHTML=(k==="none"?"":"You're saying: ")+"<b>"+label+"</b>";el.querySelector("#xm").textContent=m}
};


/* ---------- language ---------- */
function applyLang(){document.documentElement.lang=lang==="hi"?"hi":"en";
 document.querySelectorAll("[data-k]").forEach(e=>{const v=T(e.dataset.k);if(v!=null)e.textContent=v});
 document.querySelectorAll("[data-kp]").forEach(i=>i.placeholder=T(i.dataset.kp));
 document.querySelectorAll("#langs button").forEach(b=>b.classList.toggle("on",b.dataset.l===lang));
 document.querySelectorAll(".topics a").forEach(a=>{a.href=a.dataset.href+(lang==="en"?"":"?lang="+lang)});
 const msg=encodeURIComponent("["+P.waTag+"] "+T("wa_msg"));document.querySelectorAll(".wa-link").forEach(a=>a.href=WA+msg);
 const u=new URL(location.href);if(lang==="en")u.searchParams.delete("lang");else u.searchParams.set("lang",lang);history.replaceState(null,"",u);
 try{localStorage.setItem("vz-lang",lang)}catch(e){}
 const sp="../samples/"+P.code+"-"+lang;document.getElementById("smpBtn").href=sp+".pdf";document.getElementById("smpImgA").href=sp+".pdf";document.getElementById("smpImg").src=sp+".jpg";
 typeIdx=0;typed=0;checkResult()}
document.getElementById("langs").onclick=e=>{const b=e.target.closest("button");if(!b)return;lang=b.dataset.l;applyLang()};

/* ---------- typing tagline ---------- */
let typeIdx=0,typed=0,hold=0;const ty=document.getElementById("ty");
setInterval(()=>{const L=T("type");if(!L||!ty)return;const s=L[typeIdx%L.length];if(typed<=s.length){ty.textContent=s.slice(0,typed++)}else if(++hold>22){hold=0;typed=0;typeIdx++}},70);

/* ---------- hero waves + tilt ---------- */
(()=>{const c=document.getElementById("waves");if(!c)return;const x=c.getContext("2d");let vis=true,W,H;
 const fit=()=>{W=c.width=c.offsetWidth*Math.min(2,devicePixelRatio||1);H=c.height=c.offsetHeight*Math.min(2,devicePixelRatio||1)};fit();addEventListener("resize",fit);
 new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(c);
 const f=t=>{requestAnimationFrame(f);if(!vis)return;x.clearRect(0,0,W,H);
  for(let k=0;k<5;k++){x.beginPath();const a=H*(.06+.03*k),y0=H*(.55+.07*k),ph=t/1000*(0.5+k*.15);
   for(let i=0;i<=W;i+=8){const y=y0+Math.sin(i/W*6+ph+k)*a*Math.sin(t/2400+k)+Math.sin(i/W*15-ph*1.7)*a*.25;i?x.lineTo(i,y):x.moveTo(i,y)}
   x.strokeStyle=`rgba(${k%2?92:47},${k%2?200:143},${k%2?255:220},${.5-k*.07})`;x.lineWidth=2;x.stroke()}};
 if(!matchMedia("(prefers-reduced-motion:reduce)").matches)requestAnimationFrame(f)})();
(()=>{const sc=document.getElementById("sc"),tl=document.getElementById("tl");if(!sc)return;
 addEventListener("pointermove",e=>{const r=sc.getBoundingClientRect(),dx=(e.clientX-r.left)/r.width-.5,dy=(e.clientY-r.top)/r.height-.5;tl.style.transform=`rotateY(${dx*18}deg) rotateX(${-dy*14}deg)`});
 const g=document.querySelector(".cursor-glow");addEventListener("pointermove",e=>{g.style.left=e.clientX+"px";g.style.top=e.clientY+"px"})})();
(()=>{const c=document.getElementById("orb");if(!c)return;const x=c.getContext("2d");const f=t=>{requestAnimationFrame(f);x.clearRect(0,0,400,400);
 for(let r=0;r<4;r++){x.beginPath();for(let a=0;a<=Math.PI*2+.01;a+=.05){const rr=110+r*16+Math.sin(a*6+t/400+r)*8*Math.sin(t/900+r);const px=200+Math.cos(a)*rr,py=200+Math.sin(a)*rr;a?x.lineTo(px,py):x.moveTo(px,py)}
  x.strokeStyle=`rgba(92,200,255,${.75-r*.16})`;x.lineWidth=3;x.shadowColor="#5cc8ff";x.shadowBlur=18;x.stroke()}};requestAnimationFrame(f)})();

/* ---------- self-check ---------- */
const ans={};const qs=document.getElementById("qs");
qs.onclick=e=>{const b=e.target.closest("[data-q]");if(!b)return;ans[b.dataset.q]=+b.dataset.o;qs.querySelectorAll(`[data-q="${b.dataset.q}"]`).forEach(c=>c.classList.toggle("on",c===b));
 document.getElementById("bar").style.width=Object.keys(ans).length*25+"%";checkResult()};
function checkResult(){if(Object.keys(ans).length<4)return;const often=Object.values(ans).filter(v=>v===1).length,some=Object.values(ans).filter(v=>v===2).length;
 document.getElementById("resh").textContent=T(often>=1||some>=2?"res_hi":"res_lo");
 let en=document.getElementById("resent");if(!en){en=document.createElement("p");en.id="resent";en.className="res-ent";document.getElementById("resh").after(en)}en.textContent=P.topic==="voice"&&ans[1]&&ans[1]<=2?T("res_ent"):"";en.style.display=en.textContent?"":"none";
 const EN=["Often","Sometimes","Rarely"];document.getElementById("reswa").href=WA+encodeURIComponent("["+P.waTag+" · self-check] My answers: "+[0,1,2,3].map(i=>(i+1)+") "+EN[ans[i]-1]).join(", ")+". My city: ");
 document.getElementById("res").style.display="block"}

/* ---------- speech lab ---------- */
const stage=document.getElementById("demo"),lt=document.getElementById("labtabs");
function tool(id){stop.forEach(fn=>fn());stop=[];micOff();cur=id;lt.querySelectorAll(".chip").forEach(c=>c.classList.toggle("on",c.dataset.t===id));
 document.getElementById("tt").dataset.k="tool_"+id+"_t";document.getElementById("td").dataset.k="tool_"+id+"_d";
 document.getElementById("tt").textContent=T("tool_"+id+"_t");document.getElementById("td").textContent=T("tool_"+id+"_d");
 stage.innerHTML="";D[id](stage);}
lt.onclick=e=>{const b=e.target.closest(".chip");if(b)tool(b.dataset.t)};
let labOn=false;new IntersectionObserver(es=>{if(es[0].isIntersecting&&!labOn){labOn=true;tool(P.tools[0])}},{rootMargin:"200px"}).observe(document.getElementById("stage"));

/* ---------- free sample: ask for a number first ---------- */
try{const q=new URLSearchParams(location.search),gc=q.get("gclid")||q.get("gbraid")||q.get("wbraid");if(gc)sessionStorage.setItem("vz_gclid",gc);if(gc||q.get("gad_source"))sessionStorage.setItem("vz_ad","1")}catch(e){}
const ss=k=>{try{return sessionStorage.getItem(k)||""}catch(e){return ""}};
const modal=document.getElementById("smpModal"),ph=document.getElementById("smpPhone"),er=document.getElementById("smpErr");
function badNumber(n){if(/^(\d)\1{9}$/.test(n))return true;let up=true,dn=true;for(let i=1;i<10;i++){const a=+n[i-1],b=+n[i];if(b!==(a+1)%10)up=false;if(b!==(a+9)%10)dn=false}return up||dn}
function openSmp(ev){ev.preventDefault();er.textContent="";try{ph.value=localStorage.getItem("vz-phone")||""}catch(e){}ph.value=clean(ph.value);count();modal.hidden=false;document.body.style.overflow="hidden";setTimeout(()=>ph.focus(),50)}
function closeSmp(){modal.hidden=true;document.body.style.overflow=""}
document.getElementById("smpBtn").onclick=openSmp;document.getElementById("smpImgA").onclick=openSmp;
document.getElementById("smpX").onclick=closeSmp;modal.onclick=e=>{if(e.target===modal)closeSmp()};addEventListener("keydown",e=>{if(e.key==="Escape"&&!modal.hidden)closeSmp()});
document.querySelectorAll("[data-kp]").forEach(i=>i.placeholder=T(i.dataset.kp));
/* digits only, at most 10: letters, spaces and symbols are removed as you type; a pasted or autofilled +91 / 0 is dropped */
function clean(v){let d=v.replace(/\D/g,"");if(d.length>10){if(d.length===12&&d.startsWith("91"))d=d.slice(2);else if(d.length===11&&d.startsWith("0"))d=d.slice(1);else d=d.slice(0,10)}return d.replace(/^0+/,"")}
function count(){const n=ph.value.length,c=document.getElementById("smpCount");c.textContent=n===0?"":n===9?T("m_left1"):n<10?T("m_left").replace("{n}",10-n):T("m_full");c.classList.toggle("ok",n===10)}
ph.addEventListener("input",()=>{const d=clean(ph.value);if(d!==ph.value)ph.value=d;er.textContent="";count()});
document.getElementById("smpForm").onsubmit=e=>{e.preventDefault();const n=clean(ph.value);ph.value=n;count();
 if(n.length!==10){er.textContent=T("m_len");ph.focus();return}
 if(!/^[6-9]/.test(n)||badNumber(n)){er.textContent=T("m_err");return}
 try{localStorage.setItem("vz-phone",n)}catch(e){}
 const file="../samples/"+P.code+"-"+lang+".pdf",a=document.createElement("a");a.href=file;a.download="Vocalzz-free-sample-"+P.code+"-"+lang+".pdf";document.body.appendChild(a);a.click();a.remove();
 try{fetch("https://book.vocalzz.com/api/callback",{method:"POST",keepalive:true,headers:{"Content-Type":"application/json"},body:JSON.stringify({phone:n,topic:P.cbTopic,best_time:"asap",page:location.pathname+"free-sample-"+lang,gclid:ss("vz_gclid"),from_ad:ss("vz_ad"),website:document.getElementById("smpHp").value,consent:"yes"})}).catch(()=>{})}catch(e){}
 if(window.dataLayer)dataLayer.push({event:"sample_download",topic:P.code,lang});
 closeSmp()};

/* ---------- journey ---------- */
document.getElementById("weeks").onclick=e=>{const b=e.target.closest(".wk");if(b)b.classList.toggle("flip")};
let wkOn=false;new IntersectionObserver(es=>{if(es[0].isIntersecting&&!wkOn){wkOn=true;document.querySelectorAll(".wk").forEach((b,i)=>setTimeout(()=>{b.classList.add("flip");setTimeout(()=>b.classList.remove("flip"),900)},200+i*110))}},{threshold:.4}).observe(document.getElementById("weeks"));

/* ---------- reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll(".rv").forEach(e=>io.observe(e));
applyLang();

}
