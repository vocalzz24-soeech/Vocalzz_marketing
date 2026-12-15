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
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

/* ---------- microphone (real, on-device) ---------- */
let MIC=null;
async function mic(){if(MIC)return MIC;if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia)throw new Error("nomic");
 const st=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}});
 const ac=new (window.AudioContext||window.webkitAudioContext)();await ac.resume();const an=ac.createAnalyser();an.fftSize=2048;an.smoothingTimeConstant=0;
 ac.createMediaStreamSource(st).connect(an);MIC={st,ac,an,buf:new Float32Array(2048),fb:new Uint8Array(an.frequencyBinCount)};return MIC}
function micOff(){if(MIC){MIC.st.getTracks().forEach(t=>t.stop());try{MIC.ac.close()}catch(e){}MIC=null}}
function rms(){const m=MIC;if(!m)return 0;m.an.getFloatTimeDomainData(m.buf);let r=0;for(const v of m.buf)r+=v*v;return Math.sqrt(r/m.buf.length)}
function pitch(){const m=MIC;if(!m)return 0;const b=m.buf;m.an.getFloatTimeDomainData(b);let r=0;for(const v of b)r+=v*v;if(Math.sqrt(r/b.length)<.01)return 0;
 const sr=m.ac.sampleRate,lo=Math.floor(sr/400),hi=Math.min(Math.floor(sr/60),b.length-200);let best=0,bo=-1,e0=0;for(let i=0;i<b.length;i++)e0+=b[i]*b[i];
 for(let o=lo;o<hi;o++){let c=0;for(let i=0;i<b.length-o;i+=2)c+=b[i]*b[i+o];if(c>best){best=c;bo=o}}return bo>0&&best/(e0/2)>.3?sr/bo:0}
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
 el.innerHTML=`<div class="two"><svg viewBox="0 0 300 240" id="mo" style="width:100%;background:#071c36;border-radius:14px"><defs><marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#7fd3ff"/></marker></defs>
 <path d="M52,20 L250,20 L250,124 L226,124 C228,106 222,92 205,86 C165,76 105,84 82,97 C76,93 70,94 62,99 L52,99 Z" fill="#1d4d80"/><path d="M62,99 C70,94 76,93 82,97 C105,84 165,76 205,86 C222,92 228,108 224,124" fill="none" stroke="#7fd3ff" stroke-width="3"/>
 <rect x="252" y="20" width="48" height="220" fill="#1d4d80"/><path d="M20,150 Q30,205 64,240 L64,156 L52,156 Z" fill="#1d4d80"/><path id="tg" fill="#f08e9b" stroke="#ffd0d6" stroke-width="2"/>
 <path d="M52,95 L62,95 L62,121 Q57,128 52,121 Z" fill="#fff"/><path d="M52,134 Q57,127 62,134 L62,157 L52,157 Z" fill="#fff"/><path d="M14,97 Q28,86 52,91 L53,114 Q34,118 18,110 Z" fill="#e59a9a"/><path d="M18,139 Q34,132 53,135 L53,154 Q30,163 16,152 Z" fill="#e59a9a"/>
 <circle id="ct" r="11" fill="none" stroke-width="3"/><path id="air" fill="none" stroke="#7fd3ff" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#ar)"><animate attributeName="stroke-dashoffset" from="26" to="0" dur=".7s" repeatCount="indefinite"/></path>
 <g id="x" stroke="#ff6b6f" stroke-width="4" stroke-linecap="round" opacity="0"><path d="M150,165 l16,16 M166,165 l-16,16"/></g></svg>
 <div><div class="row" id="snd">${["T","P","R","K","S"].map(k=>`<button class="chip${k==="T"?" on":""}" data-k="${k}">${P[k].l}</button>`).join("")}</div>
 <div class="row" style="margin-top:8px" id="md"><button class="chip" data-m="bad">✗ Hard press</button><button class="chip on" data-m="ok">✓ Light contact</button></div><p class="explain" id="ex"></p></div></div>`;
 let k="T",mode="ok",now=tp(P.rest,false);
 const run=()=>{const p=P[k],h=mode==="bad",to=tp(p,h),from=now.slice(),t0=performance.now(),tg=el.querySelector("#tg");
  const f=t=>{const q=Math.min(1,(t-t0)/600),e=q<.5?2*q*q:1-((-2*q+2)**2)/2;now=from.map((v,i)=>v+(to[i]-v)*e);tg.setAttribute("d",pd(now));if(q<1&&cur==="tongue")requestAnimationFrame(f)};requestAnimationFrame(f);
  const ct=el.querySelector("#ct");ct.setAttribute("cx",p.c[0]);ct.setAttribute("cy",p.c[1]);ct.setAttribute("stroke",h?"#ff6b6f":"#4ee39b");
  el.querySelector("#air").setAttribute("d",h?"":(p.air===2?"M244,228 L244,160 C244,118 205,106 150,106 C108,106 88,104 79,104 C67,108 60,124 10,126":"M244,228 L244,165 C244,126 205,116 150,116 C112,116 96,114 86,115 C74,118 62,124 10,124"));
  el.querySelector("#x").setAttribute("opacity",h?1:0);el.querySelector("#ex").innerHTML=h?p.bad:p.ok};
 el.querySelector("#snd").onclick=e=>{const b=e.target.closest(".chip");if(!b)return;k=b.dataset.k;el.querySelectorAll("#snd .chip").forEach(c=>c.classList.toggle("on",c===b));run()};
 el.querySelector("#md").onclick=e=>{const b=e.target.closest(".chip");if(!b)return;mode=b.dataset.m;el.querySelectorAll("#md .chip").forEach(c=>c.classList.toggle("on",c===b));run()};
 later(run,200)};

D.vbox=el=>{const TX={breath:"<b>Breathing:</b> folds wide open, air moves freely.",easy:"<b>Easy start:</b> air flows first, then the folds close gently and vibrate.",hard:"<b>Hard start:</b> folds snap shut first. Pressure builds, then the sound bursts out.",block:"<b>Block:</b> folds lock tight. Air can't pass, so no sound comes."};
 el.innerHTML=`<canvas id="vb" width="720" height="520"></canvas><div class="row" id="vm" style="margin-top:10px"><button class="chip" data-m="breath">Breathing</button><button class="chip on" data-m="easy">✓ Easy start</button><button class="chip" data-m="hard">✗ Hard start</button><button class="chip" data-m="block">✗ Block</button></div><p class="explain" id="vt"></p>`;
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

D.breath=el=>{el.innerHTML=`<div class="orbwrap"><div class="orb" id="orb"></div></div><div class="orbtxt" id="ot">Press start</div><div class="row" style="justify-content:center;margin-top:12px"><button class="btn pri" id="go">▶ Start</button></div>`;
 const orb=el.querySelector("#orb"),ot=el.querySelector("#ot");let run=false,h=[];
 const cycle=()=>{if(!run)return;ot.textContent="Breathe in…";orb.style.transform="scale(1.9)";h.push(later(()=>{ot.textContent="Let a little air out…"},4000));h.push(later(()=>{ot.textContent="Start softly: “Hello”";orb.style.transform="scale(1)"},5500));h.push(later(cycle,10000))};
 el.querySelector("#go").onclick=function(){run=!run;this.textContent=run?"■ Stop":"▶ Start";if(run)cycle();else{h.forEach(clearTimeout);orb.style.transform="scale(1)";ot.textContent="Press start"}};stop.push(()=>{run=false})};

D.pace=el=>{const S1="Hello, | my name is Aman. | I finished my degree in commerce, | and I am excited | about this role.";
 el.innerHTML=`<div class="line" id="ln"></div><div class="row" style="margin-top:14px"><button class="btn pri" id="pl">▶ Read with me</button><label style="color:var(--mut);font-size:14px">Speed <input type="range" id="sp" min="1" max="3" value="1" style="accent-color:var(--cyan)"> <span id="spl">Slow</span></label></div>`;
 const ln=el.querySelector("#ln"),tk=[];S1.split(" ").forEach(w=>{const s=document.createElement("span");if(w==="|"){s.className="br";s.textContent="pause"}else s.textContent=w;ln.appendChild(s);ln.appendChild(document.createTextNode(" "));tk.push(s)});
 const sp=el.querySelector("#sp");sp.oninput=()=>el.querySelector("#spl").textContent=["Slow","Comfortable","Brisk"][sp.value-1];let r=null;
 el.querySelector("#pl").onclick=function(){if(r){clearTimeout(r);r=null;this.textContent="▶ Read with me";tk.forEach(t=>t.classList.remove("on","done"));return}this.textContent="■ Stop";let i=0;const base=[560,420,320][sp.value-1];
  const st=()=>{tk.forEach((t,k)=>{t.classList.toggle("on",k===i);t.classList.toggle("done",k<i)});if(i>=tk.length){el.querySelector("#pl").textContent="↺ Again";r=null;return}const p=tk[i].className==="br";i++;r=later(st,p?base*2.2:base)};st()}};

D.warm=el=>{const TIPS=["Start with your name, slowly and softly.","Pause after each sentence. Pauses sound confident.","Light touch on the first sound.","Talk about one thing you're proud of.","Finish strong, then smile."];
 el.innerHTML=`<div class="row" style="gap:22px;align-items:center"><div class="ring"><svg width="170" height="170"><circle cx="85" cy="85" r="74" stroke="rgba(255,255,255,.1)" stroke-width="12" fill="none"/><circle id="arc" cx="85" cy="85" r="74" stroke="var(--acc2)" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="465" stroke-dashoffset="0"/></svg><div class="t" id="sec">60</div></div>
 <div style="flex:1;min-width:200px"><div style="font-size:22px;font-weight:800">“Tell me about yourself.”</div><p class="explain" id="tip">${TIPS[0]}</p><button class="btn pri" id="go">▶ Start</button></div></div>`;
 let h=null;el.querySelector("#go").onclick=function(){if(h){clearInterval(h);h=null;this.textContent="▶ Start";return}let s=60;this.textContent="■ Stop";
  h=setInterval(()=>{s--;el.querySelector("#sec").textContent=s;el.querySelector("#arc").style.strokeDashoffset=465*(1-s/60);el.querySelector("#tip").textContent=TIPS[Math.min(4,Math.floor((60-s)/12))];if(s<=0){clearInterval(h);h=null;el.querySelector("#go").textContent="↺ Again"}},1000);stop.push(()=>clearInterval(h))}};

D.phone=el=>{const C=[["Hello, am I speaking with you about the interview?","Yes, this is ___. Good evening.","Light touch on the first sound of ‘Yes’."],["We'd like to schedule your interview. Is Tuesday at 11 okay?","Yes, Tuesday at 11 works for me.","Pause after ‘Yes’. Pauses sound calm."],["Great. Could you confirm your email?","Sure. It's ___ at gmail dot com.","Easy start on ‘Sure’: air first, then voice."],["Thank you. See you on Tuesday.","Thank you so much. Have a good day.","Smile as you say it. Your voice sounds warmer."]];
 el.innerHTML=`<div class="phone ringing" id="ph"><div style="color:var(--mut);font-size:13px" id="st">Incoming call</div><div class="avatar">HR</div><div style="font-weight:800;margin-top:10px">HR · Infotech Pvt Ltd</div><div id="body" style="width:100%;margin-top:10px"></div><label style="font-size:13px;color:var(--mut);margin-top:8px"><input type="checkbox" id="vad"> 🎙 Move on when I finish speaking</label><div id="vs" style="font-size:12px;color:var(--cyan);min-height:16px"></div><div class="callbtns" id="cb"><button class="round" style="background:#e0464a" id="no">✕</button><button class="round" style="background:#25d366" id="yes">✆</button></div></div>`;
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
 el.innerHTML=`<div class="two"><div class="pool" id="pool"></div><div><div class="stack" id="stk"></div><div class="row" style="margin-top:8px"><button class="btn" id="rs">↺ Reset</button><a class="btn wa" id="sl" href="#">Send on WhatsApp</a></div></div></div>`;
 const pool=el.querySelector("#pool"),stk=el.querySelector("#stk");
 const draw=()=>{pool.innerHTML=items.map(t=>`<button class="${order.includes(t)?"used":""}">${t}</button>`).join("")};
 pool.onclick=e=>{const b=e.target.closest("button");if(!b)return;const t=b.textContent;order.push(t);const d=document.createElement("div");d.className="blk";const n=order.length;d.style.background=`color-mix(in srgb,var(--acc2) ${100-n*7}%,#ffffff)`;d.style.width=(100-(n-1)*4)+"%";d.innerHTML=`${esc(t)}<small>Step ${n}</small>`;stk.appendChild(d);
  el.querySelector("#sl").href=WA+encodeURIComponent("[Online Programme · Fear ladder] My ladder (easy → hard): "+order.join(" → ")+". My city: ");draw()};
 el.querySelector("#rs").onclick=()=>{order=[];stk.innerHTML="";draw()};draw()};

D.meters=el=>{el.innerHTML=`<div class="row" id="mm"><button class="chip on" data-m="line">Pitch line</button><button class="chip" data-m="game">Target game</button><button class="chip" data-m="loud">Loudness</button></div>
 <div class="row" style="margin-top:10px"><button class="btn pri" id="mic">🎙 Start microphone</button><span id="rd" style="color:var(--mut)"></span></div>
 <label id="zl" style="display:none;margin-top:8px;color:var(--mut);font-size:14px">Target pitch <input type="range" id="zt" min="80" max="300" value="120" style="accent-color:var(--cyan);vertical-align:middle"> <b id="ztv">120 Hz</b> (± 10%)</label>
 <canvas id="cv" width="720" height="340" style="margin-top:10px;background:#071c36"></canvas>`;
 const c=el.querySelector("#cv"),x=c.getContext("2d"),W=720,H=340,rd=el.querySelector("#rd"),zt=el.querySelector("#zt");let mode="line",hist=[],val=0,lvl=0,inz=0,tot=0,last=0;
 zt.oninput=()=>{el.querySelector("#ztv").textContent=zt.value+" Hz";inz=0;tot=0};
 el.querySelector("#mm").onclick=e=>{const b=e.target.closest(".chip");if(!b)return;mode=b.dataset.m;hist=[];inz=0;tot=0;el.querySelector("#zl").style.display=mode==="game"?"block":"none";el.querySelectorAll("#mm .chip").forEach(q=>q.classList.toggle("on",q===b))};
 el.querySelector("#mic").onclick=async function(){try{await mic();this.textContent="● Listening";this.disabled=true}catch(e){rd.textContent=micMsg(e)}};
 const y=hz=>H-24-(Math.log2(hz/60)/Math.log2(400/60))*(H-48);
 loop(()=>{const a2=acc();x.clearRect(0,0,W,H);x.font="12px Inter,sans-serif";
  if(!MIC){x.fillStyle="#9fc6ee";x.font="600 18px Inter,sans-serif";x.textAlign="center";x.fillText("Tap “Start microphone”, then hum or speak",W/2,H/2);x.textAlign="left";return}
  if(mode==="line"||mode==="game"){const hz=pitch();if(hz)last=hz;
   x.strokeStyle="rgba(127,211,255,.12)";x.fillStyle="rgba(127,211,255,.6)";[80,120,160,220,300].forEach(h=>{x.beginPath();x.moveTo(50,y(h));x.lineTo(W,y(h));x.stroke();x.fillText(h+" Hz",4,y(h)+4)});
   if(mode==="line"){hist.push(hz);if(hist.length>220)hist.shift();x.strokeStyle=a2;x.lineWidth=4;x.shadowColor=a2;x.shadowBlur=14;x.beginPath();let pen=false;
    hist.forEach((h,i)=>{const px=50+i*((W-60)/220);if(h){pen?x.lineTo(px,y(h)):x.moveTo(px,y(h));pen=true}else pen=false});x.stroke();x.shadowBlur=0;rd.textContent=hz?"Your pitch: "+Math.round(hz)+" Hz":"Listening… hum or speak"}
   else{const t=+zt.value,lo=t*.9,hi=t*1.1;x.fillStyle="rgba(47,227,154,.15)";x.fillRect(50,y(hi),W-50,y(lo)-y(hi));x.fillStyle="#2fe39a";x.fillText("Target zone",56,y(hi)-6);
    if(hz){val=val?val+(hz-val)*.3:hz;tot++;const ok=val>=lo&&val<=hi;if(ok)inz++;x.fillStyle=ok?"#2fe39a":a2;x.shadowColor=x.fillStyle;x.shadowBlur=24;x.beginPath();x.arc(W/2,y(Math.max(62,Math.min(390,val))),18,0,7);x.fill();x.shadowBlur=0}
    rd.textContent=tot?"In the zone: "+Math.round(inz/tot*100)+"% of the time":"Hum steadily to move the dot"}}
  else{const r=rms(),db=20*Math.log10(r+1e-6);lvl+=((Math.max(0,Math.min(1,(db+55)/45)))-lvl)*.2;const bw=W-80,g=x.createLinearGradient(40,0,40+bw,0);g.addColorStop(0,"#2fe39a");g.addColorStop(.6,a2);g.addColorStop(1,"#ff5c63");
   x.fillStyle="rgba(255,255,255,.06)";x.fillRect(40,H/2-30,bw,60);x.fillStyle=g;x.fillRect(40,H/2-30,bw*lvl,60);x.fillStyle="#cfeaff";x.font="700 16px Inter,sans-serif";x.fillText("Too soft",40,H/2+60);x.fillText("Good",40+bw*.45,H/2+60);x.fillText("Loud",40+bw*.88,H/2+60);
   rd.textContent=lvl<.25?"Too soft":lvl<.8?"Good speaking level":"Loud"}})};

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
 el.innerHTML=`<ol class="xr-steps"><li>Pick a sound</li><li>Read how to say it</li><li>Tap <b>Start microphone</b> and hold the sound for 3 seconds</li><li>See its colour and your match</li></ol>
 <div class="xr-pick" id="xp">${Object.entries(SND).map(([k,v])=>`<button class="xr-card" data-k="${k}" style="--c:${v.c}"><b>${v.l}</b><small>${v.w}</small></button>`).join("")}</div>
 <div class="xr-grid"><div class="xr-how" id="xh"></div>
 <div><div class="row"><button class="btn pri" id="mic">🎙 Start microphone</button><button class="chip" id="exg">▶ Example: correct</button><button class="chip" id="exb">▶ Example: mistake</button></div>
 <div class="xr-cv"><canvas id="xc" width="720" height="320"></canvas><canvas id="xo" width="720" height="320"></canvas></div>
 <div class="xr-now"><span id="xd"></span><span id="xl">Tap “Start microphone”</span><span class="xr-m" id="xm"></span></div>
 <div class="meter"><i id="xbar"></i></div><p class="xr-tip" id="xt">&nbsp;</p>
 <div class="xr-leg">${Object.entries(CL).filter(([k])=>k!=="none").map(([k,v])=>`<span><i style="background:${v[1]}"></i>${v[0]}</span>`).join("")}</div></div></div>`;
 const c=el.querySelector("#xc"),x=c.getContext("2d"),o=el.querySelector("#xo"),ox=o.getContext("2d"),W=720,H=c.clientWidth&&c.clientWidth<600?560:320,F0=80,F1=11000,LX=52;c.height=o.height=H;
 const yOf=f=>H*(1-Math.log(f/F0)/Math.log(F1/F0)),fOf=y=>F0*Math.pow(F1/F0,1-y/H);
 let tgt="s",mode="live",hist=[],prevT=[],burstUntil=0,jEnd=0,jStart=0,succ=0;
 const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
 function overlay(){const v=SND[tgt];ox.clearRect(0,0,W,H);const zone=(lo,hi,lab)=>{const y1=yOf(hi),y2=yOf(lo);ox.fillStyle=v.c+"22";ox.fillRect(LX,y1,W-LX,y2-y1);ox.strokeStyle=v.c+"aa";ox.setLineDash([6,5]);ox.strokeRect(LX+1,y1,W-LX-2,y2-y1);ox.setLineDash([]);
   ox.fillStyle=v.c;ox.font="800 22px Inter,sans-serif";ox.textAlign="right";ox.fillText(lab,W-10,y1+26);ox.textAlign="left"};
  zone(v.zone[0],v.zone[1],v.l+" zone");if(v.voice)zone(90,350,"voice");
  ox.fillStyle="#05121f";ox.fillRect(0,0,LX,H);ox.fillStyle="#9fc6ee";ox.font="700 15px Inter,sans-serif";
  [["high",8000],["",4000],["mid",2000],["",1000],["low",300]].forEach(([t,f])=>{const y=yOf(f);ox.fillText(t||(f/1000+"k"),4,y+4)});}
 function how(){const v=SND[tgt];el.querySelector("#xh").innerHTML=`<h4 style="color:${v.c}">How to say ${v.l} <span>(as in “${v.w}”)</span></h4><ol>${v.how.map(h=>`<li>${h}</li>`).join("")}</ol>
  <p class="xr-see">🎯 <b>What you should see:</b> ${v.see}</p><p class="xr-mis">⚠ <b>Common mistake:</b> ${v.mis}</p>`;
  el.querySelectorAll(".xr-card").forEach(b=>b.classList.toggle("on",b.dataset.k===tgt));overlay();hist=[];succ=0}
 el.querySelector("#xp").onclick=e=>{const b=e.target.closest(".xr-card");if(b){tgt=b.dataset.k;how()}};
 const setMode=m=>{mode=m;el.querySelector("#exg").classList.toggle("on",m==="good");el.querySelector("#exb").classList.toggle("on",m==="bad")};
 el.querySelector("#exg").onclick=()=>setMode(mode==="good"?"live":"good");el.querySelector("#exb").onclick=()=>setMode(mode==="bad"?"live":"bad");
 el.querySelector("#mic").onclick=async function(){try{await mic();this.textContent="● Listening";this.disabled=true;setMode("live")}catch(e){el.querySelector("#xt").textContent=micMsg(e)}};
 how();
 /* ----- live analysis ----- */
 let fd=null,prevSb=0,prevMid=0,jHeld=0;
 function analyse(now){const m=MIC;if(!fd||fd.length!==m.an.frequencyBinCount)fd=new Float32Array(m.an.frequencyBinCount);m.an.getFloatFrequencyData(fd);
  const bw=m.ac.sampleRate/m.an.fftSize,E=(lo,hi)=>{let s=0;for(let i=Math.max(1,Math.round(lo/bw));i<=Math.min(fd.length-1,Math.round(hi/bw));i++)s+=Math.pow(10,fd[i]/10);return s};
  const low=E(90,350),mid=E(400,1700),shb=E(1800,4500),sb=E(4500,11000),tot=low+mid+shb+sb,r=rms();
  const avg=prevT.length?prevT.reduce((a,b)=>a+b,0)/prevT.length:tot;prevT.push(tot);if(prevT.length>6)prevT.shift();
  if(r<.006){return "none"}
  if(tot>8*avg&&avg>0&&sb>4*(prevSb||1e-12)&&mid>4*(prevMid||1e-12)){burstUntil=now+70}prevSb=sb;prevMid=mid;
  if(now<burstUntil)return "burst";
  const hiss=shb+sb,hf=hiss/tot,ds=sb/6500,dsh=shb/2700,vo=low/(hiss+1e-12);
  // hiss is noise: flat inside its band. A vowel's harmonics are peaky.
  const FL=(lo,hi)=>{let g=0,a=0,n=0;for(let i=Math.round(lo/bw);i<=Math.min(fd.length-1,Math.round(hi/bw));i++){const p=Math.pow(10,fd[i]/10);g+=Math.log(p+1e-30);a+=p;n++}return Math.exp(g/n)/(a/n+1e-30)};
  const fS=FL(4800,9000),fSh=FL(2000,4300);
  window.__xr={low,mid,shb,sb,hf,fS,fSh,ds,dsh,vo,r};
  let k;
  if(hf>.4||(sb/tot>.03&&fS>.2)||(shb/tot>.05&&fSh>.2)){
   if(ds>2.2*dsh)k="s";else if(dsh>2.2*ds)k="sh";else k="soft";
   if(k!=="soft"&&low>.3*hiss)k=k==="s"?"z":"j";}
  else k="voice";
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
  else if(MIC){k=analyse(now);const m=MIC,bw=m.ac.sampleRate/m.an.fftSize;col=y=>{const i=Math.min(fd.length-1,Math.round(fOf(y)/bw));return Math.max(0,Math.min(1,(fd[i]+95)/60))}}
  if(k!=="none"){const [r,g,b]=rgb(CL[k][1]);for(let y=0;y<H;y+=3){const v=Math.min(1,col(y));if(v<.08)continue;x.fillStyle=`rgba(${r},${g},${b},${Math.min(1,v*1.25)})`;x.fillRect(W-4,y,4,3)}}
  // status
  if(mode==="live"&&!MIC){status("none","Tap “Start microphone”, then hold the sound","");return}
  if(k==="burst"&&mode==="live"&&tgt!=="f"&&tgt!=="j")k="none";
  hist.push(k);if(hist.length>14)hist.shift();const cnt={};hist.forEach(h=>cnt[h]=(cnt[h]||0)+1);const show=Object.entries(cnt).sort((a,b)=>b[1]-a[1])[0][0];
  let tip="";
  if(mode!=="live"){tip=mode==="good"?"This is what a clear "+SND[tgt].l+" looks like.":"This is the common mistake. Compare it with the correct example."}
  else if(show==="none")tip="Hold the sound for 3 seconds.";
  else if(show==="voice")tip="That's your voice (a vowel). Now try just the "+SND[tgt].l+" sound and hold it.";
  else if(tgt==="j"&&show==="j"&&now-jHeld>600)tip="Too long: J is a quick touch-and-release. Say “j-ob”, short.";
  else if(matches(show))tip="✓ Good! That looks like a clear "+SND[tgt].l+". Keep it steady.";
  else tip=(TIP[tgt]||{})[show]||"Read the steps on the left and try again.";
  if(show!=="j")jHeld=now;
  // match meter
  if(mode==="live"){if(tgt==="j"){if(k==="burst")jStart=now;if((k==="j"||k==="voice")&&now-jStart<450)jEnd=now;if(jEnd&&k==="none"&&now-jStart<700&&now-jEnd<80){succ=Math.min(100,succ+40);jEnd=0}succ=Math.max(0,succ-.3)}
   else if(show!=="none")succ+=((matches(show)?100:0)-succ)*.06}
  status(show,CL[show][0],mode==="live"?"Match: "+Math.round(succ)+"%":"Example");el.querySelector("#xbar").style.width=(mode==="live"?succ:0)+"%";el.querySelector("#xt").textContent=tip});
 function matches(k){return tgt==="j"?k==="j":tgt==="f"?k==="soft":k===tgt}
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
