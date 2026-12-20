#!/usr/bin/env python3
"""Build the 3 online programme pages (Stammering, Voice, Clear Sounds).

Output: website/public/<BASE>/{stammering,voice,clear-speech}/index.html + assets/.
Preview: BASE = "online-edf6b2" (hidden, noindex). On the owner's "commit": BASE = "online".
Tools (tongue explorer, voice meters, X-ray ...) are taken from the feature lab source.
Run: python3 website/drafts/build_online_pages.py [base]
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from online_pages_content import COMMON, TOOLS, TOPICS

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = sys.argv[1] if len(sys.argv) > 1 else "online-edf6b2"
PREVIEW = BASE != "online"
OUT = ROOT / "website" / "public" / BASE
LAB = (ROOT / "marketing/online-programme/feature-lab/index.html").read_text()

# ---------- reuse the lab's styles and tools ----------
lab_css = LAB.split("<style>", 1)[1].split("</style>", 1)[0]
helpers = LAB[LAB.index("const loop=fn=>"):LAB.index("/* ---------- demos ---------- */")]
tools = LAB[LAB.index("const D={};"):LAB.index("/* ---------- summary ---------- */")]
for drop in ("hub", "hero", "bento", "lang", "check", "journey"):  # page has its own versions
    m = re.search(r"\nD\.%s=el=>.*?(?=\nD\.[a-z]+=el=>|\n/\*|\Z)" % drop, tools, re.S)
    tools = tools.replace(m.group(0), "")
helpers = helpers.replace('const acc=()=>getComputedStyle(document.getElementById("stage"))',
                          'const acc=()=>getComputedStyle(document.getElementById("stage")||document.body)')

PAGE_CSS = r"""
@view-transition{navigation:auto}
.vt-head{view-transition-name:head}
html{scroll-behavior:smooth}
main{max-width:none;padding:0;margin:0}
:root{--acc2:#2f8fdc}
.bx .big{position:absolute;right:16px;bottom:8px;font-size:clamp(48px,7vw,84px);font-weight:800;line-height:1;background:linear-gradient(180deg,#9fdcff,#2f8fdc);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(92,200,255,.45))}
body{background:radial-gradient(1100px 600px at 85% -5%,#123d6c 0,transparent 60%),var(--bg)}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
@media(max-width:600px){#stage{padding:10px}.tx-cap{font-size:13.5px}}
.res-ent{margin:8px 0 0;padding:8px 10px;border-radius:10px;background:rgba(255,181,71,.12);border:1px solid rgba(255,181,71,.35);font-size:14.5px}
header.bar{position:sticky;top:0;z-index:20;background:rgba(4,15,31,.82);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.bar .wrap{display:flex;align-items:center;gap:12px;min-height:64px;flex-wrap:wrap;padding-block:8px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);margin-right:auto}
.logo i{width:38px;height:38px;border-radius:11px;background:#fff;display:grid;place-items:center;flex:none;box-shadow:0 0 18px rgba(92,200,255,.35)}
.logo img{width:28px;height:28px}
.logo b{display:block;font-size:17px;letter-spacing:.06em}.logo small{display:block;font-size:12px;color:var(--mut);margin-top:-2px}
.seg{display:flex;background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:14px;padding:3px;gap:2px}
.seg a,.seg button{border:0;background:none;color:var(--mut);font-weight:700;font-size:14px;padding:8px 12px;border-radius:11px;text-decoration:none;white-space:nowrap;min-height:40px;display:flex;align-items:center}
.seg .on{background:var(--acc);color:#fff;box-shadow:0 0 16px rgba(47,143,220,.55)}
.hero{position:relative;overflow:hidden;padding:42px 0 30px}
#waves{position:absolute;inset:0;width:100%;height:100%;opacity:.55;pointer-events:none;border-radius:0}
.hero .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:24px;align-items:center}
.eyebrow{display:inline-block;color:var(--cyan);font-weight:700;font-size:13px;border:1px solid var(--line);border-radius:30px;padding:5px 12px;background:rgba(92,200,255,.07)}
.hero h1{font-size:clamp(32px,5vw,56px);line-height:1.04;margin:14px 0 12px;letter-spacing:-.01em;background:linear-gradient(90deg,#fff,#9fdcff);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.sub{color:#c7dcf2;font-size:18px;margin:0 0 14px;max-width:560px}
.hero .typing{margin-bottom:18px}
.scene{height:380px}
.sec{padding:46px 0}
.sec h2{font-size:clamp(26px,3.4vw,38px);margin:0 0 6px;line-height:1.1}
.sec .lead{color:var(--mut);margin:0 0 20px;max-width:680px}
.card{background:linear-gradient(160deg,rgba(15,52,96,.7),rgba(5,21,43,.85));border:1px solid var(--line);border-radius:22px;padding:20px}
.qs .q p{font-size:17px}
.labtabs{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;margin-bottom:12px;scrollbar-width:thin}
.labtabs .chip{flex:none}
.lab-swipe{display:none;margin:-6px 0 10px;font-size:13px;color:var(--mut)}@media(max-width:860px){.lab-swipe{display:block}}
#stage{--acc2:var(--acc);background:radial-gradient(circle at 50% 30%,#0f3460,#05152b);border:1px solid var(--line);border-radius:22px;padding:18px;min-height:440px;position:relative;overflow:hidden}
#stage h3{margin:0 0 2px;font-size:24px}#stage .hint{color:var(--mut);margin:0 0 14px;font-size:15px}
.stage-glow{position:absolute;inset:-40%;background:conic-gradient(from 0deg,transparent,rgba(47,143,220,.15),transparent 40%);animation:rot 12s linear infinite;pointer-events:none}
@keyframes rot{to{transform:rotate(360deg)}}
#stage>*:not(.stage-glow){position:relative}
.bento{grid-auto-rows:120px}
.bx b{font-size:18px}
.prices b{font-size:30px}
.prices .strike{font-size:15px;color:var(--mut);text-decoration:line-through;font-weight:600}
.th{display:grid;grid-template-columns:auto minmax(0,1fr);gap:18px;align-items:center}
.th .av{width:96px;height:96px;border-radius:28px;background:linear-gradient(140deg,var(--cyan),var(--acc));display:grid;place-items:center;font-size:34px;font-weight:800;box-shadow:0 0 40px rgba(47,143,220,.5)}
.th h3{margin:0;font-size:24px}.th .role{color:var(--mut);margin:2px 0 10px}
.ticks{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 14px}
.ticks li:before{content:"✓ ";color:var(--ok);font-weight:800}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;counter-reset:s}
.steps .card{position:relative;padding-top:52px}
.steps .card:before{counter-increment:s;content:counter(s);position:absolute;left:18px;top:14px;width:30px;height:30px;border-radius:50%;background:var(--acc);display:grid;place-items:center;font-weight:800;box-shadow:0 0 14px var(--acc)}
.steps b{display:block;font-size:18px}.steps span{color:var(--mut)}
details{border-bottom:1px solid var(--line);padding:4px 0}
summary{cursor:pointer;font-weight:700;font-size:17px;padding:12px 0;list-style:none;display:flex;justify-content:space-between;gap:10px}
summary:after{content:"+";color:var(--cyan);font-size:22px;line-height:1}details[open] summary:after{content:"–"}
details p{margin:0 0 14px;color:#c7dcf2}
.cta-band{text-align:center;padding:40px 20px;border-radius:26px;background:linear-gradient(135deg,#0b3263,#1a6fb8);box-shadow:0 20px 60px -20px rgba(47,143,220,.6)}
.cta-band h2{margin:0 0 14px}
footer{border-top:1px solid var(--line);padding:26px 0 110px;color:var(--mut);font-size:14px}
footer b{color:var(--ink)}footer a{color:var(--cyan)}
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(4,15,31,.92);backdrop-filter:blur(12px);border-top:1px solid var(--line)}
.sticky a{flex:1}
.rv{opacity:0;transform:translateY(24px);transition:opacity .7s,transform .7s}.rv.in{opacity:1;transform:none}
.cursor-glow{position:fixed;width:340px;height:340px;border-radius:50%;pointer-events:none;background:radial-gradient(circle,rgba(92,200,255,.12),transparent 65%);transform:translate(-50%,-50%);z-index:0;left:-400px;top:-400px}
.smp{display:grid;grid-template-columns:auto minmax(0,1fr);gap:24px;align-items:center}
.smp img{width:220px;height:auto;border-radius:10px;display:block;box-shadow:0 20px 50px -10px rgba(0,0,0,.7),0 0 0 1px var(--line);transform:rotate(-3deg);transition:transform .4s}
.smp img:hover{transform:rotate(0) scale(1.03)}.smp-l{color:var(--mut);margin:-8px 0 14px}
@media(max-width:600px){.smp{grid-template-columns:minmax(0,1fr);justify-items:center;text-align:center}.smp img{width:180px}}
.modal{position:fixed;inset:0;z-index:60;background:rgba(2,8,18,.75);backdrop-filter:blur(6px);display:grid;place-items:center;padding:16px}
.modal[hidden]{display:none}
.mbox{position:relative;width:min(420px,100%);background:linear-gradient(160deg,#0f3460,#061730);border:1px solid var(--line);border-radius:22px;padding:22px;box-shadow:0 30px 80px -20px #000;animation:zoomin .35s cubic-bezier(.2,.9,.3,1)}
.mbox h3{margin:0 0 4px;font-size:22px}.mbox p{margin:0 0 12px;color:#c7dcf2}
.mx{position:absolute;right:10px;top:10px;width:40px;height:40px;border-radius:12px;border:1px solid var(--line);background:rgba(255,255,255,.06)}
.mphone{display:flex;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#04101f}
.mphone span{padding:13px 12px;color:var(--mut);font-weight:700;border-right:1px solid var(--line)}
.mphone input{flex:1;border:0;background:none;color:var(--ink);font:inherit;font-size:18px;padding:12px;letter-spacing:.04em;outline:none}
.mphone:focus-within{border-color:var(--cyan);box-shadow:0 0 0 3px rgba(92,200,255,.2)}
.merr{color:#ff8a8f!important;font-weight:700;min-height:22px;margin:4px 0 8px!important}
.mcount{font-size:13px;color:var(--warn)!important;font-weight:700;margin:6px 0 0!important;min-height:18px}.mcount.ok{color:var(--ok)!important}
.mbox .btn{width:100%}.mcon{font-size:12px;color:var(--mut)!important;margin:10px 0 0!important}
.cb-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.plist{display:grid;gap:10px}
.pr{--c:#22c55e;display:grid;grid-template-columns:8px minmax(0,1fr) auto;gap:14px;align-items:center;border-radius:18px;padding:14px 18px 14px 0;overflow:hidden;background:linear-gradient(90deg,color-mix(in srgb,var(--c) 18%,#071a33),#071a33 70%);border:1px solid color-mix(in srgb,var(--c) 55%,transparent)}
.pr.g{--c:#22c55e;box-shadow:0 0 30px -6px rgba(34,197,94,.55)}.pr.a{--c:#f59e0b}.pr.r{--c:#ef4444}
.pr i{align-self:stretch;background:var(--c);border-radius:0 6px 6px 0}
.pr b{display:block;font-size:18px}.pr small{color:#c7dcf2;font-size:14px}
.pr .amt{font-size:clamp(26px,4vw,36px);font-weight:800;color:var(--c);text-align:right;line-height:1.1}
.pr .amt>span{display:block;font-size:13px;color:#e8f3ff;background:color-mix(in srgb,var(--c) 35%,transparent);border-radius:20px;padding:2px 10px;margin-top:4px;font-weight:700}
@media(max-width:860px){.hero .wrap{grid-template-columns:minmax(0,1fr)}.scene{height:300px}.steps{grid-template-columns:minmax(0,1fr)}.ticks{grid-template-columns:minmax(0,1fr)}.sticky{display:flex}.bar .wrap{gap:8px}.seg a,.seg button{padding:7px 9px;font-size:13px}.topics{order:3;width:100%}.topics a{flex:1;justify-content:center}.cursor-glow{display:none}}
@media(max-width:420px){.tile{transform:scale(.88)}}
"""

ENGINE = r"""
const WA="https://wa.me/919910671188?text=";
let cur=null,stop=[];
const P=window.PAGE,LANGS=["en","hi","hl"];
let lang=(new URLSearchParams(location.search).get("lang")||(()=>{try{return localStorage.getItem("vz-lang")}catch(e){}})()||"en");if(!LANGS.includes(lang))lang="en";
const T=k=>(P.L[lang]&&P.L[lang][k]!=null)?P.L[lang][k]:P.L.en[k];
""" + "%%HELPERS%%" + "\n%%TOOLS%%\n" + r"""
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
let labOn=false;const want=location.hash.startsWith("#tool-")?location.hash.slice(6):"";
if(want&&P.tools.includes(want)){labOn=true;tool(want);setTimeout(()=>document.getElementById("stage").scrollIntoView({block:"start"}),60)}
new IntersectionObserver(es=>{if(es[0].isIntersecting&&!labOn){labOn=true;tool(P.tools[0])}},{rootMargin:"200px"}).observe(document.getElementById("stage"));
window.__vzOpen=id=>{if(id==="check"){document.getElementById("qs").scrollIntoView({behavior:"smooth",block:"center"});return}
 if(P.tools.includes(id)){labOn=true;tool(id);document.getElementById("stage").scrollIntoView({behavior:"smooth",block:"start"});return}
 const dir=Object.keys(P.all).find(d=>P.all[d].includes(id));if(dir)location.href="../"+dir+"/"+(lang==="en"?"":"?lang="+lang)+"#tool-"+id};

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
"""

def e(s): return html.escape(s, quote=True)

TOPIC_KEYS = ["stam", "voice", "clear"]
WA_TAG = {"stam": "Online Stammering Programme", "voice": "Online Voice Programme", "clear": "Online Clear Speech Programme"}


def flat(topic, lang):
    d = dict(COMMON[lang])
    t = TOPICS[topic][lang]
    d.update(h1=t["h1"], sub=t["sub"], type=t["type"])
    for i, q in enumerate(t["q"]): d[f"q{i}"] = q
    for i, w in enumerate(t["weeks"]): d[f"w{i}"] = w
    faq = t["faq"] + [[COMMON[lang]["need_q"], COMMON[lang]["need_a"]]]
    for i, (q, a) in enumerate(faq): d[f"fq{i}"] = q; d[f"fa{i}"] = a
    for tid in TOPICS[topic]["tools"]:
        d[f"tool_{tid}_t"], d[f"tool_{tid}_d"] = TOOLS[tid][lang]
    return d


def page(topic):
    T = TOPICS[topic]
    L = {lg: flat(topic, lg) for lg in ("en", "hi", "hl")}
    en = L["en"]
    k = lambda key, tag="span", cls="": f'<{tag} data-k="{key}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{e(en[key])}</{tag}>'
    topics = "".join(
        f'<a href="../{TOPICS[t]["dir"]}/" data-href="../{TOPICS[t]["dir"]}/" class="{"on" if t == topic else ""}" data-k="t_{t}"{" aria-current=page" if t == topic else ""}>{e(en["t_" + t])}</a>'
        for t in TOPIC_KEYS)
    qs = "".join(
        f'<div class="q"><p>{i + 1}. {k(f"q{i}")}</p><div class="row">' +
        "".join(f'<button class="chip" data-q="{i}" data-o="{o}" data-k="o{o}">{e(en[f"o{o}"])}</button>' for o in (1, 2, 3)) +
        "</div></div>" for i in range(4))
    labtabs = "".join(f'<button class="chip" data-t="{t}" data-k="tool_{t}_t">{e(en[f"tool_{t}_t"])}</button>' for t in T["tools"])
    weeks = "".join(f'<button class="wk"><div class="f"><span data-k="wk">{e(en["wk"])}</span>&nbsp;{i + 1}</div><div class="b" data-k="w{i}">{e(en[f"w{i}"])}</div></button>' for i in range(12))
    faq = "".join(f'<details><summary data-k="fq{i}">{e(en[f"fq{i}"])}</summary><p data-k="fa{i}">{e(en[f"fa{i}"])}</p></details>' for i in range(4))
    data = {"topic": topic, "code": TOPICS[topic]["code"], "cbTopic": {"stam": "stammering", "voice": "adult", "clear": "adult"}[topic], "tools": T["tools"], "all": {TOPICS[x]["dir"]: TOPICS[x]["tools"] for x in TOPIC_KEYS}, "waTag": WA_TAG[topic], "L": L}
    wa = "https://wa.me/919910671188?text=" + __import__("urllib.parse").parse.quote(f"[{WA_TAG[topic]}] " + en["wa_msg"])
    robots = '<meta name="robots" content="noindex, nofollow">' if PREVIEW else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(T['title'])}</title>
<meta name="description" content="{e(T['desc'])}">
{robots}<meta name="theme-color" content="#040f1f">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Noto+Sans+Devanagari:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/app.css">
</head><body>
<div class="cursor-glow"></div>
<header class="bar vt-head"><div class="wrap">
 <a class="logo" href="#top"><i><img src="../../brand-mark.png" alt="" width="28" height="28"></i><span><b>VOCALZZ</b><small data-k="brand_sub">{e(en['brand_sub'])}</small></span></a>
 <nav class="seg topics" aria-label="Topic">{topics}</nav>
 <div class="seg" id="langs" aria-label="Language"><button data-l="en">EN</button><button data-l="hi">हिंदी</button><button data-l="hl">Hinglish</button></div>
</div></header>
<main id="top">
<section class="hero"><canvas id="waves"></canvas><div class="wrap">
 <div><span class="eyebrow" data-k="eyebrow">{e(en['eyebrow'])}</span>
  <h1 data-k="h1">{e(en['h1'])}</h1><p class="sub" data-k="sub">{e(en['sub'])}</p>
  <div class="typing" id="ty"></div>
  <div class="row"><a class="btn wa wa-link" href="{wa}" target="_blank" rel="noopener">💬 <span data-k="cta_wa">{e(en['cta_wa'])}</span></a><a class="btn" href="#lab" data-k="cta_lab">{e(en['cta_lab'])}</a></div></div>
 <div class="scene" id="sc"><div class="tilt" id="tl">
  <canvas id="orb" width="400" height="400" style="position:absolute;left:50%;top:50%;width:200px;height:200px;margin:-100px 0 0 -100px"></canvas>
  <div class="tile" style="left:0;top:4%;width:170px"><small data-k="tile1a">{e(en['tile1a'])}</small><b>4.9★</b> <span style="color:var(--mut);font-size:13px" data-k="tile1c">{e(en['tile1c'])}</span></div>
  <div class="tile" style="right:0;top:12%;width:170px;animation-delay:-2s"><small data-k="tile2a">{e(en['tile2a'])}</small><b data-k="tile2b" style="font-size:16px">{e(en['tile2b'])}</b></div>
  <div class="tile" style="left:4%;bottom:6%;width:160px;animation-delay:-4s"><small data-k="tile3a">{e(en['tile3a'])}</small><b data-k="tile3b">{e(en['tile3b'])}</b></div>
  <div class="tile" style="right:2%;bottom:2%;width:180px;animation-delay:-1s"><small data-k="tile4a">{e(en['tile4a'])}</small><b data-k="tile4b" style="font-size:16px">{e(en['tile4b'])}</b></div>
 </div></div>
</div></section>

<section class="sec"><div class="wrap rv"><div class="card">
 <h2 data-k="check_h">{e(en['check_h'])}</h2><p class="lead" data-k="check_p">{e(en['check_p'])}</p>
 <div class="qs" id="qs">{qs}</div><div class="meter"><i id="bar"></i></div>
 <div class="result" id="res"><b id="resh"></b><p style="margin:6px 0 10px;color:var(--mut)" data-k="res_p">{e(en['res_p'])}</p><a class="btn wa" id="reswa" href="#" target="_blank" rel="noopener" data-k="res_btn">{e(en['res_btn'])}</a></div>
</div></div></section>

<section class="sec" id="lab"><div class="wrap rv">
 <h2 data-k="lab_h">{e(en['lab_h'])}</h2><p class="lead" data-k="lab_p">{e(en['lab_p'])}</p>
 <div class="labtabs" id="labtabs">{labtabs}</div><p class="lab-swipe" data-k="lab_swipe">{e(en["lab_swipe"])}</p>
 <div id="stage"><div class="stage-glow"></div><h3 id="tt"></h3><p class="hint" id="td"></p><div id="demo"></div></div>
</div></section>

<section class="sec"><div class="wrap rv">
 <h2 data-k="inside_h">{e(en['inside_h'])}</h2><p class="lead"></p>
 <div class="bento">
  <div class="bx w2 h2"><b data-k="b1" style="font-size:26px">{e(en['b1'])}</b><span data-k="b1s">{e(en['b1s'])}</span><div class="big">15×30′</div></div>
  <div class="bx w2"><b data-k="b2">{e(en['b2'])}</b><span data-k="b2s">{e(en['b2s'])}</span></div>
  <div class="bx"><b data-k="b3">{e(en['b3'])}</b><span data-k="b3s">{e(en['b3s'])}</span></div>
  <div class="bx"><b data-k="b4">{e(en['b4'])}</b><span data-k="b4s">{e(en['b4s'])}</span></div>
  <div class="bx w2"><b data-k="b5">{e(en['b5'])}</b><span data-k="b5s">{e(en['b5s'])}</span></div>
  <div class="bx w2"><b data-k="b6">{e(en['b6'])}</b><span data-k="b6s">{e(en['b6s'])}</span></div>
 </div>
</div></section>

<section class="sec" id="sample"><div class="wrap rv"><div class="card smp">
 <a id="smpImgA" href="#" target="_blank" rel="noopener"><img id="smpImg" src="../samples/{TOPICS[topic]['code']}-en.jpg" alt="" width="300" height="424" loading="lazy"></a>
 <div><h2 data-k="smp_h">{e(en['smp_h'])}</h2><p class="lead" data-k="smp_p">{e(en['smp_p'])}</p>
 <p class="smp-l">📄 2 pages · <b data-k="smp_l">{e(en['smp_l'])}</b></p>
 <a class="btn pri" id="smpBtn" href="../samples/{TOPICS[topic]['code']}-en.pdf" target="_blank" rel="noopener">⬇ <span data-k="smp_btn">{e(en['smp_btn'])}</span></a></div>
</div></div></section>

<section class="sec"><div class="wrap rv">
 <h2 data-k="path_h">{e(en['path_h'])}</h2><p class="lead" data-k="path_p">{e(en['path_p'])}</p>
 <div class="weeks" id="weeks">{weeks}</div>
</div></section>

<section class="sec" id="fees"><div class="wrap rv">
 <h2 data-k="fee_h">{e(en['fee_h'])}</h2>
 <div class="plist">
  <div class="pr g"><i></i><div><b data-k="f1a">{e(en['f1a'])}</b><small data-k="f1c">{e(en['f1c'])}</small></div><div class="amt">₹11,500<span><span data-k="save">{e(en['save'])}</span> ₹3,500</span></div></div>
  <div class="pr a"><i></i><div><b data-k="f2a">{e(en['f2a'])}</b><small data-k="f2c">{e(en['f2c'])}</small></div><div class="amt">₹12,500<span><span data-k="save">{e(en['save'])}</span> ₹2,500</span></div></div>
  <div class="pr r"><i></i><div><b data-k="f3a">{e(en['f3a'])}</b><small data-k="f3c">{e(en['f3c'])}</small></div><div class="amt">₹15,000</div></div>
 </div><p class="lead" style="margin-top:12px" data-k="fee_note">{e(en['fee_note'])}</p>
</div></section>

<section class="sec"><div class="wrap rv"><div class="card th">
 <div class="av">TG</div>
 <div><small style="color:var(--cyan);font-weight:700" data-k="th_h">{e(en['th_h'])}</small><h3 data-k="th_name">{e(en['th_name'])}</h3><p class="role" data-k="th_role">{e(en['th_role'])}</p>
 <ul class="ticks"><li data-k="th1">{e(en['th1'])}</li><li data-k="th2">{e(en['th2'])}</li><li data-k="th3">{e(en['th3'])}</li><li data-k="th4">{e(en['th4'])}</li></ul></div>
</div></div></section>

<section class="sec"><div class="wrap rv">
 <h2 data-k="how_h">{e(en['how_h'])}</h2><p class="lead"></p>
 <div class="steps"><div class="card"><b data-k="s1">{e(en['s1'])}</b><span data-k="s1p">{e(en['s1p'])}</span></div><div class="card"><b data-k="s2">{e(en['s2'])}</b><span data-k="s2p">{e(en['s2p'])}</span></div><div class="card"><b data-k="s3">{e(en['s3'])}</b><span data-k="s3p">{e(en['s3p'])}</span></div></div>
</div></section>

<section class="sec"><div class="wrap rv"><h2 data-k="faq_h">{e(en['faq_h'])}</h2>{faq}</div></section>

<section class="sec"><div class="wrap rv"><div class="cta-band"><h2 data-k="h1">{e(en['h1'])}</h2>
 <div class="row" style="justify-content:center"><a class="btn wa wa-link" href="{wa}" target="_blank" rel="noopener">💬 <span data-k="cta_wa">{e(en['cta_wa'])}</span></a><a class="btn" href="tel:+919910671188">📞 +91 99106 71188</a></div></div></div></section>
</main>
<footer><div class="wrap"><b>Vocalzz Speech &amp; Audio</b> · Better Communication, Better Life<br>
<span data-k="foot">{e(en['foot'])}</span><br>
<a href="tel:+919910671188">+91 99106 71188</a> · <a href="mailto:contactus@vocalzz.com">contactus@vocalzz.com</a></div></footer>
<div class="modal" id="smpModal" role="dialog" aria-modal="true" aria-labelledby="mh" hidden><form class="mbox" id="smpForm" novalidate>
 <button type="button" class="mx" id="smpX" aria-label="Close">✕</button>
 <h3 id="mh" data-k="m_h">{e(en['m_h'])}</h3><p data-k="m_p">{e(en['m_p'])}</p>
 <div class="mphone"><span>+91</span><input id="smpPhone" name="tel" type="tel" inputmode="numeric" autocomplete="tel-national" data-kp="m_ph" placeholder="{e(en['m_ph'])}" required></div>
 <p class="mcount" id="smpCount" aria-live="polite"></p><p class="merr" id="smpErr" role="alert"></p>
 <input class="cb-hp" name="website" id="smpHp" tabindex="-1" autocomplete="off" aria-hidden="true">
 <button class="btn pri" type="submit">⬇ <span data-k="m_btn">{e(en['m_btn'])}</span></button>
 <p class="mcon" data-k="m_consent">{e(en['m_consent'])}</p>
</form></div>
<div class="sticky"><a class="btn wa wa-link" href="{wa}" target="_blank" rel="noopener">💬 <span data-k="cta_wa">{e(en['cta_wa'])}</span></a><a class="btn" href="tel:+919910671188">📞 <span data-k="cta_call">{e(en['cta_call'])}</span></a></div>
<script>window.PAGE={json.dumps(data, ensure_ascii=False)};</script>
<script src="../assets/app.js" defer></script>
</body></html>
"""


def main():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "assets/app.css").write_text(lab_css + PAGE_CSS)
    (OUT / "assets/app.js").write_text("{\n" + ENGINE.replace("%%HELPERS%%", helpers).replace("%%TOOLS%%", tools) + "\n}\n")
    import shutil, subprocess
    smp = ROOT / "marketing/online-programme/handbook/web-samples"
    (OUT / "samples").mkdir(exist_ok=True)
    for pdf in sorted(smp.glob("*.pdf")):
        shutil.copy(pdf, OUT / "samples" / pdf.name)
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-scale-to", "440", "-jpeg", "-jpegopt", "quality=82", "-singlefile", str(pdf), str(OUT / "samples" / pdf.stem)], check=True, stderr=subprocess.DEVNULL)
    for t in TOPIC_KEYS:
        d = OUT / TOPICS[t]["dir"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(t))
    (OUT / "index.html").write_text('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=stammering/">'
                                    + ('<meta name="robots" content="noindex, nofollow">' if PREVIEW else "") + '<title>Vocalzz Online</title>')
    print("built", OUT)


main()
