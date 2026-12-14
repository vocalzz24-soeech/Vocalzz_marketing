"""Free 2-page handbook samples for the online pages (14 Dec 2026).
One sample per topic (Stammering, Voice, Clear Sounds) per language (English, Hindi, Hinglish) = 9 PDFs.
Reuses the drawings, text and style of handbook sample 2 (build_sample2.py). Diagrams only: no photos, no faces.
Run: NODE_PATH=$(npm root -g) python3 build_web_samples.py  -> web-samples/<topic>-<lang>.pdf
Dr. Tanu must check the content before ads go live.
"""
import pathlib, subprocess, math

HERE = pathlib.Path(__file__).parent
src = (HERE / "build_sample2.py").read_text()
ns = {"__file__": str(HERE / "build_sample2.py")}
exec(src[:src.index("cover = f'''")], ns)                    # drawings, S-sound text, page builders
exec(src[src.index("CSS = "):src.index("html = f")], ns)      # style
g = ns
BLUE, DARK, SOFT, INK, GREY, RED, GREEN = (g[k] for k in ("BLUE", "DARK", "SOFT", "INK", "GREY", "RED", "GREEN"))
side, front, T, CSS, MARK, LOGO = g["side"], g["front"], g["T"], g["CSS"], g["MARK"], g["LOGO"]
AMBER = "#f59e0b"
OUT = HERE / "web-samples"

SAMPLE = {"en": ("FREE SAMPLE", "Free sample · The full handbook comes with the programme · WhatsApp +91 99106 71188"),
          "hi": ("मुफ़्त नमूना", "मुफ़्त नमूना · पूरी हैंडबुक प्रोग्राम के साथ मिलती है · WhatsApp +91 99106 71188"),
          "hn": ("FREE SAMPLE", "Free sample · Poori handbook programme ke saath milti hai · WhatsApp +91 99106 71188")}


def shell(L, inner, pno):
    tag, foot = SAMPLE[L]
    return f'''<section class="page">
<div class="wm"><img src="data:image/png;base64,{MARK}"></div>
<div class="wmtext">VOCALZZ SPEECH &amp; AUDIO · FREE SAMPLE</div>
<div class="topbar"><img src="data:image/png;base64,{LOGO}"><span><span class="langtag sm">{tag}</span> <span class="langtag">{T[L]["lang"]}</span></span></div>
{inner}
<footer><span>© Vocalzz Speech &amp; Audio · {foot}</span><span>{g["DISCLAIMER"][L]} · {pno}/2</span></footer></section>'''


def svg(vb, body):
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{g["DEFS"]}{body}</svg>'


def bubble(text, col=BLUE):
    return svg("0 0 170 110", f'<path d="M14,14 H156 a10,10 0 0 1 10,10 V70 a10,10 0 0 1 -10,10 H60 L36,100 L42,80 H14 a10,10 0 0 1 -10,-10 V24 a10,10 0 0 1 10,-10Z" fill="#fff" stroke="{col}" stroke-width="4"/>'
                              f'<text x="85" y="56" font-size="22" font-weight="800" fill="{DARK}" text-anchor="middle">{text}</text>')


def lungs():
    b = ""
    for sx in (1, -1):
        b += f'<path d="M{85+sx*8},30 C{85+sx*50},26 {85+sx*58},70 {85+sx*52},96 C{85+sx*40},102 {85+sx*14},100 {85+sx*10},90 Z" fill="#cfe6fb" stroke="{BLUE}" stroke-width="3"/>'
    b += f'<path d="M85,2 V40" stroke="{BLUE}" stroke-width="5"/><path d="M85,40 L72,52 M85,40 L98,52" stroke="{BLUE}" stroke-width="4"/>'
    b += f'<path d="M30,10 L56,30" stroke="{GREEN}" stroke-width="3" marker-end="url(#ar)"/><path d="M140,10 L114,30" stroke="{GREEN}" stroke-width="3" marker-end="url(#ar)"/>'
    return svg("0 0 170 110", b)


def gauge(t):
    b = (f'<defs><linearGradient id="gg"><stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="{AMBER}"/><stop offset="1" stop-color="{RED}"/></linearGradient></defs>'
         f'<rect x="20" y="40" width="560" height="26" rx="13" fill="url(#gg)"/>')
    for i in range(11):
        x = 20 + i * 56
        b += f'<line x1="{x}" y1="70" x2="{x}" y2="78" stroke="{INK}" stroke-width="2"/><text x="{x}" y="94" font-size="14" text-anchor="middle" fill="{INK}">{i}</text>'
    for v, col, lab in ((2, GREEN, t["g_aim"]), (9, RED, t["g_hard"])):
        x = 20 + v * 56
        b += f'<path d="M{x},36 l-10,-14 h20 z" fill="{col}"/><text x="{x}" y="16" font-size="16" font-weight="800" fill="{col}" text-anchor="middle">{lab}</text>'
    b += f'<text x="300" y="116" font-size="13" fill="{GREY}" text-anchor="middle">{t["g_scale"]}</text>'
    return f'<svg viewBox="0 0 600 122" xmlns="http://www.w3.org/2000/svg">{b}</svg>'


def throat(high, t=None, small=False, waves=True, wide=False):
    by = 62 if high else 132
    nar = 0 if (not high or wide) else 14
    b = (f'<path d="M110,6 C{108+nar},80 {108+nar},160 110,234" fill="none" stroke="#d29a85" stroke-width="8"/>'
         f'<path d="M190,6 C{192-nar},80 {192-nar},160 190,234" fill="none" stroke="#d29a85" stroke-width="8"/>'
         f'<rect x="{114+nar/2}" y="{by}" width="{72-nar}" height="42" rx="14" fill="#f7c9b6" stroke="#b77462" stroke-width="3"/>'
         f'<path d="M{124+nar/2},{by+12} L150,{by+32} L{176-nar/2},{by+12}" fill="none" stroke="#b77462" stroke-width="3"/>')
    if high:
        for dx in (98, 202):
            b += f'<path d="M{dx},{by-4} l6,8 l-6,8 l6,8 l-6,8 l6,8" fill="none" stroke="{RED}" stroke-width="3"/>'
    if t and not small:
        b += (f'<line x1="40" y1="20" x2="40" y2="220" stroke="{GREY}" stroke-width="2" marker-end="url(#ar)"/>'
              f'<text x="46" y="34" font-size="15" font-weight="700" fill="{GREY}">{t["l_high"]}</text>'
              f'<text x="46" y="214" font-size="15" font-weight="700" fill="{GREY}">{t["l_low"]}</text>'
              f'<line x1="186" y1="{by+21}" x2="214" y2="{by+21}" stroke="{INK}" stroke-width="1.5"/>'
              f'<text x="216" y="{by+26}" font-size="14" font-weight="700" fill="{INK}">{t["l_box"]}</text>')
    if waves:
        col = RED if high else GREEN
        pts = []
        for i in range(0, 81, 2):
            amp = 5 if high else 16
            per = 6 if high else 26
            pts.append(f"{216+i},{(by+80 if not t else 190)+amp*math.sin(i/per*2*math.pi)}")
        b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="3"/>'
    return svg("0 0 300 240" if not small else "60 0 200 240", b)


def torso(where, arrows=False):
    col = RED if where == "throat" else GREEN
    b = (f'<path d="M20,170 C20,110 50,92 82,88 L82,56 C82,44 118,44 118,56 L118,88 C150,92 180,110 180,170 Z" fill="#f6d8ca" stroke="#d29a85" stroke-width="3"/>')
    if where == "throat":
        for r in (10, 18):
            b += f'<path d="M{100-r},{66-r/2} Q100,{66-r} {100+r},{66-r/2}" fill="none" stroke="{col}" stroke-width="3"/>'
        b += f'<path d="M90,62 l20,0" stroke="{col}" stroke-width="5"/>'
    else:
        for r in (14, 26, 38):
            b += f'<path d="M{100-r},{128-r/2} Q100,{128-r} {100+r},{128-r/2}" fill="none" stroke="{col}" stroke-width="3"/>'
        b += f'<path d="M84,26 Q100,14 116,26 M78,16 Q100,0 122,16" fill="none" stroke="{col}" stroke-width="3"/>'
    if arrows:
        b += f'<path d="M48,70 V92" stroke="{BLUE}" stroke-width="4" marker-end="url(#ar)"/><path d="M152,70 V92" stroke="{BLUE}" stroke-width="4" marker-end="url(#ar)"/>'
    return svg("0 0 200 172", b)


# ------------------------------------------------------------------ text
COMMON_KEYS = ("lang", "h_look", "h_steps", "h_feel", "h_time", "h_rep", "h_stop", "h_ladder", "h_track", "tday", "tcols", "l_tip", "l_teeth", "l_air")
STAM = {
 "en": dict(kicker="Block A · Stammering · Free sample", title="Light touch on T and D",
   want='You want to say <b>“Today”</b>.<br>But it gets stuck: <b>“T… t… today”</b>, or no sound comes.',
   why="Why? The tongue <b>presses hard</b> behind the top teeth and the air stops.",
   wrong="HARD PRESS", right="LIGHT TOUCH",
   cap_wrong="Tongue pushes hard. Air is stuck. The word won't start.",
   cap_right="Tongue touches like a feather, then lets go. Air flows.",
   h_gauge="How hard should the touch be?", g_aim="Aim: 2", g_hard="Stuck: 9", g_scale="0 = no touch · 10 = very hard. Aim for a feather touch: about 2 out of 10.",
   steps=["Breathe in gently through your nose. Keep your shoulders down.", "Let a little air out first, like a soft <b>‘h’</b>.",
          "Touch the tongue tip behind the top teeth <b>like a feather</b>.", "Let go at once and slide into the vowel: <b>t-aaa</b>.",
          "Say the word slowly and smoothly: <b>“Taaa-day”</b>."], bub="Taaa-day",
   feel="Soft and easy. No push in the throat, jaw or chest.", time="5 minutes<br>3 times a day", rep="10 words<br>slowly, one by one",
   stop="You feel tight. Stop, breathe out, and start again softly.",
   ladder=[("Sound", "t… d… (feather touch)"), ("Syllables", "ta · te · ti · da · de · di"),
           ("Words", "today · time · team · ten · dinner · doctor"), ("Sentences", "Today is my interview. · I'd like to talk to the team.")]),
 "hi": dict(kicker="ब्लॉक A · हकलाहट · मुफ़्त नमूना", title="‘त’ और ‘द’ पर हल्का स्पर्श",
   want='आप <b>“तुम”</b> बोलना चाहते हैं।<br>लेकिन अटक जाता है: <b>“त… त… तुम”</b>, या आवाज़ ही नहीं निकलती।',
   why="क्यों? जीभ ऊपर के दाँतों के पीछे <b>ज़ोर से दबती</b> है और हवा रुक जाती है।",
   wrong="ज़ोर से दबाना", right="हल्का स्पर्श",
   cap_wrong="जीभ ज़ोर से दबती है। हवा अटक जाती है। शब्द शुरू नहीं होता।",
   cap_right="जीभ पंख की तरह छूती है, फिर छोड़ देती है। हवा बहती है।",
   h_gauge="स्पर्श कितना हल्का हो?", g_aim="लक्ष्य: 2", g_hard="अटकना: 9", g_scale="0 = बिल्कुल नहीं · 10 = बहुत ज़ोर से। पंख जैसा स्पर्श रखें: 10 में से लगभग 2।",
   steps=["नाक से धीरे से साँस लें। कंधे ढीले रखें।", "पहले थोड़ी हवा छोड़ें, जैसे हल्का <b>‘ह’</b>।",
          "जीभ की नोक से ऊपर के दाँतों के पीछे <b>पंख की तरह</b> छुएं।", "तुरंत छोड़ें और स्वर में जाएं: <b>त-आ-आ</b>।",
          "शब्द धीरे और आराम से बोलें: <b>“तु-उ-म”</b>।"], bub="तु-उ-म",
   feel="हल्का और आसान। गले, जबड़े या छाती में कोई ज़ोर नहीं।", time="5 मिनट<br>दिन में 3 बार", rep="10 शब्द<br>धीरे, एक-एक करके",
   stop="जब कसाव लगे। रुकें, साँस छोड़ें, फिर हल्के से शुरू करें।",
   ladder=[("आवाज़", "त… द… (पंख जैसा स्पर्श)"), ("अक्षर", "ता · ते · ती · दा · दे · दी"),
           ("शब्द", "तुम · तारा · तीन · दस · दिन · दोस्त"), ("वाक्य", "आज मेरा इंटरव्यू है। · मुझे टीम से बात करनी है।")]),
 "hn": dict(kicker="Block A · Stammering · Free sample", title="T aur D pe halka touch",
   want='Aap <b>“Today”</b> bolna chahte hain.<br>Par atak jaata hai: <b>“T… t… today”</b>, ya awaaz hi nahi nikalti.',
   why="Kyun? Jeebh upar ke daanton ke peeche <b>zor se dabti</b> hai aur hawa ruk jaati hai.",
   wrong="ZOR SE DABANA", right="HALKA TOUCH",
   cap_wrong="Jeebh zor se dabti hai. Hawa atak jaati hai. Word shuru nahi hota.",
   cap_right="Jeebh pankh ki tarah chhooti hai, phir chhod deti hai. Hawa behti hai.",
   h_gauge="Touch kitna halka ho?", g_aim="Target: 2", g_hard="Atakna: 9", g_scale="0 = bilkul nahi · 10 = bahut zor se. Pankh jaisa touch rakho: 10 mein se lagbhag 2.",
   steps=["Naak se dheere saans lo. Kandhe dheele rakho.", "Pehle thodi hawa chhodo, jaise halka <b>‘h’</b>.",
          "Jeebh ki nok se upar ke daanton ke peeche <b>pankh ki tarah</b> chhuo.", "Turant chhodo aur vowel mein jao: <b>t-aaa</b>.",
          "Word dheere aur smoothly bolo: <b>“Taaa-day”</b>."], bub="Taaa-day",
   feel="Halka aur easy. Gale, jaw ya chest mein koi zor nahi.", time="5 minute<br>din mein 3 baar", rep="10 words<br>dheere, ek-ek karke",
   stop="Jab tightness lage. Ruko, saans chhodo, phir halke se shuru karo.",
   ladder=[("Awaaz", "t… d… (pankh jaisa touch)"), ("Akshar", "ta · te · ti · da · de · di"),
           ("Shabd", "today · time · team · das · din · dost"), ("Vaakya", "Aaj mera interview hai. · I'd like to talk to the team.")]),
}
VOICE = {
 "en": dict(kicker="Block B · Voice · Free sample", title="A relaxed, natural pitch",
   want='You want a <b>calm, steady voice</b>.<br>But it comes out <b>high and thin</b>, or it cracks.',
   why="Why? The voice box sits <b>high and tight</b> in the throat.",
   wrong="HIGH & TIGHT", right="LOW & RELAXED",
   cap_wrong="Voice box pulled up. Throat squeezed. Thin, high sound.",
   cap_right="Voice box rests lower. Throat open. Fuller, steady sound.",
   l_box="Voice box", l_high="high", l_low="low",
   h_buzz="Where do you feel the buzz?", bw="Only in the throat, squeezed", br="On the lips and chest, easy",
   ent="⚕ If your voice is hoarse, rough or painful, please see an ENT doctor first.",
   steps=["Sit tall. Let your shoulders drop. Loosen your jaw.", "Yawn gently with your mouth closed. Feel the throat open.",
          "Hum <b>“mmm”</b> on a low, easy note. Feel the buzz on your lips.", "Glide from the hum into words: <b>“mmm-one, mmm-two”</b>.",
          "Count <b>1 to 10</b> in the same easy voice."], bub="mmm-one",
   feel="A gentle buzz on lips and chest. No squeeze in the throat.", time="5 minutes<br>3 times a day", rep="10 hums + count 1–10<br>3 rounds",
   stop="Pain, hoarseness or coughing. Rest; see a doctor if it continues.",
   ladder=[("Hum", "mmm (low and easy)"), ("Syllables", "mmm-ma · mmm-me · mmm-mo"),
           ("Words", "man · morning · money · name · one · nine"), ("Sentences", "My name is Rahul. · Good morning, sir.")]),
 "hi": dict(kicker="ब्लॉक B · आवाज़ · मुफ़्त नमूना", title="आरामदायक, सहज पिच",
   want='आप <b>शांत, स्थिर आवाज़</b> चाहते हैं।<br>लेकिन आवाज़ <b>पतली और ऊँची</b> निकलती है, या फट जाती है।',
   why="क्यों? गले में वॉइस बॉक्स <b>ऊपर खिंचा और कसा</b> रहता है।",
   wrong="ऊपर और कसा", right="नीचे और ढीला",
   cap_wrong="वॉइस बॉक्स ऊपर खिंचा। गला दबा हुआ। पतली, ऊँची आवाज़।",
   cap_right="वॉइस बॉक्स थोड़ा नीचे टिका। गला खुला। भरी हुई, स्थिर आवाज़।",
   l_box="वॉइस बॉक्स", l_high="ऊपर", l_low="नीचे",
   h_buzz="कंपन कहाँ महसूस होता है?", bw="सिर्फ़ गले में, दबा हुआ", br="होंठों और छाती पर, आसानी से",
   ent="⚕ अगर आवाज़ बैठी हुई, खुरदरी है या दर्द होता है, तो पहले ENT डॉक्टर को दिखाएं।",
   steps=["सीधे बैठें। कंधे ढीले छोड़ें। जबड़ा ढीला रखें।", "मुँह बंद रखकर हल्की जम्हाई लें। गला खुलता महसूस करें।",
          "धीमे, आसान सुर में <b>“म्म्म”</b> गुनगुनाएं। होंठों पर कंपन महसूस करें।", "गुनगुनाहट से शब्दों में जाएं: <b>“म्म्म-एक, म्म्म-दो”</b>।",
          "उसी आसान आवाज़ में <b>1 से 10</b> तक गिनें।"], bub="म्म्म-एक",
   feel="होंठों और छाती पर हल्का कंपन। गले में कोई दबाव नहीं।", time="5 मिनट<br>दिन में 3 बार", rep="10 बार गुनगुनाना + 1–10 गिनती<br>3 राउंड",
   stop="दर्द, आवाज़ बैठना या खाँसी। आराम करें; बना रहे तो डॉक्टर को दिखाएं।",
   ladder=[("गुनगुनाना", "म्म्म (धीमा और आसान)"), ("अक्षर", "म्म्म-मा · म्म्म-मे · म्म्म-मो"),
           ("शब्द", "माँ · मन · नाम · नौ · मेरा · मैं"), ("वाक्य", "मेरा नाम राहुल है। · नमस्ते सर।")]),
 "hn": dict(kicker="Block B · Voice · Free sample", title="Relaxed, natural pitch",
   want='Aap <b>calm, steady voice</b> chahte hain.<br>Par voice <b>patli aur oonchi</b> nikalti hai, ya crack hoti hai.',
   why="Kyun? Gale mein voice box <b>upar khincha aur tight</b> rehta hai.",
   wrong="UPAR & TIGHT", right="NEECHE & RELAXED",
   cap_wrong="Voice box upar khincha. Gala daba hua. Patli, oonchi awaaz.",
   cap_right="Voice box thoda neeche. Gala khula. Bhari, steady awaaz.",
   l_box="Voice box", l_high="upar", l_low="neeche",
   h_buzz="Vibration kahan feel hoti hai?", bw="Sirf gale mein, dabi hui", br="Hothon aur chest pe, aaram se",
   ent="⚕ Agar voice baithi hui, rough hai ya dard hota hai, toh pehle ENT doctor ko dikhao.",
   steps=["Seedhe baitho. Kandhe dheele chhodo. Jaw dheela rakho.", "Muh band rakhke halki jamhai lo. Gala khulta feel karo.",
          "Neeche, easy sur mein <b>“mmm”</b> hum karo. Hothon pe vibration feel karo.", "Hum se words mein jao: <b>“mmm-one, mmm-two”</b>.",
          "Usi easy voice mein <b>1 se 10</b> tak gino."], bub="mmm-one",
   feel="Hothon aur chest pe halki vibration. Gale mein koi squeeze nahi.", time="5 minute<br>din mein 3 baar", rep="10 hum + 1–10 counting<br>3 rounds",
   stop="Dard, voice baithna ya khaansi. Rest karo; continue ho toh doctor ko dikhao.",
   ladder=[("Hum", "mmm (neeche aur easy)"), ("Akshar", "mmm-ma · mmm-me · mmm-mo"),
           ("Shabd", "maa · man · naam · nau · mera · main"), ("Vaakya", "Mera naam Rahul hai. · Good morning, sir.")]),
}


def full(d, L):
    t = {k: T[L][k] for k in COMMON_KEYS}
    t.update(d[L])
    return t


def do_page(t, pics):
    steps = "".join(f'<div class="step"><div class="num">{i+1}</div><div class="spic">{p}</div><div class="stxt">{s}</div></div>'
                    for i, (s, p) in enumerate(zip(t["steps"], pics)))
    lad = "".join(f'<div class="rung" style="margin-left:{i*5}mm"><span class="rn">{i+1}</span><b>{a}</b> {b}</div>' for i, (a, b) in enumerate(t["ladder"]))
    rows = "".join(f'<tr><td>{t["tday"]} {d}</td><td></td><td></td><td></td></tr>' for d in range(1, 8))
    return f'''<h2 class="first">{t["h_steps"]}</h2><div class="steps">{steps}</div>
<div class="facts"><div><b>💭 {t["h_feel"]}</b>{t["feel"]}</div><div><b>⏱ {t["h_time"]}</b>{t["time"]}</div>
<div><b>🔁 {t["h_rep"]}</b>{t["rep"]}</div><div class="stop"><b>✋ {t["h_stop"]}</b>{t["stop"]}</div></div>
<div class="two"><div><h2>{t["h_ladder"]}</h2>{lad}</div>
<div><h2>{t["h_track"]}</h2><table class="trk"><tr><th></th>{"".join(f"<th>{c}</th>" for c in t["tcols"])}</tr>{rows}</table></div></div>'''


def head(t):
    return f'<div class="kicker">{t["kicker"]}</div><h1>{t["title"]}</h1><div class="want">{t["want"]}<div class="why">{t["why"]}</div></div>'


def pair(t, wrong, right):
    return (f'<div class="pair"><div class="pic bad"><div class="badge" style="background:{RED}">✗ {t["wrong"]}</div>{wrong}<p>{t["cap_wrong"]}</p></div>'
            f'<div class="pic good"><div class="badge" style="background:{GREEN}">✓ {t["right"]}</div>{right}<p>{t["cap_right"]}</p></div></div>')


def stam_pages(L):
    t = full(STAM, L)
    hard = side(tip=(78, 99), dorsum=114, ring=(78, 100, 12, RED),
                labels=((80, 104, 120, 190, t["l_tip"], "start"), (57, 100, 80, 40, t["l_teeth"], "start")))
    hard = hard.replace("</svg>", f'<path d="M92,86 l6,-8 l6,8 l6,-8" fill="none" stroke="{RED}" stroke-width="3"/><text x="140" y="70" font-size="22" font-weight="800" fill="{RED}">✋ ✗</text></svg>')
    light = side(tip=(76, 106), dorsum=120, air=True, ring=(78, 103, 11, GREEN),
                 labels=((76, 108, 120, 190, t["l_tip"], "start"), (57, 100, 80, 40, t["l_teeth"], "start"), (14, 126, 14, 152, t["l_air"], "start")))
    p1 = head(t) + f'<h2>{t["h_look"]}</h2>' + pair(t, hard, light) + f'<h2>{t["h_gauge"]}</h2><div class="gauge">{gauge(t)}</div>'
    zoom = "0 60 170 110"
    pics = [lungs(), side(tip=(70, 118), dorsum=124, vb=zoom, air=True), side(tip=(76, 106), dorsum=120, vb=zoom, ring=(78, 103, 11, GREEN)),
            side(tip=(70, 122), dorsum=126, open_=8, vb=zoom, air=True), bubble(t["bub"])]
    return [p1, do_page(t, pics)]


def voice_pages(L):
    t = full(VOICE, L)
    p1 = (head(t) + f'<h2>{t["h_look"]}</h2>' + pair(t, throat(True, t), throat(False, t))
          + f'<h2>{t["h_buzz"]}</h2><div class="pair small v"><div class="pic bad"><div class="badge" style="background:{RED}">✗</div>{torso("throat")}<p>{t["bw"]}</p></div>'
          f'<div class="pic good"><div class="badge" style="background:{GREEN}">✓</div>{torso("chest")}<p>{t["br"]}</p></div></div>'
          f'<div class="ent">{t["ent"]}</div>')
    pics = [torso("none", arrows=True), throat(False, small=True, waves=False, wide=True), throat(False, small=True),
            bubble(t["bub"], GREEN), bubble("1 · 2 · 3 … 10", GREEN)]
    return [p1, do_page(t, pics)]


def clear_pages(L):
    return [g["page_understand"](L), g["page_do"](L)]


EXTRA = f"""
.langtag.sm {{ background:{GREEN}; color:#fff; font-size:10pt; margin-right:2mm; }}
.gauge {{ background:#fff; border:2px solid {BLUE}; border-radius:14px; padding:3mm 4mm; }}
.gauge svg {{ width:100%; display:block; }}
.ent {{ margin-top:3mm; background:#fff7e6; border:2px solid {AMBER}; border-radius:12px; padding:3mm 4mm; font-size:12.5pt; font-weight:600; }}
.pair.small .pic svg {{ width:62%; }}
.pair.small.v .pic svg {{ width:44%; }}
.pair .pic svg {{ max-height:74mm; }}
"""

OUT.mkdir(exist_ok=True)
BUILD = {"stam": stam_pages, "voice": voice_pages, "clear": clear_pages}
jobs = []
for topic, fn in BUILD.items():
    for L, code in (("en", "en"), ("hi", "hi"), ("hn", "hl")):
        pages = fn(L)
        body = "".join(shell(L, p, i + 1) for i, p in enumerate(pages))
        name = f"{topic}-{code}"
        h = OUT / f"{name}.html"
        h.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Vocalzz handbook free sample</title><style>{CSS}{EXTRA}</style></head><body>{body}</body></html>", encoding="utf-8")
        jobs.append((str(h), str(OUT / f"{name}.pdf")))
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const [h,o] of %s){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true})}await b.close()})();" % repr(jobs).replace("(", "[").replace(")", "]")
subprocess.run(["node", "-e", js], check=True, cwd="/tmp")
for h, _ in jobs:
    pathlib.Path(h).unlink()
print("done", len(jobs))
