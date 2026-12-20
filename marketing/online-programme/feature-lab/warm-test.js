D.warm=el=>{const TOPIC=(window.PAGE&&window.PAGE.topic)||"stam",HAS=id=>window.PAGE?window.PAGE.tools.includes(id):!!D[id];
 const PARTS=[["0–15 s","Who you are now","“I'm Aman Verma. I live in Noida and I work as a junior accountant.”"],
  ["15–30 s","Your background","“I finished my B.Com from Delhi University in 2025, and I led our college finance club.”"],
  ["30–45 s","One strength, with a real example","“My strength is being organised. Last quarter I sorted 3 years of old invoices in two weeks.”"],
  ["45–60 s","Why this job","“I want to grow in a bigger team, and this role uses my accounts skills every day.”"]];
 const guideHtml=open=>`<details class="iv-guide"${open?" open":""}><summary>📘 How to answer “Tell me about yourself”</summary>
  <p>Use 4 short parts, about 15 seconds each. Write one line for each part before you start.</p>
  <ol class="iv-plan">${PARTS.map(([t,h,x])=>`<li><b>${h}</b> <small>${t}</small><span>${x}</span></li>`).join("")}</ol>
  <h5>How to say it</h5><ul><li>Take one calm breath before you start. Start your first word gently.</li><li>One idea per sentence. Pause for a breath at every full stop.</li><li>Slow and steady beats fast. Aim for a calm, even speed.</li><li>Let your voice go up and down. Stress the key words: your name, your strength, why this job.</li><li>Look at the camera (online) or the interviewer's eyes. Smile at the start and at the end.</li><li>If a word gets stuck: pause, let a little air out, and start it gently. Keep eye contact and carry on. A stammered word is fine.</li></ul>
  <h5>Avoid</h5><ul><li>Reading out your CV line by line.</li><li>Personal details that don't help (family, salary, religion).</li><li>“Umm” and “basically”. A silent pause sounds better.</li><li>Rushing the ending. Finish your last sentence, then smile.</li></ul></details>`;
 el.innerHTML=`${guide(["Read the guide below and think of one line for each of the 4 parts.","Tap <b>Start test</b>, stay quiet for 1 second, then answer out loud for up to 60 seconds.","Get your report: what went well, what to work on, and what to practise next."],"You talk for most of the minute, at a calm speed, with short pauses between ideas.")}
 ${guideHtml(true)}
 <div class="iv-run"><div class="row" style="gap:18px;align-items:center"><div class="ring"><svg width="170" height="170"><circle cx="85" cy="85" r="74" stroke="rgba(255,255,255,.1)" stroke-width="12" fill="none"/><circle id="arc" cx="85" cy="85" r="74" stroke="var(--acc2)" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="465" stroke-dashoffset="0"/></svg><div class="t" id="sec">60</div></div>
 <div style="flex:1;min-width:210px"><div class="iv-q">“Tell me about yourself.”</div><ul class="wparts" id="wp">${PARTS.map(([a,b])=>`<li><i>${a}</i>${b}</li>`).join("")}</ul>
 <div class="iv-live"><span id="ivs">Ready when you are.</span><div class="ec-lvl"><i id="ivl"></i></div></div>
 <div class="row"><button class="btn pri" id="go">▶ Start test</button><button class="btn" id="dn" hidden>■ I'm done</button></div></div></div></div>
 <div id="rep"></div>
 <p class="vm-note">Your voice is checked on your phone; nothing is sent. The recording stays on this page so you can listen back, and is deleted when you leave. This checks <b>how</b> you speak (length, speed, pauses, flow, voice), not <b>what</b> you say, and it is not a diagnosis.</p>`;
 const $=s=>el.querySelector(s);
 let phase="off",tapOn=false,noise=0,nDb=-60,cal=[],t=0,speechStart=-1,lastLoud=-1,silMs=0,pauses=[],longSil=[],peaks=0,Lq=[],minSince=1e9,lastPk=-1e9,pairBuf=null,noPk=0,stretchFlag=false,stretched=0,spDb=[],pitches=[],lvl=0,rec=null,chunks=[],url=null;
 const mark=k=>el.querySelectorAll("#wp li").forEach((li,j)=>{li.classList.toggle("on",j===k);li.classList.toggle("done",j<k)});
 const reset=()=>{noise=0;nDb=-60;cal=[];t=0;speechStart=-1;lastLoud=-1;silMs=0;pauses=[];longSil=[];peaks=0;Lq=[];minSince=1e9;lastPk=-1e9;pairBuf=null;noPk=0;stretchFlag=false;stretched=0;spDb=[];pitches=[]};
 const killRec=()=>{try{if(rec&&rec.state!=="inactive")rec.stop()}catch(e){}};
 stop.push(()=>{phase="off";killRec();if(url)URL.revokeObjectURL(url);el.onclick=null});
 function startRec(){chunks=[];rec=null;try{rec=new MediaRecorder(MIC.st);rec.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
  rec.onstop=()=>{if(!chunks.length)return;if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(new Blob(chunks,{type:rec.mimeType||"audio/webm"}));const a=$("#au");if(a)a.src=url;const p=$("#play");if(p)p.disabled=false};rec.start()}catch(e){rec=null}}
 function tap(){if(tapOn)return;tapOn=true;micTap((b,sr)=>{const bd=b.length/sr*1000,r=blockRms(b);lvl=r;
  if(phase==="cal"){cal.push(r);if(cal.length*bd>=1000){const q=cal.slice().sort((a,b)=>a-b);noise=Math.max(3e-4,q[q.length>>1]);nDb=20*Math.log10(noise);phase="run";t=0;startRec();$("#ivs").textContent="Go! Answer now.";$("#dn").hidden=false;mark(0)}return}
  if(phase!=="run")return;t+=bd;const db=20*Math.log10(r+1e-7),loud=db>nDb+9;
  if(loud){spDb.push(db);if(speechStart<0)speechStart=t;if(silMs>=250&&lastLoud>=0){pauses.push(silMs);if(silMs>=2000)longSil.push(Math.round((t-silMs)/1000))}silMs=0;lastLoud=t}else silMs+=bd;
  if(pairBuf===null){pairBuf=r*r;return}const pdb=20*Math.log10(Math.sqrt((pairBuf+r*r)/2)+1e-7);pairBuf=null;
  const sm=Lq.length?Lq[Lq.length-1]*.5+pdb*.5:pdb;Lq.push(sm);if(Lq.length>3)Lq.shift();minSince=Math.min(minSince,sm);
  if(Lq.length===3&&Lq[1]>Lq[0]&&Lq[1]>=Lq[2]&&Lq[1]>nDb+12&&Lq[1]-minSince>=3&&t-lastPk>=110){peaks++;lastPk=t;minSince=1e9;noPk=0;stretchFlag=false}
  else if(sm>nDb+9){noPk+=2*bd;if(noPk>1000&&!stretchFlag){stretched++;stretchFlag=true}}else{noPk=0;stretchFlag=false}},256)}
 loop(()=>{if(phase==="run"){const s=Math.max(0,60-t/1000);$("#sec").textContent=Math.ceil(s);$("#arc").style.strokeDashoffset=465*(1-s/60);if(t<60000)mark(Math.min(3,Math.floor(t/15000)));
   $("#ivs").textContent=speechStart<0?"Go! Answer now.":silMs<250?"🎙 Speaking…":silMs<2000?"⏸ Pause":"⏸ Long pause. Breathe, and carry on.";
   if(silMs<60&&lastLoud>=0){const hz=pitch();if(hz)pitches.push(hz)}if(t>=60000)finish()}
  if(phase==="run"||phase==="cal")$("#ivl").style.width=Math.min(100,lvl*600)+"%"});
 const med=a=>{const s=a.slice().sort((x,y)=>x-y);return s.length?s[s.length>>1]:0};
 function finish(){if(phase!=="run")return;phase="done";killRec();$("#dn").hidden=true;$("#go").textContent="↺ Try again";$("#go").disabled=false;mark(4);$("#ivl").style.width="0";
  if(speechStart<0||lastLoud-speechStart<5000||peaks<8){$("#ivs").textContent="I couldn't hear enough. Hold the phone closer and try again.";$("#rep").innerHTML="";return}
  $("#ivs").textContent="✓ Done. Your report is below.";report();setTimeout(()=>$("#rep").scrollIntoView({behavior:"smooth",block:"start"}),150)}
 function report(){const len=(lastLoud-speechStart)/1000,pz=pauses.reduce((a,b)=>a+b,0)/1000,talk=Math.max(.5,len-pz),rate=peaks/talk,shortP=pauses.filter(p=>p<2000).length,perMin=shortP/(Math.max(len,10)/60),flow=longSil.length+stretched,snr=med(spDb)-nDb;
  let sd=null;if(pitches.length>=40){const m=med(pitches),st=pitches.map(h=>12*Math.log2(h/m)).filter(v=>Math.abs(v)<12).sort((a,b)=>a-b),tr=st.slice(Math.floor(st.length*.05),Math.ceil(st.length*.95)),mu=tr.reduce((a,b)=>a+b,0)/tr.length;sd=Math.sqrt(tr.reduce((a,b)=>a+(b-mu)*(b-mu),0)/tr.length)}
  const R={};
  R.len={ic:"⏱",n:"Length",v:Math.round(len)+" s",s:len>=45?"g":len>=30?"a":"r",m:len>=45?"You used most of the minute.":"Aim for 45–60 seconds: one line for each of the 4 parts."};
  R.pace={ic:"🏃",n:"Speed",v:rate.toFixed(1)+" syllables/s",s:rate>=3&&rate<=5?"g":(rate>=2.5&&rate<3)||(rate>5&&rate<=5.8)?"a":"r",m:rate>5?"Faster than a calm interview pace (about 3.5–4.5).":rate<3?"Slower than usual. Fine for practice; keep words linked in the interview.":"A calm, comfortable speed."};
  R.pause={ic:"⏸",n:"Pauses",v:shortP+" short pauses",s:perMin>=8?"g":perMin>=4?"a":"r",m:perMin>=8?"You paused between ideas.":"Few pauses. Pause for a breath at every full stop."};
  R.flow={ic:"🌊",n:"Smooth flow",v:longSil.length+" long silence"+(longSil.length===1?"":"s")+" · "+stretched+" stretched sound"+(stretched===1?"":"s"),s:flow===0?"g":flow<=2?"a":"r",m:flow===0?"No long stops or stretched sounds.":"Silences over 2 s"+(longSil.length?" (at "+longSil.map(x=>x+" s").join(", ")+")":"")+" or sounds held over 1 s. These can be stuck moments, or thinking time."};
  R.mel={ic:"🎵",n:"Voice melody",v:sd===null?"not enough voice":sd.toFixed(1)+" semitones",s:sd===null?"n":sd>=2?"g":sd>=1.2?"a":"r",m:sd===null?"Speak a little louder so your pitch can be measured.":sd>=2?"Your voice rose and fell naturally.":"Quite flat. Let your voice go up and down on key words."};
  R.loud={ic:"🔊",n:"Loudness",v:Math.round(snr)+" dB above room noise",s:snr>=20?"g":snr>=12?"a":"r",m:snr>=20?"Clear and easy to hear.":"A bit soft for a call. Speak up, or hold the phone closer."+(nDb>-45?" The room was also noisy.":"")};
  const sc={g:100,a:65,r:30},keys=Object.keys(R).filter(k=>R[k].s!=="n"),score=Math.round(keys.reduce((a,k)=>a+sc[R[k].s],0)/keys.length);
  const label=score>=85?["Strong delivery","#2fe39a"]:score>=65?["Good, with a few things to polish","#ffb547"]:["Let's work on the basics","#ff6b6f"];
  const H=lsGet("vz_iv",[]),prev=H.length?H[H.length-1].s:null;H.push({d:today(),s:score});lsSet("vz_iv",H.slice(-10));
  const TN={pace:"Pacing coach",pacem:"Pace meter",breath:"Easy start guide",onset:"Easy-start meter",meters:"Voice meters",vfe:"Daily voice routine",phone:"Phone-call practice"};
  const btns=ids=>ids.filter(HAS).map(i=>`<button class="chip" data-open="${i}">${TN[i]} →</button>`).join("");
  const FIX={len:["Make it a full minute","Use the 4-part plan in the guide below. Write one line for each part, then say it out loud 3 times.",[]],
   pace:rate>5?["Slow down","Aim for about 3.5–4.5 syllables a second. Read your answer with the Pacing coach on Slow, then check yourself with the Pace meter.",["pace","pacem"]]:["Keep it moving","You were slow. In the interview, link the words in each sentence and pause only at full stops.",["pace"]],
   pause:["Add short pauses","Pause for one calm breath at every full stop. Pauses sound confident and give you time to plan the next line.",["pace","pacem"]],
   flow:["Ease through stuck moments","When a word feels stuck: stop, let a little air out (a soft “h”), then start the word gently. Don't push or swap the word. Practise easy starts every day.",["breath","onset"]],
   mel:["Use more voice melody","Stress the key words (your name, your strength, why this job) and let your voice rise and fall. Smiling at the start also lifts the voice.",TOPIC==="voice"?["meters","vfe"]:["pace"]],
   loud:["Speak up a little","Sit up, hold the phone about 30 cm away, and speak from the belly, not the throat, as if to the back of the room.",TOPIC==="voice"?["meters"]:[]]};
  const ORD={stam:["flow","pace","pause","len","loud","mel"],voice:["loud","mel","pace","pause","flow","len"],clear:["pace","pause","loud","len","mel","flow"]}[TOPIC]||["flow","pace","pause","len","loud","mel"];
  const bad=ORD.filter(k=>R[k].s==="r").concat(ORD.filter(k=>R[k].s==="a")).slice(0,3),good=ORD.filter(k=>R[k].s==="g");
  const GOOD={len:"You used the full minute.",pace:"Your speed was comfortable.",pause:"You paused between ideas.",flow:"Your speech flowed without long stops.",mel:"Your voice had natural rise and fall.",loud:"Your voice was clear and loud enough."};
  const tag=window.PAGE?window.PAGE.waTag:"Online programme",msg=`[${tag} · interview test] My score: ${score}/100. Length ${Math.round(len)} s, speed ${rate.toFixed(1)}/s, ${shortP} pause${shortP===1?"":"s"}, ${longSil.length} long silence${longSil.length===1?"":"s"}, ${stretched} stretched sound${stretched===1?"":"s"}, melody ${sd===null?"-":sd.toFixed(1)}, loudness ${Math.round(snr)} dB. I'd like help preparing for interviews.`;
  $("#rep").innerHTML=`<div class="iv-rep"><div class="iv-head"><div class="iv-score" style="--p:${score};--c:${label[1]}"><b>${score}</b><small>/100</small></div><div><h4 style="color:${label[1]}">${label[0]}</h4><p>${prev===null?"Your first test. Try again after a week of practice to compare.":"Last time: "+prev+" → now "+score+" ("+(score-prev>=0?"+":"")+(score-prev)+")"}</p></div></div>
   <div class="iv-rows">${Object.values(R).map(x=>`<div class="iv-row ${x.s}"><span class="iv-ic">${x.ic}</span><div><b>${x.n}</b><small>${x.m}</small></div><span class="iv-val">${x.v}</span></div>`).join("")}</div>
   ${good.length?`<h5>✅ What went well</h5><ul class="iv-ok">${good.map(k=>`<li>${GOOD[k]}</li>`).join("")}</ul>`:""}
   ${bad.length?`<h5>🎯 Work on ${bad.length===1?"this":"these "+bad.length} next</h5><ol class="iv-fix">${bad.map(k=>`<li><b>${FIX[k][0]}</b><span>${FIX[k][1]}</span>${FIX[k][2].length?`<div class="row">${btns(FIX[k][2])}</div>`:""}</li>`).join("")}</ol>`:`<h5>🎯 Next step</h5><p>Great delivery. Now try it on a video call with a friend, or practise a phone interview.</p><div class="row">${btns(["phone"])}</div>`}
   <div class="row iv-acts"><button class="btn" id="play" ${url?"":"disabled"}>▶ Listen to your answer</button><a class="btn wa" target="_blank" rel="noopener" href="${WA+encodeURIComponent(msg)}">Send my result on WhatsApp</a></div>
   <audio id="au" controls hidden></audio>
   <p class="vm-note">Rough measures from your phone's mic: use them to practise, not as a score of you. A therapist listens for much more, including what you say.</p>
   ${guideHtml(false)}</div>`;
  if(url)$("#au").src=url;window.__iv={score,len,rate,shortP,longSil:longSil.length,stretched,sd,snr,status:Object.fromEntries(Object.entries(R).map(([k,x])=>[k,x.s]))}}
 el.onclick=async e=>{const b=e.target.closest("button");if(!b)return;
  if(b.dataset.open){openTool(b.dataset.open);return}
  if(b.id==="play"){const a=$("#au");if(a&&url){a.hidden=false;a.src=url;a.play().catch(()=>{})}return}
  if(b.id==="dn"){finish();return}
  if(b.id==="go"){if(phase==="cal"||phase==="run"){return}
   try{await mic()}catch(er){$("#ivs").textContent=micMsg(er);return}
   reset();tap();phase="cal";b.disabled=true;b.textContent="● Listening";$("#rep").innerHTML="";mark(-1);$("#sec").textContent="60";$("#arc").style.strokeDashoffset=0;$("#ivs").textContent="Stay quiet for 1 second…";
   const g=el.querySelector(".iv-guide");if(g)g.open=false}}};
