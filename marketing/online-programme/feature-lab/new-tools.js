/* ===== New demo tools (Dec 2026). Inserted into index.html between NEW-TOOLS markers by add_new_tools.py ===== */
/* raw microphone samples in small blocks (~5-11 ms), for timing-sensitive tools */
function micTap(fn,size){const m=MIC;if(!m)return()=>{};const src=m.ac.createMediaStreamSource(m.st),sp=m.ac.createScriptProcessor(size||512,1,1),g=m.ac.createGain();g.gain.value=0;
 sp.onaudioprocess=e=>fn(e.inputBuffer.getChannelData(0),m.ac.sampleRate);src.connect(sp);sp.connect(g);g.connect(m.ac.destination);
 const off=()=>{try{sp.onaudioprocess=null;src.disconnect();sp.disconnect();g.disconnect()}catch(e){}};stop.push(off);return off}
const blockRms=b=>{let r=0;for(let i=0;i<b.length;i++)r+=b[i]*b[i];return Math.sqrt(r/b.length)};
const openTool=id=>{if(window.__vzOpen)window.__vzOpen(id);else location.hash="f-"+id};
const lsGet=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},lsSet=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const today=()=>{const d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
const dayStreak=days=>{const set=new Set(days);let n=0;const d=new Date();if(!set.has(today()))d.setDate(d.getDate()-1);
 for(;;){const k=d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");if(set.has(k)){n++;d.setDate(d.getDate()-1)}else break}return n};

/* ---------- 1. Easy-start meter: how fast the loudness rises when a word starts ---------- */
D.onset=el=>{const WORDS=["Apple","I am ready","Open","Every day","Umbrella","Hello","My name is…"];let wi=0;
 el.innerHTML=`${guide(["Tap <b>Start microphone</b> and stay quiet for 1 second.","Say the word on the screen once, in your normal voice, then stop.","Look at the colour: <b style='color:#ff6b6f'>red = hard start</b>, <b style='color:#2fe39a'>green = gentle start</b>. Aim for 3 greens in a row."],"The sound grows smoothly at the start, like a car pulling away gently, not a door slamming.")}
 <div class="row"><button class="btn pri" id="om">🎙 Start microphone</button><button class="chip" id="ow">Next word ↻</button></div>
 <div class="on-word">Say: <b id="owd">${WORDS[0]}</b></div>
 <div class="on-res" id="or"><span class="on-badge" id="ob">–</span><span id="ot">Waiting for your first word…</span></div>
 <canvas id="oc" width="720" height="250" style="background:#061a33;margin-top:8px"></canvas>
 <div class="on-hist"><span>Last tries:</span><span id="oh"></span><span id="os"></span></div>
 <p class="vm-note">How it works: it times how quickly your voice goes from quiet to full loudness. Under about 35 ms is a hard start; over about 80 ms is gentle. A rough practice guide, not a test.</p>`;
 const c=el.querySelector("#oc"),x=c.getContext("2d"),W=720,H=250,$=s=>el.querySelector(s);
 let noise=null,cal=[],state="off",cap=[],pre=[],quiet=0,bd=0,hist=lsGet("vz_onset",[]).slice(-8),last=null;
 const COL={hard:"#ff6b6f",med:"#ffb547",gentle:"#2fe39a"},LAB={hard:"Hard start",med:"Medium start",gentle:"Gentle start ✓"},TIP={hard:"Too sudden. Let a little air out first (a soft “h”), then let the word grow.",med:"Nearly there. Start even softer and let the word grow.",gentle:"Lovely gentle start. Do it again to make it a habit."};
 const drawHist=()=>{$("#oh").innerHTML=hist.map(h=>`<i style="background:${COL[h]}"></i>`).join("");let run=0;for(let i=hist.length-1;i>=0&&hist[i]==="gentle";i--)run++;$("#os").textContent=run>=3?"🎉 3 gentle starts in a row!":""};drawHist();
 $("#ow").onclick=()=>{wi=(wi+1)%WORDS.length;$("#owd").textContent=WORDS[wi]};
 function draw(){x.clearRect(0,0,W,H);x.fillStyle="#9fc6ee";x.font="24px Inter,sans-serif";
  if(!last){x.textAlign="center";x.font="600 30px Inter,sans-serif";x.fillText(MIC?"Say the word…":"Tap “Start microphone” to begin",W/2,H/2);x.textAlign="left";return}
  const {env,t10,t90,cls,bdms}=last,n=env.length,mx=Math.max(...env),X=i=>40+i/(n-1)*(W-60),Y=v=>H-40-(v/mx)*(H-80);
  x.fillStyle=COL[cls]+"33";x.fillRect(X(t10),20,X(t90)-X(t10),H-54);x.fillStyle=COL[cls];x.font="700 26px Inter,sans-serif";x.fillText("rise: "+Math.round((t90-t10)*bdms)+" ms",X(t10)+6,46);
  x.strokeStyle=COL[cls];x.lineWidth=4;x.beginPath();env.forEach((v,i)=>{i?x.lineTo(X(i),Y(v)):x.moveTo(X(i),Y(v))});x.stroke();
  x.fillStyle="#9fc6ee";x.font="22px Inter,sans-serif";for(let ms=0;ms<=n*bdms;ms+=200){x.fillText(ms+" ms",X(ms/bdms)-20,H-6)}}
 function analyse(){const raw=pre.concat(cap),n=raw.length,K=4,env=raw.map((_,i)=>{let a=0,c=0;for(let k=Math.max(0,i-K+1);k<=i;k++){a+=raw[k]*raw[k];c++}return Math.sqrt(a/c)});
  const srt=env.slice(pre.length).sort((a,b)=>a-b),lvl=srt[Math.floor(srt.length*.9)],fl=noise;if(!(lvl>fl*3))return;
  const th10=fl+.1*(lvl-fl),th80=fl+.8*(lvl-fl);const t10=env.findIndex(v=>v>=th10);let t90=-1;for(let i=Math.max(0,t10);i<n;i++)if(env[i]>=th80){t90=i;break}if(t10<0||t90<0)return;
  const voicedMs=cap.filter(v=>v>fl*3).length*bd;if(voicedMs<150){$("#ot").textContent="Too short. Hold the word a little longer.";return}
  const rise=(t90-t10)*bd,cls=rise<35?"hard":rise<80?"med":"gentle";last={env,t10,t90,cls,bdms:bd};hist.push(cls);hist=hist.slice(-8);lsSet("vz_onset",hist);
  $("#ob").textContent=LAB[cls];$("#ob").style.background=COL[cls];$("#ot").textContent=TIP[cls];drawHist();draw();window.__onset={rise,cls}}
 $("#om").onclick=async function(){try{await mic()}catch(e){$("#ot").textContent=micMsg(e);return}this.textContent="● Listening";this.disabled=true;
  micTap((b,sr)=>{bd=b.length/sr*1000;const r=blockRms(b);
   if(noise===null){cal.push(r);if(cal.length*bd>1000){const s=cal.slice().sort((a,b)=>a-b);noise=Math.max(1e-4,s[s.length>>1]);state="idle";$("#ot").textContent="Ready. Say: "+WORDS[wi]}return}
   if(state==="idle"){if(r>Math.max(noise*4,.004)){state="cap";cap=[r]}else{pre.push(r);if(pre.length>Math.round(60/bd))pre.shift()}}
   else if(state==="cap"){cap.push(r);if(cap.length*bd>=600){state="wait";quiet=0;analyse()}}
   else if(state==="wait"){if(r<noise*2.5)quiet+=bd;else quiet=0;if(quiet>300){state="idle";pre=[]}}},256);draw()};
 draw()};

/* ---------- 2. Today's practice: a 10-minute playlist for your week, with a streak ---------- */
D.today=el=>{const H=(c,t)=>"📖 Handbook "+c+": "+t;
 const PLAN={stam:{n:"Stammering",w:[
  ["Understanding your stammer",[[H("1A","notice 3 speaking moments today"),5],["See easy start vs block (Voice box explorer)",3,"vbox"],["Answer the 4 self-check questions",2,"check"]]],
  ["Smooth speech: the basics",[["Easy start guide: 5 words",3,"breath"],["Easy-start meter: 3 greens in a row",4,"onset"],[H("2A","smooth speech at practice speed"),3]]],
  ["Light touch: tongue and lips",[["Tongue explorer: light contact on T and D",3,"tongue"],[H("3A","light touch on T and D"),4],["Easy-start meter: 3 words",3,"onset"]]],
  ["Natural smooth speech and pauses",[["Pacing coach: all 3 lines at Slow",4,"pace"],["Pace meter: read one line in the green zone",3,"pacem"],[H("4B","pauses and phrasing"),3]]],
  ["Your feared sounds and words",[[H("5A","make your sound map"),4],["Easy-start meter: say “My name is…” 3 times",3,"onset"],["Easy start guide: 5 words",3,"breath"]]],
  ["Getting out of a block",[["Voice box explorer: watch the Block",2,"vbox"],[H("6A","ease out of a block"),4],["Echo mirror: read the passage once",4,"echo"]]],
  ["Facing the fear",[["Fear ladder: build or update yours",3,"ladder"],[H("7A","stammer on purpose, easy and calm"),3],["Phone-call practice: one full call",4,"phone"]]],
  ["Thoughts and feelings",[[H("8A","thought check"),4],[H("8B","body scan and calm-down"),3],["Easy start guide: 5 words",3,"breath"]]],
  ["Phone calls",[["Phone-call practice: one full call",5,"phone"],["Pace meter: say your phone opening line",2,"pacem"],[H("9A","make one real call"),3]]],
  ["Interviews",[["Interview test: 60 seconds",4,"warm"],["Pacing coach: the Interview line",3,"pace"],[H("10B","common questions"),3]]],
  ["Groups, meetings and talks",[["Pace meter: 1 minute about your day",3,"pacem"],["Interview test: 60 seconds",3,"warm"],[H("11B","a 1-minute talk"),4]]],
  ["Keeping your progress",[[H("12A","your 10-minute daily routine"),5],["Easy-start meter: 3 greens",2,"onset"],["Pacing coach: one line",3,"pace"]]]]},
 voice:{n:"Voice",w:[
  ["Understanding your voice",[[H("1A","be a voice detective"),4],["Voice meters: check your pitch",3,"meters"],["Aaa timer: 3 tries",3,"mpt"]]],
  ["Voice care: the basics",[[H("2A","water and steam"),3],[H("2B","voice-saving habits"),3],["Voice box explorer: easy vs hard start",2,"vbox"],["Daily voice routine: warm-up only",2,"vfe"]]],
  ["Relaxed body, calm breath",[[H("3A","relax neck, jaw and shoulders"),4],["Easy start guide: 5 words",3,"breath"],["Voice box explorer: breathing",3,"vbox"]]],
  ["Straw and humming",[["Daily voice routine: all 4 steps",6,"vfe"],[H("4A","straw phonation"),4]]],
  ["Find the forward buzz",[[H("5A","find your buzz"),4],["Voice meters: hum game, 5 seconds on target",3,"meters"],["Daily voice routine",3,"vfe"]]],
  ["Find your natural pitch",[["Voice meters: pitch",4,"meters"],[H("6A","find your natural pitch"),3],["Daily voice routine",3,"vfe"]]],
  ["Make the new pitch steady",[["Voice meters: hum game",4,"meters"],[H("7B","pitch target practice"),3],["Daily voice routine",3,"vfe"]]],
  ["Easy starts and a stronger voice",[["Easy-start meter: 3 greens",4,"onset"],["Voice meters: loudness",3,"meters"],[H("8B","louder without shouting"),3]]],
  ["Expression and presence",[["Pace meter: talk for 1 minute",3,"pacem"],["Pacing coach: one line",3,"pace"],[H("9A","melody: no more flat voice"),4]]],
  ["Phone and online calls",[["Phone-call practice",4,"phone"],["Voice meters: loudness",3,"meters"],[H("10A","your phone voice"),3]]],
  ["Interviews and long talks",[["Interview test",4,"warm"],["Aaa timer: 3 tries",2,"mpt"],[H("11B","long talks without tiring"),4]]],
  ["Keeping your voice healthy",[["Daily voice routine: all 4 steps",6,"vfe"],["Aaa timer + S/Z test",2,"mpt"],[H("12B","when your voice has a bad day"),2]]]]},
 clear:{n:"Clear Sounds",w:[
  ["Understanding your sounds",[[H("1A","be a sound detective"),4],["Listening game: 10 rounds",4,"listen"],["Answer the 4 self-check questions",2,"check"]]],
  ["Your mouth map",[["Tongue explorer: all sounds",4,"tongue"],[H("2A","find the places in your mouth"),3],["Lip mirror: try S, SH and F shapes",3,"lips"]]],
  ["The S sound",[["Sound X-ray: S, 5 times",4,"xray"],["Lip mirror: S (smile)",3,"lips"],[H("3A","a clear S"),3]]],
  ["Z and SH",[["Sound X-ray: Z and SH",4,"xray"],["Listening game: S vs SH",3,"listen"],["Lip mirror: SH (round lips)",3,"lips"]]],
  ["F, V and W",[["Lip mirror: F (teeth on lip)",4,"lips"],["Listening game: F/P and V/W",3,"listen"],["Sound X-ray: F",3,"xray"]]],
  ["TH sounds",[[H("6A","TH as in “think”"),4],["Listening game: TH vs T",3,"listen"],["Tongue explorer",3,"tongue"]]],
  ["The R sound",[["R-sound mirror: 5 good R's",5,"rmirror"],[H("7A","English R"),3],["Listening game: R vs L",2,"listen"]]],
  ["The L sound, and R vs L",[[H("8A","a clear L"),4],["R-sound mirror",3,"rmirror"],["Listening game: R vs L",3,"listen"]]],
  ["From words to sentences",[["Listening game: all sounds",3,"listen"],[H("9A","word pairs"),4],["Sound X-ray: your sound in words",3,"xray"]]],
  ["Into real conversation",[["Lip mirror: watch yourself say a sentence",3,"lips"],[H("10A","catch it and fix it"),4],["Sound X-ray",3,"xray"]]],
  ["Interviews and fast talk",[["Interview test",4,"warm"],["Pace meter: keep it clear at normal speed",3,"pacem"],[H("11B","clear on the phone"),3]]],
  ["Keeping your sounds clear",[[H("12A","your 10-minute routine"),5],["Sound X-ray",3,"xray"],["Listening game",2,"listen"]]]]}};
 let st=lsGet("vz_today",{topic:"stam",week:1,done:{},days:[]});if(window.PAGE&&window.PAGE.topic)st.topic=window.PAGE.topic;
 el.innerHTML=`${guide(["Pick your programme and the week you are in.","Do the items in order. Tap <b>Open →</b> to jump to that tool, then come back and tick it.","Tick all items to keep your streak going. About 10 minutes a day."],"A few minutes every day helps more than one long session a week.")}
 <div class="row" id="tp"></div><div class="tw" id="tw"></div>
 <div class="td-card"><div class="td-head"><div><small id="tsub"></small><h4 id="th"></h4></div><div class="td-ring" id="tr"></div></div><ul class="td-list" id="tl"></ul></div>
 <div class="td-streak"><b id="tsk"></b><span id="t7"></span></div>`;
 const $=s=>el.querySelector(s),save=()=>lsSet("vz_today",st);
 const key=i=>st.topic+"-"+st.week+"-"+i;
 function paint(){const P=PLAN[st.topic],wk=P.w[st.week-1],dn=st.done[today()]||{};
  $("#tp").innerHTML=Object.entries(PLAN).map(([k,v])=>`<button class="chip${k===st.topic?" on":""}" data-t="${k}">${v.n}</button>`).join("");
  $("#tw").innerHTML="<span>Week</span>"+P.w.map((w,i)=>`<button class="${i+1===st.week?"on":""}" data-w="${i+1}">${i+1}</button>`).join("");
  $("#tsub").textContent="Today's practice · "+P.n+" · Week "+st.week;$("#th").textContent=wk[0];
  const items=wk[1],tot=items.reduce((a,b)=>a+b[1],0),nd=items.filter((_,i)=>dn[key(i)]).length;
  $("#tr").innerHTML=`<svg width="64" height="64"><circle cx="32" cy="32" r="26" stroke="rgba(255,255,255,.12)" stroke-width="7" fill="none"/><circle cx="32" cy="32" r="26" stroke="#2fe39a" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="163" stroke-dashoffset="${163*(1-nd/items.length)}" transform="rotate(-90 32 32)"/></svg><span>${nd}/${items.length}</span>`;
  $("#tl").innerHTML=items.map((it,i)=>`<li class="${dn[key(i)]?"done":""}"><button class="td-tick" data-i="${i}" aria-label="Done">${dn[key(i)]?"✓":""}</button><span>${it[0]}<small>${it[1]} min</small></span>${it[2]?`<button class="chip" data-o="${it[2]}">Open →</button>`:""}</li>`).join("")+`<li class="td-tot">About ${tot} minutes${nd===items.length?" · <b style='color:#2fe39a'>🎉 Done for today!</b>":""}</li>`;
  const sk=dayStreak(st.days);$("#tsk").textContent=sk?"🔥 "+sk+"-day streak":"Start your streak today";
  const d=new Date();let dots="";for(let k=6;k>=0;k--){const q=new Date(d);q.setDate(d.getDate()-k);const s=q.getFullYear()+"-"+String(q.getMonth()+1).padStart(2,"0")+"-"+String(q.getDate()).padStart(2,"0");dots+=`<i class="${st.days.includes(s)?"on":""}" title="${s}">${"SMTWTFS"[q.getDay()]}</i>`}$("#t7").innerHTML=dots}
 stop.push(()=>{el.onclick=null});el.onclick=e=>{const b=e.target.closest("button");if(!b)return;
  if(b.dataset.t){st.topic=b.dataset.t;st.week=Math.min(st.week,12)}
  else if(b.dataset.w)st.week=+b.dataset.w;
  else if(b.dataset.o){openTool(b.dataset.o);return}
  else if(b.dataset.i!=null){const t=today();st.done[t]=st.done[t]||{};const k=key(b.dataset.i);st.done[t][k]=!st.done[t][k];
   const items=PLAN[st.topic].w[st.week-1][1];if(items.every((_,i)=>st.done[t][key(i)])&&!st.days.includes(t))st.days.push(t);
   Object.keys(st.done).forEach(d=>{if(d<t&&!st.days.includes(d))delete st.done[d]})}
  save();paint()};
 paint()};

/* ---------- 3. Daily voice routine: 4 gentle exercises, twice a day ---------- */
D.vfe=el=>{const VT={low:{n:"Lower voice",warm:174.6,holds:[130.8,164.8,196]},high:{n:"Higher voice",warm:349.2,holds:[261.6,329.6,392]}};
 const EX=[{k:"warm",t:"1. Warm-up hold",how:"Say a soft <b>“eee”</b> on the note you hear. Hold it as long as you comfortably can. Quiet is fine.",goal:"hold"},
  {k:"up",t:"2. Glide up",how:"On a soft <b>“ooo”</b>, slide slowly from your <b>lowest</b> note to your <b>highest</b>, like a siren going up. No strain at the top.",goal:"up"},
  {k:"down",t:"3. Glide down",how:"On <b>“ooo”</b>, slide slowly from your <b>highest</b> note down to your <b>lowest</b>.",goal:"down"},
  {k:"holds",t:"4. Note holds",how:"Hold <b>“ooo”</b> on each of the 3 notes, one at a time. Tap ▶ to hear each note first.",goal:"holds"}];
 let vt=lsGet("vz_vfe_vt","low"),ex=0,hi=0,res={},tr=[],tone=0,on=false,heldStart=0,lo=1e9,hiz=0,lastV=0;
 el.innerHTML=`${guide(["Choose your voice type and tap <b>Start microphone</b>.","Do the 4 exercises in order. Each one: tap ▶ to hear the note, then make the sound.","Do the whole routine <b>twice a day</b>, softly. It takes about 5 minutes."],"Your holds get longer and your glides get smoother over the weeks.")}
 <div class="row" id="vv">${Object.entries(VT).map(([k,v])=>`<button class="chip${k===vt?" on":""}" data-v="${k}">${v.n}</button>`).join("")}<button class="btn pri" id="vm">🎙 Start microphone</button></div>
 <div class="vf-steps" id="vs">${EX.map((e,i)=>`<button class="${i===0?"on":""}" data-e="${i}">${e.t}</button>`).join("")}</div>
 <div class="vf-card"><h4 id="vt"></h4><p id="vh"></p><div class="row"><button class="chip" id="vp">▶ Play note</button><span id="vn" class="vf-note"></span></div>
 <div class="vf-big"><span id="vb">–</span><small id="vx">Tap “Start microphone”</small></div><canvas id="vc" width="720" height="280" style="background:#061a33"></canvas>
 <div class="row" style="margin-top:8px"><button class="btn" id="vprev">← Back</button><button class="btn pri" id="vnext">Next exercise →</button></div></div>
 <div class="vf-sum" id="vsum"></div>
 <p class="vm-note">🛑 Stop if it hurts, feels scratchy or makes you hoarse. Hoarse for more than 4 weeks? See an ENT doctor first. These are standard voice exercises for practice, not a treatment plan; your therapist will adjust them for you.</p>`;
 const $=s=>el.querySelector(s),c=$("#vc"),x=c.getContext("2d"),W=720,H=280,y=hz=>H-20-(Math.log(Math.max(65,Math.min(520,hz)))-Math.log(65))/(Math.log(520)-Math.log(65))*(H-40);
 const target=()=>{const v=VT[vt],e=EX[ex];return e.k==="warm"?v.warm:e.k==="holds"?v.holds[hi]:0};
 const play=hz=>{if(!hz)return;const ac=MIC?MIC.ac:new (window.AudioContext||window.webkitAudioContext)();const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=hz;o.type="triangle";g.gain.setValueAtTime(0,ac.currentTime);g.gain.linearRampToValueAtTime(.18,ac.currentTime+.08);g.gain.setValueAtTime(.18,ac.currentTime+1.3);g.gain.linearRampToValueAtTime(0,ac.currentTime+1.6);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+1.65);tone=performance.now()+1900};
 const nm=hz=>{const n=Math.round(12*Math.log2(hz/440))+69;return ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"][n%12]+(Math.floor(n/12)-1)};
 function card(){const e=EX[ex];$("#vt").textContent=e.t;$("#vh").innerHTML=e.how;const t=target();$("#vp").style.display=t?"":"none";
  $("#vn").innerHTML=e.k==="holds"?VT[vt].holds.map((h,i)=>`<button class="chip${i===hi?" on":""}" data-h="${i}">Note ${i+1} (${nm(h)})</button>`).join(""):t?"Note: "+nm(t)+" · "+Math.round(t)+" Hz":"";
  el.querySelectorAll("#vs button").forEach((b,i)=>b.classList.toggle("on",i===ex));tr=[];heldStart=0;lo=1e9;hiz=0;$("#vb").textContent="–";$("#vprev").style.visibility=ex?"visible":"hidden";$("#vnext").textContent=ex<3?"Next exercise →":"✓ Finish routine";sum()}
 function sum(){const r=Object.entries(res);$("#vsum").innerHTML=r.length?"<b>Today:</b> "+r.map(([k,v])=>`<span>${k}: ${v}</span>`).join(""):""}
 stop.push(()=>{el.onclick=null});el.onclick=e=>{const b=e.target.closest("button");if(!b)return;
  if(b.dataset.v){vt=b.dataset.v;lsSet("vz_vfe_vt",vt);el.querySelectorAll("#vv [data-v]").forEach(q=>q.classList.toggle("on",q===b));card()}
  else if(b.dataset.e){ex=+b.dataset.e;hi=0;card()}else if(b.dataset.h){hi=+b.dataset.h;card();play(target())}
  else if(b.id==="vp")play(target());else if(b.id==="vprev"&&ex){ex--;hi=0;card()}
  else if(b.id==="vnext"){if(ex<3){ex++;hi=0;card()}else{const d=lsGet("vz_vfe_days",[]);if(!d.includes(today()))d.push(today());lsSet("vz_vfe_days",d.slice(-60));$("#vsum").innerHTML+=`<p class="tg-ok">✅ Routine done for today (${d.filter(q=>q===today()).length?"saved":""}). Do it once more later today.</p>`}}};
 $("#vm").onclick=async function(e){e.stopPropagation();try{await mic()}catch(er){$("#vx").textContent=micMsg(er);return}this.textContent="● Listening";this.disabled=true};
 loop(now=>{x.clearRect(0,0,W,H);const e=EX[ex],t=target();
  [100,150,200,300,400].forEach(h=>{x.strokeStyle="rgba(127,211,255,.1)";x.beginPath();x.moveTo(56,y(h));x.lineTo(W,y(h));x.stroke();x.fillStyle="#9fc6ee";x.font="22px Inter,sans-serif";x.fillText(h,4,y(h)+8)});
  if(t){x.fillStyle="rgba(47,227,154,.15)";x.fillRect(56,y(t*1.06),W-56,y(t*.94)-y(t*1.06));x.fillStyle="#2fe39a";x.font="700 24px Inter,sans-serif";x.fillText("target note",W-150,y(t*1.06)-6)}
  if(!MIC){x.fillStyle="#9fc6ee";x.font="600 30px Inter,sans-serif";x.textAlign="center";x.fillText("Tap “Start microphone”",W/2,H/2);x.textAlign="left";return}
  let hz=now<tone?0:pitch();if(hz&&rms()<.01)hz=0;if(hz&&lastV)hz=lastV+(hz-lastV)*.4;lastV=hz;
  tr.push(hz);if(tr.length>360)tr.shift();const dx=(W-56)/360;x.lineWidth=4;x.strokeStyle="#7fd3ff";x.beginPath();let pen=false;tr.forEach((v,i)=>{if(!v){pen=false;return}const X=56+i*dx;pen?x.lineTo(X,y(v)):x.moveTo(X,y(v));pen=true});x.stroke();
  if(now<tone){$("#vx").textContent="🔊 Listen to the note…";return}
  if(e.goal==="hold"||e.goal==="holds"){const ok=hz&&Math.abs(Math.log(hz/t))<.12;if(hz){if(!heldStart)heldStart=now;const s=(now-heldStart)/1000;$("#vb").textContent=s.toFixed(1)+" s";$("#vx").textContent=ok?"✓ On the note. Keep it soft and steady.":hz>t?"A little lower":"A little higher";
    const k=e.k==="warm"?"Warm-up hold":"Note "+(hi+1);if(s>1){const prev=parseFloat(res[k])||0;if(s>prev)res[k]=s.toFixed(1)+" s"}}else{if(heldStart){heldStart=0;sum()}$("#vx").textContent="Make the sound and hold it…"}}
  else{if(hz){lo=Math.min(lo,hz);hiz=Math.max(hiz,hz)}const sp=hiz&&lo<1e9?Math.round(12*Math.log2(hiz/lo)):0;$("#vb").textContent=sp?sp+" notes":"–";
   $("#vx").textContent=hz?(e.goal==="up"?"Keep sliding up, gently…":"Keep sliding down, gently…"):sp?"Range covered: "+Math.round(lo)+"–"+Math.round(hiz)+" Hz":"Start the glide…";if(sp>2)res[e.goal==="up"?"Glide up":"Glide down"]=sp+" notes"}});
 card()};

/* ---------- 4. Aaa timer + S/Z test ---------- */
D.mpt=el=>{const STEPS={aaa:{t:"Aaa timer",how:"Take a normal breath and say <b>“aaa”</b> in your normal voice for <b>as long as you comfortably can</b>. 3 tries.",tries:3},s:{t:"S/Z test · part 1",how:"Hold a steady <b>“sssss”</b> for as long as you comfortably can. 2 tries.",tries:2},z:{t:"S/Z test · part 2",how:"Now hold a steady <b>“zzzzz”</b> (S with your voice on) for as long as you can. 2 tries.",tries:2}};
 let step="aaa",R={aaa:[],s:[],z:[]},noise=null,cal=[],on=false,t0=0,quiet=0,vc=0,tc=0,cur0=0;
 el.innerHTML=`${guide(["Sit up, tap <b>Start microphone</b> and stay quiet for 1 second.","Follow the step on screen. The timer starts and stops by itself.","Don't push. Stop when it gets uncomfortable, not when you run out completely."],"Your best time is saved. Try again in a few weeks to compare.")}
 <div class="row" id="mt"><button class="chip on" data-s="aaa">⏱ Aaa timer</button><button class="chip" data-s="s">S/Z test</button><button class="btn pri" id="mm">🎙 Start microphone</button></div>
 <div class="mp-card"><h4 id="mh"></h4><p id="mw"></p><div class="mp-big" id="mb">0.0<small>s</small></div><div class="mp-st" id="ms">Tap “Start microphone”</div><div class="mp-tries" id="mr"></div></div>
 <div class="mp-res" id="mx"></div>
 <p class="vm-note">For practice only, not a test or a diagnosis. Phone mics and room noise affect the timing. Hoarse for more than 4 weeks? See an ENT doctor first.</p>`;
 const $=s=>el.querySelector(s),best=a=>a.length?Math.max(...a):0;
 function paint(){const S=STEPS[step];$("#mh").textContent=S.t;$("#mw").innerHTML=S.how;$("#mr").innerHTML=R[step].map((v,i)=>`<span>Try ${i+1}: <b>${v.toFixed(1)} s</b></span>`).join("")||"<span>No tries yet</span>";
  el.querySelectorAll("#mt [data-s]").forEach(b=>b.classList.toggle("on",b.dataset.s===(step==="aaa"?"aaa":"s")));result()}
 function result(){let h="";const a=best(R.aaa);if(a)h+=`<div><b>Aaa: ${a.toFixed(1)} s</b><br><small>Typical adults: about 15–25 s (women) and 25–35 s (men). Under 10 s is worth mentioning at your consultation.</small></div>`;
  const s=best(R.s),z=best(R.z);if(s&&z){const q=s/z;h+=`<div><b>S/Z: ${q.toFixed(2)}</b> <small>(S ${s.toFixed(1)} s ÷ Z ${z.toFixed(1)} s)</small><br><small>${q<=1.4?"Close to 1, which is typical (about 1.0–1.4 in adults).":"Your S lasted much longer than your Z. This can happen when the voice leaks air while it works. Worth mentioning at your consultation. Not a diagnosis."}</small></div>`}
  $("#mx").innerHTML=h;window.__mpt={aaa:a,s,z}}
 $("#mt").onclick=e=>{const b=e.target.closest("[data-s]");if(!b)return;step=b.dataset.s==="aaa"?"aaa":(R.s.length>=2?"z":"s");paint()};
 const done=sec=>{const S=STEPS[step];if(sec<1){$("#ms").textContent="Too short. Try again and hold it longer.";return}
  if((step==="aaa"||step==="z")&&tc&&vc/tc<.5){$("#ms").textContent="That sounded like air only. Say it with your voice on.";return}
  R[step].push(sec);$("#ms").textContent="Saved: "+sec.toFixed(1)+" s. Rest, then go again.";
  if(R[step].length>=S.tries){if(step==="s"){step="z";$("#ms").textContent="Great. Now the Z part.";}else $("#ms").textContent="✓ Done. See your result below."}paint()};
 $("#mm").onclick=async function(){try{await mic()}catch(e){$("#ms").textContent=micMsg(e);return}this.textContent="● Listening";this.disabled=true;$("#ms").textContent="Stay quiet for 1 second…";
  micTap((b,sr)=>{const bd=b.length/sr*1000,r=blockRms(b);
   if(noise===null){cal.push(r);if(cal.length*bd>1000){const q=cal.slice().sort((a,b)=>a-b);noise=Math.max(5e-4,q[q.length>>1]);$("#ms").textContent="Ready. Start when you like."}return}
   const loud=r>Math.max(.004,noise*3.2),tnow=performance.now();
   if(!on&&loud){on=true;t0=tnow;quiet=0;vc=0;tc=0}else if(on){if(loud)quiet=0;else quiet+=bd;if(quiet>400){on=false;done((tnow-t0-quiet)/1000)}}},512);
  loop(()=>{if(on){const s=(performance.now()-t0)/1000;$("#mb").innerHTML=s.toFixed(1)+"<small>s</small>";$("#ms").textContent="⏱ Keep going, steady…";tc++;if(pitch()>0)vc++}})};
 paint()};

/* ---------- 5. R-sound mirror: the 3rd resonance (F3) drops for a good English R ---------- */
D.rmirror=el=>{let ref=lsGet("vz_r_ref",0),calib=null,hist=[],fsm=[0,0,0],good=0,goodRun=0;
 el.innerHTML=`${guide(["Tap <b>Start microphone</b>. First tap <b>Set my “aaa”</b> and hold “aaa” for 2 seconds.","Then say a long English <b>“rrr”</b> as in “her”, “red”, “car”. Hold it.","Watch the pink dot (<b>F3</b>). For a good R it drops <b>down into the green zone</b>, close to the blue dot."],"The pink dot stays in the green zone while you hold the R.")}
 <div class="row"><button class="btn pri" id="rm">🎙 Start microphone</button><button class="chip" id="rc">🎯 Set my “aaa”</button><span class="vf-note" id="rr"></span></div>
 <div class="r-now"><span class="on-badge" id="rb">–</span><span id="rt">For the English R (as in “red”). The Hindi र is a quick tap and is not shown well here.</span></div>
 <canvas id="rv" width="720" height="300" style="background:#061a33;margin-top:8px"></canvas>
 <p class="vm-note">How it works: your mouth shape makes 3 main “resonances” (F1, F2, F3). A good English R pulls F3 down close to F2. This method is used in speech research with special apps; on a phone mic it is rough, so treat it as a practice guide.</p>`;
 const $=s=>el.querySelector(s),c=$("#rv"),x=c.getContext("2d"),W=720,H=300;
 const showRef=()=>{$("#rr").textContent=ref?"Your “aaa” F3: "+Math.round(ref)+" Hz":"Not set yet (using a typical value)"};showRef();
 function lpc(b,sr){const D=Math.max(1,Math.round(sr/11025)),fs=sr/D,N=Math.floor(b.length/D),s=new Float64Array(N);
  for(let i=0;i<N;i++){let a=0;for(let k=0;k<D;k++)a+=b[i*D+k];s[i]=a/D}
  for(let i=N-1;i>0;i--)s[i]-=.97*s[i-1];for(let i=0;i<N;i++)s[i]*=.54-.46*Math.cos(2*Math.PI*i/(N-1));
  const p=14,r=new Float64Array(p+1);for(let k=0;k<=p;k++){let a=0;for(let i=k;i<N;i++)a+=s[i]*s[i-k];r[k]=a}if(r[0]<=0)return null;r[0]*=1.0001;
  const a=new Float64Array(p+1);a[0]=1;let e=r[0];for(let i=1;i<=p;i++){let acc=r[i];for(let j=1;j<i;j++)acc+=a[j]*r[i-j];const k=-acc/e;const t=a.slice();for(let j=1;j<i;j++)a[j]=t[j]+k*t[i-j];a[i]=k;e*=1-k*k;if(e<=0)return null}
  const F=[],M=200;for(let q=0;q<M;q++){const f=q/(M-1)*5000,w=2*Math.PI*f/fs;let re=0,im=0;for(let j=0;j<=p;j++){re+=a[j]*Math.cos(w*j);im-=a[j]*Math.sin(w*j)}F.push(-10*Math.log10(re*re+im*im+1e-12))}
  const pk=[];for(let q=2;q<M-1;q++){const f=q/(M-1)*5000;if(f<200)continue;if(F[q]>F[q-1]&&F[q]>=F[q+1]){if(pk.length&&f-pk[pk.length-1]<300)continue;pk.push(f)}}return {F,pk}}
 $("#rm").onclick=async function(){try{await mic()}catch(e){$("#rt").textContent=micMsg(e);return}this.textContent="● Listening";this.disabled=true};
 $("#rc").onclick=async()=>{try{await mic()}catch(e){$("#rt").textContent=micMsg(e);return}$("#rm").textContent="● Listening";$("#rm").disabled=true;calib={until:performance.now()+2600,v:[]};$("#rt").textContent="Say a long “aaa” now…"};
 loop(now=>{x.clearRect(0,0,W,H);const X=f=>50+f/5000*(W-70);
  x.fillStyle="#9fc6ee";x.font="24px Inter,sans-serif";[0,1000,2000,3000,4000,5000].forEach(f=>{x.fillText(f/1000+"k",X(f)-12,H-4);x.strokeStyle="rgba(127,211,255,.08)";x.beginPath();x.moveTo(X(f),20);x.lineTo(X(f),H-24);x.stroke()});
  const R0=ref||2700,gz=R0*.8;x.fillStyle="rgba(47,227,154,.12)";x.fillRect(X(1200),20,X(gz)-X(1200),H-44);x.fillStyle="#2fe39a";x.font="700 24px Inter,sans-serif";x.fillText("R zone",X(1200)+8,48);
  if(!MIC){x.fillStyle="#9fc6ee";x.font="600 30px Inter,sans-serif";x.textAlign="center";x.fillText("Tap “Start microphone”",W/2,H/2);x.textAlign="left";return}
  const m=MIC;m.an.getFloatTimeDomainData(m.buf);const voiced=pitch()>0&&rms()>.008;let L=null;if(voiced)L=lpc(m.buf,m.ac.sampleRate);
  if(L&&L.pk.length>=3){const f=L.pk.slice(0,3);fsm=fsm.map((v,i)=>v?v+(f[i]-v)*.35:f[i]);
   const mx=Math.max(...L.F),mn=mx-45;x.strokeStyle="#7fd3ff";x.lineWidth=3;x.beginPath();L.F.forEach((v,q)=>{const xx=X(q/199*5000),yy=24+(1-Math.max(0,(v-mn)/45))*(H-110);q?x.lineTo(xx,yy):x.moveTo(xx,yy)});x.stroke();
   [["F1","#9fc6ee"],["F2","#5cc8ff"],["F3","#ff7ab6"]].forEach(([n,col],i)=>{x.fillStyle=col;x.beginPath();x.arc(X(fsm[i]),H-50,i===2?16:12,0,7);x.fill();x.font="800 26px Inter,sans-serif";x.fillText(n,X(fsm[i])-16,H-74)});
   if(calib&&now<calib.until){if(now>calib.until-2000)calib.v.push(fsm[2])}
   const f3=fsm[2],gap=fsm[2]-fsm[1],cls=f3<gz&&gap<900?"good":f3<R0*.9?"near":"no";if(cls==="good"){goodRun++;if(goodRun===20)good++}else goodRun=0;
   $("#rb").textContent=cls==="good"?"R-like ✓":cls==="near"?"Almost":"Not an R yet";$("#rb").style.background=cls==="good"?"#2fe39a":cls==="near"?"#ffb547":"#64748b";
   $("#rt").textContent=cls==="good"?"Good R! Hold it steady. Good R's so far: "+good:cls==="near"?"F3 is dropping. Pull the tongue back a little and round the lips slightly.":"Say a long “rrr” as in “her”. Tongue tip up and back, not touching the roof.";
   window.__r={f:fsm.map(Math.round),cls}}
  else{x.fillStyle="#9fc6ee";x.font="600 28px Inter,sans-serif";x.textAlign="center";x.fillText(calib&&now<calib.until?"Say “aaa”…":"Hold a sound: “aaa”, then “rrr”",W/2,H/2);x.textAlign="left"}
  if(calib&&now>=calib.until){const v=calib.v.sort((a,b)=>a-b);calib=null;if(v.length>8){ref=v[v.length>>1];lsSet("vz_r_ref",ref);showRef();$("#rt").textContent="✓ Saved. Now say a long “rrr”."}else $("#rt").textContent="I couldn't hear a steady “aaa”. Tap Set my “aaa” and try again, closer to the phone."}})};

/* ---------- 6. Echo mirror: hear your own voice a fraction of a second late (earphones only) ---------- */
D.echo=el=>{let nodes=null;
 el.innerHTML=`${guide(["Put on <b>wired earphones</b>. Bluetooth earphones add their own delay.","Tick the box, tap <b>Start echo</b> and read the passage out loud.","Try a few delays. Many people slow down and speak more smoothly with the echo."],"Your speech flows more smoothly while the echo is on. Then try the same passage with the echo off.")}
 <label class="ec-ok"><input type="checkbox" id="ek"> I am wearing earphones (without them, the phone will howl)</label>
 <div class="row" style="margin-top:8px"><button class="btn pri" id="eg" disabled>▶ Start echo</button><label class="ec-sl">Delay <input type="range" id="ed" min="50" max="250" step="10" value="100"> <b id="edv">100 ms</b></label><label class="ec-sl">Volume <input type="range" id="ev" min="0" max="1.5" step=".05" value="1"></label></div>
 <div class="ec-lvl"><i id="el"></i></div>
 <div class="ec-text">Good evening. My name is Aman, and I live in Noida. I finished my degree last year, and since then I have worked in a small team. I enjoy solving problems, and I like learning new things every week. Thank you for this chance to talk to you today.</div>
 <p class="vm-note">This is a practice experience, not a treatment. Lab studies show delayed feedback can make speech smoother while it is on, but the effect usually fades without it. Nothing is recorded or sent.</p>`;
 const $=s=>el.querySelector(s);$("#ek").onchange=e=>{$("#eg").disabled=!e.target.checked};
 const set=()=>{$("#edv").textContent=$("#ed").value+" ms";if(nodes){nodes.d.delayTime.value=$("#ed").value/1000;nodes.g.gain.value=+$("#ev").value}};$("#ed").oninput=set;$("#ev").oninput=set;
 const off=()=>{if(nodes){try{nodes.src.disconnect();nodes.d.disconnect();nodes.g.disconnect()}catch(e){}nodes=null}};stop.push(off);
 $("#eg").onclick=async function(){if(nodes){off();this.textContent="▶ Start echo";return}try{await mic()}catch(e){$("#edv").textContent=micMsg(e);return}
  const ac=MIC.ac,src=ac.createMediaStreamSource(MIC.st),d=ac.createDelay(1),g=ac.createGain();src.connect(d);d.connect(g);g.connect(ac.destination);nodes={src,d,g};set();this.textContent="■ Stop echo";window.__echo=true};
 loop(()=>{const r=MIC?rms():0;$("#el").style.width=Math.min(100,r*600)+"%"})};

/* ---------- 7. AI lip mirror (camera, on-device face tracking) ---------- */
D.lips=el=>{const T={s:{n:"S",w:"sun",how:"Smile a little, teeth almost closed.",col:"#22d3ee"},sh:{n:"SH",w:"shop",how:"Round your lips and push them forward, like a kiss.",col:"#a78bfa"},f:{n:"F",w:"fan",how:"Rest your top teeth on your lower lip (lower lip tucks in).",col:"#f472b6"}};let tg="s",vid=null,fl=null,raf=0,showCam=false,lastT=-1,okRun=0;
 const OUT=[61,146,91,181,84,17,314,405,321,375,291,409,270,269,267,0,37,39,40,185],INN=[78,95,88,178,87,14,317,402,318,324,308,415,310,311,312,13,82,81,80,191];
 el.innerHTML=`${guide(["Tap <b>Start camera</b> and allow it. The first time it loads the face-tracking tool (about 18 MB).","Pick a sound and copy the lip shape. Hold it for 2 seconds.","Watch the bars: when the right one reaches the line, the lips turn green."],"The lips glow green and stay green while you hold the shape.")}
 <div class="lp-pick" id="lp">${Object.entries(T).map(([k,v])=>`<button class="xr-card${k===tg?" on":""}" data-k="${k}" style="--c:${v.col}"><b>${v.n}</b><small>${v.w}</small></button>`).join("")}</div>
 <p class="lp-how" id="lh"></p>
 <div class="row"><button class="btn pri" id="lc">📷 Start camera</button><label class="ec-sl"><input type="checkbox" id="lv"> Show my camera (off = lips only)</label></div>
 <div class="lp-wrap"><video id="lvid" playsinline muted></video><canvas id="lcv" width="640" height="420"></canvas></div>
 <div class="lp-bars" id="lb"></div><div class="lp-st" id="ls">Camera is off</div>
 <p class="vm-note">The camera picture stays on your phone. Nothing is recorded, saved or sent. Uses Google's free face-tracking tool (MediaPipe), running inside your browser. A practice guide: lighting and camera angle change the readings.</p>`;
 const $=s=>el.querySelector(s),cv=$("#lcv"),x=cv.getContext("2d");
 const how=()=>{const v=T[tg];$("#lh").innerHTML=`<b style="color:${v.col}">${v.n}</b> as in “${v.w}”: ${v.how}`;el.querySelectorAll("#lp .xr-card").forEach(b=>b.classList.toggle("on",b.dataset.k===tg))};how();
 $("#lp").onclick=e=>{const b=e.target.closest(".xr-card");if(b){tg=b.dataset.k;okRun=0;how()}};$("#lv").onchange=e=>{showCam=e.target.checked};
 const kill=()=>{cancelAnimationFrame(raf);if(vid&&vid.srcObject){vid.srcObject.getTracks().forEach(t=>t.stop());vid.srcObject=null}};stop.push(kill);
 const bar=(lab,v,th,on)=>`<div class="lp-bar${on?" on":""}"><span>${lab}</span><em><i style="width:${Math.min(100,v*100)}%"></i><b style="left:${th*100}%"></b></em></div>`;
 $("#lc").onclick=async function(){this.disabled=true;$("#ls").textContent="Loading face tracking…";
  try{const base=new URL("/vendor/mediapipe-1.5.0/",location.href).href,V=await import(base+"vision_bundle.mjs");const fs=await V.FilesetResolver.forVisionTasks(base+"wasm");
   const opt=d=>({baseOptions:{modelAssetPath:base+"face_landmarker.task",delegate:d},runningMode:"VIDEO",numFaces:1,outputFaceBlendshapes:true});
   try{fl=await V.FaceLandmarker.createFromOptions(fs,opt("GPU"))}catch(e){fl=await V.FaceLandmarker.createFromOptions(fs,opt("CPU"))}
  }catch(e){$("#ls").textContent="Face tracking could not load here. Open this page on vocalzz.com in Chrome or Safari.";this.disabled=false;window.__lips="noload";return}
  try{vid=$("#lvid");vid.srcObject=await navigator.mediaDevices.getUserMedia({video:{facingMode:"user",width:640,height:480},audio:false});await vid.play();cv.width=vid.videoWidth||640;cv.height=vid.videoHeight||480}
  catch(e){$("#ls").textContent=e&&e.name==="NotAllowedError"?"Camera permission was blocked. Allow it in the browser's site settings and tap again.":"Camera isn't available here.";this.disabled=false;window.__lips="nocam";return}
  this.textContent="● Camera on";window.__lips="running";frame()};
 function frame(){if(!cv.isConnected){kill();return}raf=requestAnimationFrame(frame);if(!vid||vid.readyState<2)return;const t=performance.now();if(t-lastT<45)return;lastT=t;
  const r=fl.detectForVideo(vid,t),W=cv.width,H=cv.height;x.clearRect(0,0,W,H);
  if(showCam){x.save();x.translate(W,0);x.scale(-1,1);x.globalAlpha=.85;x.drawImage(vid,0,0,W,H);x.restore();x.globalAlpha=1}else{x.fillStyle="#061a33";x.fillRect(0,0,W,H)}
  if(!r.faceLandmarks||!r.faceLandmarks.length){$("#ls").textContent="Show your face to the camera, in good light.";$("#lb").innerHTML="";window.__lips="noface";return}
  const L=r.faceLandmarks[0],bs={};(r.faceBlendshapes&&r.faceBlendshapes[0]?r.faceBlendshapes[0].categories:[]).forEach(c=>bs[c.categoryName]=c.score);
  const smile=((bs.mouthSmileLeft||0)+(bs.mouthSmileRight||0)+(bs.mouthStretchLeft||0)+(bs.mouthStretchRight||0))/2,round=Math.max(bs.mouthPucker||0,bs.mouthFunnel||0),tuck=bs.mouthRollLower||0,jaw=bs.jawOpen||0;
  const M={s:smile>.3&&jaw<.25,sh:round>.4,f:tuck>.3&&jaw<.3}[tg];okRun=M?okRun+1:0;const col=okRun>8?"#2fe39a":T[tg].col;
  // draw lips: big, centred (mirror image)
  const P=i=>L[i];let cx=0,cy=0;OUT.forEach(i=>{cx+=P(i).x;cy+=P(i).y});cx/=OUT.length;cy/=OUT.length;
  const mw=Math.max(4,Math.abs(P(291).x-P(61).x)*W),sc=.6*W/mw;const map=i=>showCam?[W-P(i).x*W,P(i).y*H]:[W/2-(P(i).x-cx)*W*sc,H/2+(P(i).y-cy)*H*sc];
  const poly=(ids,fill)=>{x.beginPath();ids.forEach((i,k)=>{const [a,b]=map(i);k?x.lineTo(a,b):x.moveTo(a,b)});x.closePath();if(fill){x.fillStyle=fill;x.fill()}x.stroke()};
  x.lineWidth=showCam?3:6;x.strokeStyle=col;x.shadowColor=col;x.shadowBlur=18;poly(OUT,showCam?null:col+"55");x.shadowBlur=0;x.lineWidth=showCam?2:4;x.strokeStyle="#ffffff";poly(INN,showCam?null:"#05121f");
  $("#lb").innerHTML=bar("Smile / spread (S)",smile,.3,tg==="s")+bar("Round / push forward (SH)",round,.4,tg==="sh")+bar("Lower lip tucked (F)",tuck,.3,tg==="f")+bar("Mouth open",jaw,.25,false);
  $("#ls").innerHTML=okRun>8?`✓ Good ${T[tg].n} shape! Now say “${T[tg].w}”.`:T[tg].how;window.__lips="face"}};

/* ---------- 8. Listening game: hear one word, tap which one ---------- */
D.listen=el=>{const G={ssh:{n:"S / SH",p:[["sip","ship"],["see","she"],["sell","shell"],["sue","shoe"],["save","shave"],["sort","short"]],tip:{a:"S: a thin, sharp hiss, lips smiling",b:"SH: a softer, wider hiss, lips rounded"}},
  fp:{n:"F / Ph",p:[["fan","pan"],["fine","pine"],["fair","pair"],["fool","pool"]],tip:{a:"F: soft air, top teeth on lower lip",b:"P: lips close, then a pop"}},
  vw:{n:"V / W",p:[["vet","wet"],["vest","west"],["vine","wine"],["veil","whale"]],tip:{a:"V: teeth on lip, with a buzz",b:"W: round lips, no teeth"}},
  rl:{n:"R / L",p:[["rock","lock"],["right","light"],["row","low"],["rake","lake"]],tip:{a:"R: tongue tip does not touch",b:"L: tongue tip touches behind the top teeth"}},
  tht:{n:"TH / T",p:[["thin","tin"],["three","tree"],["thank","tank"],["thought","taught"]],tip:{a:"TH: tongue lightly between the teeth, air flows",b:"T: tongue taps behind the teeth"}},
  hi:{n:"हिंदी स / श",lang:"hi",p:[["सादी","शादी"],["सेर","शेर"],["साम","शाम"],["सब","शब"]],tip:{a:"स: पतली, तेज़ हवा, होंठ हल्की मुस्कान में",b:"श: चौड़ी, नरम हवा, होंठ गोल"}}};
 let g="ssh",cur2=null,score=0,round=0,voices=[];const N=10;
 el.innerHTML=`${guide(["Pick a sound pair and tap <b>▶ Play</b>.","Listen to the word, then tap the word you heard.","Do 10 rounds. Tap <b>🔊 Again</b> as often as you like."],"You get 8 or more out of 10. Hearing the difference makes it easier to say.")}
 <div class="row" id="lg">${Object.entries(G).map(([k,v])=>`<button class="chip${k===g?" on":""}" data-g="${k}">${v.n}</button>`).join("")}</div>
 <div class="ls-card"><div class="ls-top"><span id="lr">Round 0 of ${N}</span><span id="lsc">Score 0</span></div>
 <div class="row" style="justify-content:center"><button class="btn pri" id="lpl">▶ Play</button><button class="chip" id="lag" disabled>🔊 Again</button></div>
 <div class="ls-opts" id="lo"></div><p class="ls-fb" id="lf">Tap ▶ Play to hear the first word.</p></div>
 <p class="vm-note">Uses your phone's built-in computer voice. A real voice is better, and your therapist will use one; this is quick ear training.</p>`;
 const $=s=>el.querySelector(s),ss=window.speechSynthesis;
 const pickVoice=lang=>{voices=ss?ss.getVoices():[];const want=lang==="hi"?["hi-IN","hi"]:["en-IN","en-GB","en-US","en"];for(const w of want){const v=voices.find(v=>v.lang&&v.lang.replace("_","-").toLowerCase().startsWith(w.toLowerCase()));if(v)return v}return null};
 if(ss)ss.onvoiceschanged=()=>{voices=ss.getVoices()};
 const say=w=>{if(!ss){$("#lf").textContent="This browser has no speech voice. Try Chrome on your phone.";return false}ss.cancel();const u=new SpeechSynthesisUtterance(w),v=pickVoice(G[g].lang);if(v){u.voice=v;u.lang=v.lang}else u.lang=G[g].lang==="hi"?"hi-IN":"en-IN";u.rate=.8;ss.speak(u);window.__said=w;return true};
 function next(){if(round>=N){$("#lf").innerHTML=`<b>${score>=8?"🎉":"👍"} You got ${score} out of ${N}.</b> ${score>=8?"Great ears!":"Practise this pair a few more times."}`;$("#lo").innerHTML="";$("#lpl").textContent="↺ Play again";round=0;score=0;cur2=null;$("#lag").disabled=true;return}
  const P=G[g].p[Math.floor(Math.random()*G[g].p.length)],ans=Math.random()<.5?0:1;cur2={P,ans};round++;$("#lr").textContent="Round "+round+" of "+N;
  $("#lo").innerHTML=P.map((w,i)=>`<button data-i="${i}">${w}</button>`).join("");$("#lf").textContent="Which word did you hear?";$("#lag").disabled=false;$("#lpl").textContent="▶ Next word";say(P[ans])}
 $("#lg").onclick=e=>{const b=e.target.closest("[data-g]");if(!b)return;g=b.dataset.g;el.querySelectorAll("#lg .chip").forEach(c=>c.classList.toggle("on",c===b));round=0;score=0;cur2=null;$("#lo").innerHTML="";$("#lsc").textContent="Score 0";$("#lr").textContent="Round 0 of "+N;$("#lpl").textContent="▶ Play";$("#lf").textContent="Tap ▶ Play to hear the first word."};
 $("#lpl").onclick=()=>next();$("#lag").onclick=()=>{if(cur2)say(cur2.P[cur2.ans])};
 $("#lo").onclick=e=>{const b=e.target.closest("button");if(!b||!cur2||cur2.done)return;cur2.done=1;const i=+b.dataset.i,ok=i===cur2.ans,w=cur2.P[cur2.ans];if(ok)score++;$("#lsc").textContent="Score "+score;
  b.classList.add(ok?"ok":"bad");if(!ok)el.querySelector(`#lo [data-i="${cur2.ans}"]`).classList.add("ok");
  $("#lf").innerHTML=(ok?"✓ Yes, it was <b>"+w+"</b>. ":"✗ It was <b>"+w+"</b>. ")+"<small>"+G[g].tip[cur2.ans?"b":"a"]+"</small>"}};

/* ---------- 9. Live pace meter: syllables per second, from loudness peaks ---------- */
D.pacem=el=>{let noise=null,cal=[],env=[],L=[],peaks=[],sil=0,pauses=[],tms=0,lastPk=-1e9,minSince=1e9,rate=0,rs=0;
 el.innerHTML=`${guide(["Tap <b>Start microphone</b> and stay quiet for 1 second.","Read a line or talk about your day for 30 seconds.","Keep the needle in the <b style='color:#2fe39a'>green</b>. For practice, the slow side of green is best."],"The needle stays in the green and you pause between sentences.")}
 <div class="row"><button class="btn pri" id="pm">🎙 Start microphone</button></div>
 <canvas id="pg" width="720" height="310" style="background:none;margin-top:6px"></canvas>
 <div class="pm-say" id="ps">Tap “Start microphone”</div>
 <div class="ec-text">Try: “Good morning. My name is Aman. I am calling about the job I applied for last week.”</div>
 <p class="vm-note">How it works: it counts the beats (syllables) in your voice and divides by your speaking time, leaving out pauses. A rough guide: everyday talk is often about 4–5 syllables a second. Not a test.</p>`;
 const $=s=>el.querySelector(s),c=$("#pg"),x=c.getContext("2d"),W=720,H=310,MAX=8;
 const zones=[[0,3,"#5cc8ff","Slow"],[3,5,"#2fe39a","Comfortable"],[5,MAX,"#ffb547","Fast"]];
 function gauge(){x.clearRect(0,0,W,H);const cx=W/2,cy=H-20,R=240,ang=v=>Math.PI+Math.min(1,v/MAX)*Math.PI;
  zones.forEach(([a,b,col,l])=>{x.strokeStyle=col;x.globalAlpha=.85;x.lineWidth=34;x.beginPath();x.arc(cx,cy,R,ang(a)+.01,ang(b)-.01);x.stroke();x.globalAlpha=1;const m=ang((a+b)/2);x.fillStyle="#e8f3ff";x.font="800 28px Inter,sans-serif";x.textAlign="center";x.fillText(l,cx+Math.cos(m)*(R-64),cy+Math.sin(m)*(R-64)+10)});
  for(let v=0;v<=MAX;v++){const a=ang(v);x.fillStyle="#9fc6ee";x.font="24px Inter,sans-serif";x.fillText(v,cx+Math.cos(a)*(R+34),cy+Math.sin(a)*(R+34)+8)}
  const a=ang(rs);x.strokeStyle="#fff";x.lineWidth=6;x.lineCap="round";x.shadowColor="#7fd3ff";x.shadowBlur=14;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a)*(R-30),cy+Math.sin(a)*(R-30));x.stroke();x.shadowBlur=0;
  x.fillStyle="#fff";x.beginPath();x.arc(cx,cy,14,0,7);x.fill();x.textAlign="left"}
 $("#pm").onclick=async function(){try{await mic()}catch(e){$("#ps").textContent=micMsg(e);return}this.textContent="● Listening";this.disabled=true;$("#ps").textContent="Stay quiet for 1 second…";
  micTap((b,sr)=>{const bd=b.length/sr*1000,r=blockRms(b),db=20*Math.log10(r+1e-7);tms+=bd;
   if(noise===null){cal.push(db);if(cal.length*bd>1000){const q=cal.slice().sort((a,b)=>a-b);noise=q[q.length>>1];$("#ps").textContent="Ready. Start talking."}return}
   const sm=L.length?L[L.length-1]*.5+db*.5:db;L.push(sm);if(L.length>3)L.shift();
   const loud=sm>noise+9;if(!loud){sil+=bd}else{if(sil>=250)pauses.push([tms-sil,tms]);sil=0}
   minSince=Math.min(minSince,sm);
   if(L.length===3&&L[1]>L[0]&&L[1]>=L[2]&&L[1]>noise+12&&L[1]-minSince>=3&&tms-lastPk>=110){peaks.push(tms);lastPk=tms;minSince=1e9}
   const win=8000,t0=tms-win;peaks=peaks.filter(p=>p>t0);pauses=pauses.filter(p=>p[1]>t0);
   let pt=pauses.reduce((a,p)=>a+(p[1]-Math.max(p[0],t0)),0)+(sil>=250?Math.min(sil,win):0);const spk=Math.max(1,Math.min(win,tms)-pt)/1000;
   rate=peaks.length>=3&&spk>.8?peaks.length/spk:0;window.__pace={rate,peaks:peaks.length,spk}},512);
  loop(()=>{rs+=(rate-rs)*.08;gauge();$("#ps").innerHTML=!rate?"Talk for a few seconds…":`<span class="pm-num">${rs.toFixed(1)}</span> syllables a second<br>`+(rs<3?"Slow and steady. Good for practice.":rs<=5?"Comfortable pace ✓":"A bit fast. Slow down and add pauses.")})};
 gauge()};
