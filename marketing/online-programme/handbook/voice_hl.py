"""Voice Handbook + Practice Book, Hinglish edition (Roman Hindi + English), version 1 (15 Dec 2026).
Text only; pictures are in voice_pics.py. Translated from voice_en.py.
Dr. Tanu must check before any client gets it.
"""


def act(**k):
    return k


WEEKS = [
 dict(n=1, title="Apni awaaz ko samjho", info=True,
  goal="Samjho ki awaaz kaise banti hai, <b>apni</b> awaaz ka pattern notice karo, aur pakka karo ki kisi <b>ENT doctor</b> ne aapka gala check kiya hai.",
  why="Voice exercises tabhi safe aur useful hain jab pata ho ki gale ke andar kya ho raha hai. Is hafte aap <b>seekho, suno aur check karwao</b>. Exercises agle hafte se.",
  plan=[("Day 1", "Awaaz kaise banti hai aur voice problems wale pages padho", "15"),
        ("Day 2", "1 minute padhte hue aur 1 minute baat karte hue record karo. Ek baar suno", "10"),
        ("Day 3", "Practice Book (start page) mein apna voice self-check bharo", "10"),
        ("Day 4", "1B padho. ENT check nahi hua hai toh book karo", "10"),
        ("Day 5", "Notice karo awaaz kab sabse kharab hoti hai: time, jagah, log", "10"),
        ("Day 6", "Speech Lab mein Voice meters ek baar try karo. Apni usual pitch likho", "10"),
        ("Day 7", "Practice Book Week 1 check + therapist ko photo", "10")],
  ready=["Mujhe awaaz ke 3 parts pata hain: saans, voice box, muh", "Mere paas 1 minute ki recordings aur self-check hai",
         "Mera ENT check ho gaya hai, ya book ho gaya hai"],
  acts=[act(code="1A", title="Voice detective bano",
    want='Aap interviews aur calls mein <b>saaf, steady awaaz</b> chahte ho.<br>Par abhi pata nahi ki awaaz <b>kab aur kaise</b> bigadti hai.',
    why="Pehle notice kyun? Jab aap apna pattern jaante ho (bahut high, bahut soft, bhaari, thaki), toh aap aur therapist sahi exercises chun paate ho.",
    wrong="IGNORE KARO, ZOR LAGAO", right="SUNO AUR NOTICE KARO",
    cap_wrong="Aap zor se awaaz nikaalte ho aur ummeed karte ho ki chal jayegi. Kuch nahi seekhte.",
    cap_right="Aap coach ki tarah shaanti se sunte ho aur jo sunte-feel karte ho, likhte ho.",
    extra='<h2>Kis cheez par dhyaan do</h2><table class="info"><tr><th>Dhyaan do</th><th>Kaisi lag sakti hai</th></tr>'
          '<tr><td><b>Pitch</b></td><td>Jitni chahiye usse high ya low; achaanak upar jaana ya phatna</td></tr>'
          '<tr><td><b>Quality</b></td><td>Bhaari, khurdari, hawa wali, zor wali ya dabi hui</td></tr>'
          '<tr><td><b>Loudness</b></td><td>Itni soft ki sunayi na de, ya zaroorat se zyada loud</td></tr>'
          '<tr><td><b>Stamina</b></td><td>Subah theek, shaam tak thaki ya dukhti</td></tr>'
          '<tr><td><b>Feel</b></td><td>Gardan tight, gale mein gaanth jaisa lagna, baar-baar gala saaf karna</td></tr></table>',
    steps=["Koi news article padhte hue apni <b>1 minute</b> recording karo.",
           "Apne din ke baare mein baat karte hue <b>1 minute</b> record karo.",
           "Ek baar suno. Tick karo: <b>pitch, quality, loudness, stamina</b>.",
           "Notice karo <b>zor</b> kahan lagta hai: gardan, jabda, gala, chhaati.",
           "Apni <b>3 sabse mushkil speaking situations</b> Practice Book mein likho."],
    feel="Apni awaaz sunna ajeeb lag sakta hai. Normal hai. Bas describe karo, judge mat karo.",
    time="10 minute<br>din mein ek baar", rep="Roz 1 chhoti<br>recording",
    stop="Dard ho ya awaaz chali jaaye. Aaram karo aur therapist ko batao.",
    ladder=[("Akele", "recording suno"), ("Akele", "padhte waqt notice karo"), ("Family", "ek baatcheet mein"), ("Bahar", "ek real baatcheet mein")],
    mistakes=[("“Meri awaaz bahut kharab hai.”", "Describe karo: “Shaam tak bhaari aur thaki.”"),
              ("Videos dekh ke exercises shuru karna", "ENT check aur agle hafte ke steps ka wait karo")],
    challenge="Aaj ek real baatcheet mein apni awaaz notice karo. Ek word mein likho kaisi thi."),
   act(code="1B", title="Pehle ENT doctor se check",
    want='Aap <b>turant</b> voice exercises shuru karna chahte ho.<br>Par bhaari ya badli awaaz ka kabhi-kabhi <b>medical reason</b> hota hai jo exercise theek nahi kar sakti.',
    why="Doctor kyun? ENT (kaan, naak, gala) doctor chhote camera se aapke vocal folds dekh sakte hain. Guidelines kehti hain ki jo awaaz lagbhag <b>4 hafte</b> tak bhaari rahe, uska check hona chahiye, aur warning signs hon toh jaldi.",
    wrong="ANDAAZA LAGAO, WAIT KARO", right="CHECK KARWAO",
    cap_wrong="Aap reason ka andaaza lagaate ho, gharelu nuskhe try karte ho, aur mahino wait karte ho.",
    cap_right="ENT doctor vocal folds check karte hain. Phir therapy safe tareeke se plan hoti hai.",
    extra='<h2>Inmein se kuch bhi ho toh jaldi doctor ko dikhao</h2><div class="note warn">• <b>4 hafte ya zyada</b> se bhaari awaaz &nbsp;• Bolte ya nigalte waqt dard &nbsp;• Khaansi mein khoon &nbsp;• Saans lene mein dikkat ya awaaz wali saans &nbsp;• Gardan mein gaanth &nbsp;• Smoking ke saath awaaz mein badlaav &nbsp;• Surgery ya chot ke baad awaaz jaana</div>'
          '<p class="sm2">Inmein se kuch bhi ho, toh is book ki exercises se <b>pehle</b> doctor ko dikhao. Aapke therapist ENT doctor suggest kar sakte hain.</p>',
    steps=["Gino ki awaaz kab se aisi hai. <b>4 hafte ya zyada</b>? Check zaroori hai.",
           "<b>Warning signs</b> wali list dekho. Koi hai? Jaldi doctor ko dikhao.",
           "<b>ENT check</b> book karo (vocal folds ka chhote camera se check common hai).",
           "Doctor ne jo kaha, woh <b>Practice Book</b> mein likho.",
           "Report therapist ko bhejo. Woh kahein tab Week 2 shuru karo."],
    feel="Check se pehle tension hona normal hai. Zyada-tar voice problems mein madad ho sakti hai.",
    time="Ek visit", rep="Ek baar, phir doctor ke kehne par",
    stop="Agar doctor aaram ya wait ke liye kahein, toh exercises kabhi shuru mat karo.",
    ladder=[("Notice", "problem kitne din se hai"), ("Check", "warning signs"), ("Book", "ENT visit"), ("Share", "report therapist ko")],
    mistakes=[("“Bas cold hai, theek ho jayega.”", "Cold 2–3 hafte mein theek hota hai. Usse zyada ho toh check."),
              ("Awaaz ke liye koi bhi dawai le lena", "Kuch bhi lene se pehle doctor se pucho")],
    challenge="Apne ENT check ki date (ya book karne ki date) Practice Book mein likho.")]),

 dict(n=2, title="Awaaz ki care: basics",
  goal="Vocal folds ko best condition do: <b>bharpoor paani</b>, sookhapan ho toh <b>bhaap (steam)</b>, aur awaaz par zor daalne wali aadatein kam.",
  why="Vocal folds nam aur aaram mein hon toh best kaam karti hain. Research ke hisaab se voice care ki advice exercises ke <b>saath</b> sabse achha kaam karti hai, isliye yeh hafta aage ki har cheez ki neenv hai.",
  plan=[("Day 1", "2A padho. Paani ki bottle saath rakhne ki aadat shuru karo", "10"),
        ("Day 2", "10 minute steam lo. Paani ke glass gino", "15"),
        ("Day 3", "2B padho. Practice Book mein apni zor wali aadatein tick karo", "10"),
        ("Day 4", "Poora din gala saaf karne ki jagah ghoont aur nigalna", "10"),
        ("Day 5", "Zyada bolne wale din 5 minute ke 3 break lo", "10"),
        ("Day 6", "Aaj shor ke upar chillana nahi: paas jao", "10"),
        ("Day 7", "Practice Book Week 2 check + therapist ko photo", "10")],
  ready=["Main din bhar thoda-thoda paani peeta/peeti hoon", "Mujhe apni 2–3 main zor wali aadatein pata hain",
         "Gala saaf karne ki jagah main ghoont lekar nigalta/nigalti hoon"],
  acts=[act(code="2A", title="Vocal folds ke liye paani aur steam",
    want='Aap chahte ho awaaz <b>smooth</b> lage, sookhi aur khurdari nahi.<br>Par aap paani kam peete ho aur sookhe, dhool wale ya AC rooms mein bahut bolte ho.',
    why="Kyun? Vocal folds ek second mein saikdon baar vibrate karti hain. Nami ki ek patli layer unhe aasaani se chalne deti hai. Sookhi folds ko zyada zor lagta hai.",
    wrong="SOOKHI FOLDS", right="BHARPOOR PAANI",
    cap_wrong="Kam paani, lambi baatcheet, sookhi hawa. Awaaz khurdari aur thaki ho jaati hai.",
    cap_right="Din bhar paani ke ghoont aur sookhapan ho toh steam. Bolne mein kam zor.",
    steps=["Paas mein <b>paani ki bottle</b> rakho. Din bhar chhote ghoont lo.",
           "Sookhe dino mein garam (ubalte nahi) paani ke bartan se <b>steam</b> lo, muh aur naak se.",
           "Lagbhag <b>10 minute</b> steam lo, jab awaaz sookhi lage toh din mein ek-do baar.",
           "Lambi baatcheet se pehle aur uske dauraan, <b>har 15–20 minute ek ghoont</b>.",
           "Paani aur steam <b>Practice Book</b> mein likho."],
    feel="Gala kam khurdara lagta hai. Bolna thoda aasaan lagta hai.",
    time="Din bhar<br>+ 10 min steam", rep="Baar-baar chhote ghoont",
    stop="Steam bahut garam lage ya koi bimaari hai jismein paani limited hai. Doctor se pucho.",
    ladder=[("Ghar", "desk par bottle"), ("College / office", "class ya call ke beech ghoont"), ("Lamba din", "shaam ko steam"), ("Bada din", "baat se pehle aur dauraan ghoont")],
    mistakes=[("Chehre ke paas bahut garam steam", "Gungun-i steam, safe doori par"),
              ("Paani ki jagah bahut chai ya coffee", "Paani alag se gino")],
    challenge="Subah bottle bharo aur shaam tak khatam karo."),
   act(code="2B", title="Awaaz bachaane wali aadatein",
    want='Aap chahte ho awaaz <b>poora din chale</b>.<br>Par shaam tak woh thaki, khurdari ya gayab ho jaati hai.',
    why="Kyun? Chillana, zor se phusphusana, baar-baar gala saaf karna aur bina break lambi baatcheet, in sab se vocal folds zor se takraati ya ragadti hain.",
    wrong="ZOR WALI AADATEIN", right="AWAAZ BACHAANE WALI AADATEIN",
    cap_wrong="Shor ke upar chillana, zor se gala saaf karna, ghanton bina break bolna.",
    cap_right="Chillane ki jagah paas jaana, gala saaf karne ki jagah ghoont, chhote break.",
    extra='<h2>Aadat badlo</h2><table class="info"><tr><th>Iski jagah…</th><th>Yeh try karo…</th></tr>'
          '<tr><td>Zor se gala saaf karna</td><td>Paani ka ghoont aur nigalna, ya halka gungunana</td></tr>'
          '<tr><td>Room ke paar ya shor ke upar chillana</td><td>Paas jao, haath hilao, mic ya whistle use karo</td></tr>'
          '<tr><td>Bhaari awaaz mein zor se phusphusana</td><td>Soft, aasaan awaaz, ya awaaz ko aaram</td></tr>'
          '<tr><td>Ghanton lagaataar bolna</td><td>Har ghante 5 minute ka chup break</td></tr>'
          '<tr><td>Cold mein bahut bolna</td><td>Kuch din kam bolo</td></tr></table>',
    steps=["Jab bhi gala saaf karne ka mann ho: <b>ghoont lo aur nigalo</b>.",
           "<b>Comfortable</b> loudness mein bolo. Chillane ki jagah paas jao.",
           "Zyada bolne wale din har ghante <b>5 minute ka chup break</b>.",
           "Group se baat karte ho toh <b>mic</b> ke baare mein pucho.",
           "<b>Practice Book</b> mein apni aadatein tick karo. Ek baar mein ek par kaam karo."],
    feel="Din ke end mein awaaz kam thaki lagti hai.",
    time="Poora din<br>(aadatein)", rep="Jab bhi dhyaan aaye",
    stop="2 hafte achhi aadaton ke baad bhi awaaz bhaari hai. Therapist ko batao.",
    ladder=[("Ghar", "rooms ke beech chillana nahi"), ("Dost", "chillane ki jagah paas jao"), ("College / office", "voice breaks"), ("Events", "group ke liye mic")],
    mistakes=[("Awaaz “bachaane” ke liye zor se phusphusana", "Soft, aasaan awaaz use karo"),
              ("Ek saath saari aadatein badalna", "Har hafte ek aadat chuno")],
    challenge="Aaj gino kitni baar gala saaf kiya. Har baar ki jagah ek ghoont lo.")]),

 dict(n=3, title="Relaxed body, shaant saans",
  goal="<b>Relaxed body</b> (gardan, jabda, kandhe) aur <b>shaant, neeche ki saans</b> ke saath bolo jo awaaz ko support de.",
  why="Tight gardan aur jabda voice box ko dabaate hain, aur chhoti, upar ki saanson se awaaz khatam ho jaati hai. Badi saans ki zaroorat nahi: bas relaxed body aur aasaan, steady saans.",
  plan=[("Day 1", "3A padho. Posture check aur gardan release, 3 minute", "10"),
        ("Day 2", "Speaking practice se pehle jabda aur kandhe release", "10"),
        ("Day 3", "3B padho. Let kar neeche ki saans, 5 minute", "10"),
        ("Day 4", "Baith kar neeche ki saans, phir ek saans mein 1–5 ginti", "15"),
        ("Day 5", "Ek aasaan saans mein 1–10, end mein bina squeeze", "15"),
        ("Day 6", "Ek real call se pehle release + saans", "10"),
        ("Day 7", "Practice Book Week 3 check + therapist ko photo", "10")],
  ready=["Main 1 minute mein gardan, jabda aur kandhe relax kar sakta/sakti hoon", "Main ek aasaan saans mein 1–10 gin sakta/sakti hoon",
         "Awaaz khatam hone se pehle main ruk kar saans leta/leti hoon"],
  acts=[act(code="3A", title="Gardan, jabda aur kandhe relax karo",
    want='Aap chahte ho awaaz <b>aasaani</b> se nikle.<br>Par gardan tight hai, jabda bhincha hai aur kandhe upar hain.',
    why="Kyun? Voice box gardan mein hota hai. Uske aas-paas ki muscles tight hon toh awaaz dab jaati hai, high ya zor wali ho jaati hai.",
    wrong="TIGHT AUR JHUKA", right="SEEDHA AUR LOOSE",
    cap_wrong="Sir aage, kandhe upar, jabda tight. Awaaz dabi hui.",
    cap_right="Sir balanced, kandhe neeche, jabda loose. Awaaz khul ke nikalti hai.",
    steps=["<b>Seedhe</b> baitho ya khade ho: pair zameen par, sir balanced, thodi seedhi.",
           "<b>Kandhon</b> ko dheere se peeche aur neeche ghumao, 5 baar. Sir dheere-dheere left-right karo.",
           "<b>Jabda</b> loose chhodo. Aalsi, khule muh se <b>ubaasi (yawn)</b> lo aur soft aah bharo.",
           "Halka <b>“mmm”</b> gungunao. Hothon par buzz feel karo, gale mein squeeze nahi.",
           "Har practice aur zaroori call se pehle yeh <b>3 minute</b> karo."],
    feel="Loose, halka aur aasaan. Jaise achhi stretching ke baad.",
    time="3 minute<br>din mein 2–3 baar", rep="Har movement 5 baar",
    stop="Kisi movement se gardan mein dard. Usse chhota karo ya chhod do.",
    ladder=[("Let kar", "peeth ke bal release"), ("Baith kar", "desk par"), ("Khade ho kar", "bolne se pehle"), ("Real life", "call se pehle")],
    mistakes=[("Sir bahut peeche karna", "Chhote, dheeme, comfortable movements"),
              ("Thodi upar utha kar rakhna", "Thodi seedhi rakho")],
    challenge="Aaj ek zaroori baatcheet se pehle 3 minute ka release karo."),
   act(code="3B", title="Awaaz ke liye shaant, neeche ki saans",
    want='Aap chahte ho sentence <b>bina hawa khatam hue</b> poora ho.<br>Par aap jaldi-jaldi upar ki saans lete ho aur aakhri words daba kar nikaalte ho.',
    why="Kyun? Chhaati mein upar saans lene se gardan aur kandhe kaam karte hain. Shaant, neeche ki saans awaaz ko hawa ka steady flow deti hai. <b>Normal</b> saans kaafi hai; badi saans se tension badhti hai.",
    wrong="HIGH, TIGHT SAANS", right="SHAANT, NEECHE KI SAANS",
    cap_wrong="Kandhe uthte hain, chhaati phoolti hai. Awaaz khatam hoti hai aur dabti hai.",
    cap_right="Pet aur neeche ki pasliyan dheere se chalti hain. Kandhe steady rehte hain.",
    steps=["Ek haath <b>pet</b> par rakho. Naak se saans lo. Pet thoda bahar aata feel karo.",
           "Loose hothon se dheere saans chhodo, jaise soup par phoonk maar rahe ho. Pet andar jaata hai.",
           "Agli baar saans chhodte hue halka <b>“mmm”</b> gungunao, jab tak apne aap khatam na ho.",
           "Saans lo, phir ek aasaan saans mein <b>1 se 5</b> gino.",
           "<b>1 se 10</b> tak badho. Squeeze lagne se <b>pehle</b> ruk kar phir saans lo."],
    feel="Shaant aur steady. Kandhe nahi hilte. Haanfna nahi.",
    time="5 minute<br>din mein do baar", rep="5 dheemi saans<br>+ 5 baar ginti",
    stop="Chakkar aaye. Normal saans lo aur aaram karo.",
    ladder=[("Let kar", "pet par haath"), ("Baith kar", "1–5 ginti"), ("Khade ho kar", "1–10 ginti"), ("Baatcheet", "chhote phrases, beech mein saans")],
    mistakes=[("Bolne se pehle bahut badi saans", "Normal saans kaafi hai"),
              ("Hawa khatam hone tak bolte rehna", "Pehle ruko aur saans lo")],
    challenge="Aaj ek baatcheet mein sentences ke beech chhota ruk kar saans lo.")]),

 dict(n=4, title="Straw aur humming exercises",
  goal="<b>Straw phonation</b> aur <b>humming / lip trills</b> se awaaz ko aasaan, balanced aur kam zor wali banao.",
  why="Patli straw ya band hothon se awaaz nikaalna <b>semi-occluded vocal tract</b> exercise kehlata hai. Studies dikhati hain ki isse exercise ke dauraan vocal folds par zor kam hota hai aur bahut logon ko aasaan awaaz milti hai. Yeh zyada-tar logon ke liye gentle aur safe hai.",
  plan=[("Day 1", "4A padho. Straw mein ek note par hum, 5 × 5 second", "10"),
        ("Day 2", "Straw mein upar-neeche glide (siren), 5 baar", "10"),
        ("Day 3", "Paani mein straw: humming ke saath halke bulbule", "10"),
        ("Day 4", "4B padho. Lip trills aur humming, 5 minute", "10"),
        ("Day 5", "Hum karo phir kholo: “mmm-ma, mmm-me, mmm-my”", "10"),
        ("Day 6", "Zyada bolne wale din se pehle straw warm-up", "10"),
        ("Day 7", "Practice Book Week 4 check + therapist ko photo", "10")],
  ready=["Main gale par zor daale bina straw mein hum kar sakta/sakti hoon", "Main straw mein smooth upar-neeche glide kar sakta/sakti hoon",
         "Warm-up ke baad meri awaaz aasaan lagti hai"],
  acts=[act(code="4A", title="Straw phonation",
    want='Aap chahte ho awaaz <b>bina zor lagaye</b> nikle.<br>Par bolte waqt woh dabi aur thaki lagti hai.',
    why="Straw kyun help karti hai? Patli straw muh mein halka back-pressure banaati hai. Isse vocal folds <b>kam takraav</b> aur kam zor se vibrate karti hain.",
    wrong="ZOR WALI AWAAZ", right="STRAW WALI AWAAZ",
    cap_wrong="Awaaz gale se dhakeli jaati hai. Voice box upar uthta aur tight hota hai.",
    cap_right="Aap straw mein hum karte ho. Buzz aasaan hai aur gala loose.",
    steps=["Ek normal <b>straw</b> lo. Hoth uske chaaron taraf halke se band karo.",
           "Straw mein comfortable note par <b>“ooo”</b> hum karo, 5 second. Hawa straw se bahar jaati hai.",
           "Dheema <b>siren</b> karo: neeche se upar aur wapas neeche, smooth.",
           "Next level: straw <b>paani ke glass mein 2–5 cm</b> daalo aur halke bulbulon ke saath hum karo.",
           "Straw hata kar usi aasaan feel se <b>“ooo-one, ooo-two”</b> bolo."],
    feel="Hothon aur chehre mein halka buzz. Gale mein koi dhakka ya squeeze nahi. Gaal thode phool sakte hain.",
    time="5 minute<br>din mein 2–3 baar", rep="5 hum + 5 glide",
    stop="Chakkar, dard, ya awaaz aur khurdari ho. Ruko aur therapist ko batao.",
    ladder=[("Hum", "ek comfortable note"), ("Glide", "neeche → upar → neeche"), ("Paani", "halke bulbule"), ("Words", "straw, phir wahi aasaan words")],
    mistakes=[("Zor se phoonkna, bade bulbule", "Halka flow, chhote steady bulbule"),
              ("Hothon se straw kas ke pakadna", "Soft hoth, bas band")],
    challenge="Aaj pehli call ya class se pehle 2 minute straw warm-up karo."),
   act(code="4B", title="Lip trills aur humming",
    want='Aap <b>garam, aasaan</b> awaaz chahte ho.<br>Par woh gale mein atki lagti hai.',
    why="Kyun? Lip trill (“brrr”, motorbike jaisa) aur humming mein hoth aadhe band rehte hain, straw jaise. Awaaz ko bina gale ke zor ke aasaan buzz milta hai.",
    wrong="GALE KI AWAAZ", right="AASAAN BUZZ",
    cap_wrong="Awaaz tight gale se banti hai. Bhaari aur thakaane wali lagti hai.",
    cap_right="Hoth free hokar vibrate karte hain. Awaaz halki aur aage ki taraf lagti hai.",
    steps=["Hoth loose band karo aur comfortable note par <b>“mmm”</b> hum karo.",
           "<b>Lip trill</b> karo: loose hothon se phoonko (“brrr”) aur awaaz jodo. Mushkil ho toh ungliyon se gaal halka dabao.",
           "Trill ya hum ko dheere-dheere <b>upar-neeche</b> le jao, halke siren jaise.",
           "Hum karo, phir vowel mein kholo: <b>“mmm-ma, mmm-me, mmm-my”</b>.",
           "<b>5 minute</b> karo, phir usi aasaan feel se kuch sentences bolo."],
    feel="Hothon mein gudgudi, chehre mein buzz. Gala shaant lagta hai.",
    time="5 minute<br>din mein do baar", rep="10 hum + 5 trill + 5 glide",
    stop="Sir halka lage ya gale mein dard ho. Aaram karo.",
    ladder=[("Hum", "ek note par mmm"), ("Trill", "awaaz ke saath brrr"), ("Glide", "upar-neeche"), ("Kholo", "mmm-ma, mmm-my")],
    mistakes=[("Hoth kas ke dabaana", "Hoth loose aur relaxed"),
              ("Bahut loud hum", "Soft aur comfortable")],
    challenge="Meeting ya class mein bolne se pehle 1 minute halka hum karo.")]),

 dict(n=5, title="Aage ka buzz dhoondho",
  goal="<b>Resonant voice</b> dhoondho: saaf, aasaan awaaz jo <b>hothon aur chehre ke aage buzz</b> jaisi lage, gale mein zor jaisi nahi.",
  why="Resonant voice therapy voice therapy ka ek common tareeka hai. Baat simple hai: sabse efficient awaaz gale mein aasaan aur aage buzz wali lagti hai. Aap isse humming se real words tak banaoge.",
  plan=[("Day 1", "5A padho. Buzz dhoondhne ke liye “mm-hmm” (haan), 10 baar", "10"),
        ("Day 2", "Hum se vowel: buzz aage rakhte hue “mmm-ah”", "10"),
        ("Day 3", "Khud ko record karo: buzz vs gale ki awaaz. Fark suno", "15"),
        ("Day 4", "5B padho. Buzz ke saath M-words aur phrases", "15"),
        ("Day 5", "Bahut saare M aur N wale chhote sentences", "15"),
        ("Day 6", "Buzz ke saath 3 logon ko “Good morning” bolo", "10"),
        ("Day 7", "Practice Book Week 5 check + therapist ko photo", "10")],
  ready=["“mm-hmm” par mujhe hothon par buzz feel hota hai", "Main buzz ke saath M-phrases bol sakta/sakti hoon",
         "Mujhe buzz wali aur gale wali awaaz mein fark sunayi deta hai"],
  acts=[act(code="5A", title="Apna buzz dhoondho",
    want='Aap aisi awaaz chahte ho jo <b>saaf bhi ho aur aasaan bhi</b>.<br>Par saaf bolne ki koshish mein aap gale se dabaate ho.',
    why="Kyun? Chehre ke aage buzz karne wali awaaz muh ko speaker box ki tarah use karti hai, isliye vocal folds ko zyada mehnat nahi karni padti.",
    wrong="DABI HUI", right="AAGE KA BUZZ",
    cap_wrong="Zor gale mein feel hota hai. Awaaz tight ya khurdari.",
    cap_right="Buzz hothon aur naak par feel hota hai. Gala aasaan lagta hai.",
    steps=["Band hothon se halka hum karo. Hoth chhuo: <b>buzz</b> feel karo.",
           "<b>“mm-hmm”</b> bolo jaise kisi se agree kar rahe ho (“haan”). Aasaan aur relaxed.",
           "Hum thoda loud karo, buzz hothon mein rakho, gale mein <b>nahi</b>.",
           "Hum ko vowel mein kholo: <b>“mmm-ah”</b>. Buzz chalta rahe.",
           "“mmm-ah” 5 baar <b>record</b> karo. Jo sabse aasaan lage, wahi rakho."],
    feel="Hothon aur naak par buzz ya jhanjhanahat. Gala khula aur shaant.",
    time="5–10 minute<br>din mein do baar", rep="10 “mm-hmm”<br>+ 10 “mmm-ah”",
    stop="Buzz gale mein tightness jaisa lage. Soft karo, ya straw par wapas jao.",
    ladder=[("Hum", "mmm"), ("Agree", "mm-hmm"), ("Kholo", "mmm-ah, mmm-ee"), ("Ginti", "mmm-ek, mmm-do")],
    mistakes=[("Bade buzz ke liye zor lagana", "Chhota, aasaan buzz kaafi hai"),
              ("Hoth kas ke band karna", "Hoth bas chhoote hue")],
    challenge="Aaj ek sawaal ka jawaab dene se pehle garam “mm-hmm” bolo."),
   act(code="5B", title="Buzz words aur phrases mein",
    want='Aap <b>real baatcheet mein aasaan buzz</b> chahte ho.<br>Par normal bolna shuru karte hi woh gayab ho jaata hai.',
    why="Kyun? Nayi voice habits ko step-by-step practice chahiye: hum, phir words, phir phrases, phir baatcheet. M aur N ki awaazein buzz banaye rakhne mein help karti hain.",
    wrong="WAPAS GALE MEIN", right="WORDS MEIN BUZZ",
    cap_wrong="Aap tez bolte ho aur purani dabi awaaz laut aati hai.",
    cap_right="Aap M-word se shuru karte ho aur buzz ko sentence mein le jaate ho.",
    steps=["Hum karo, phir M-word bolo: <b>“mmm-many, mmm-money, mmm-morning”</b>.",
           "Ab lambe hum ke bina: <b>many · money · morning · Monday · mann</b>.",
           "Phrases: <b>“Meri maa”, “Mera naam”, “Monday ko milte hain”</b>.",
           "Sentences: <b>“Mera naam Mohan hai.” “Meet me on Monday.”</b>",
           "Buzz ke saath family member ko <b>“Good morning, mera naam … hai”</b> bolo."],
    feel="Humming jaisa hi aasaan buzz, ab words ke andar.",
    time="10 minute<br>roz", rep="10 words + 10 phrases + 5 sentences",
    stop="Awaaz thak jaaye. Break lo aur paani piyo.",
    ladder=[("Words", "M aur N words"), ("Phrases", "2–3 words ke"), ("Sentences", "chhote sentences"), ("Baat", "apne din par 1 minute")],
    mistakes=[("Tez bol kar buzz kho dena", "Pehle word par dheeme ho"),
              ("Sirf humming practice", "Har din ladder par upar chadho")],
    challenge="Aaj buzz ke saath 3 logon ko “Good morning” bolo.")]),

 dict(n=6, title="Apni natural pitch dhoondho",
  goal="Apne body ke liye <b>comfortable, natural pitch</b> dhoondho, aur voice box ko upar pakde rakhne ki jagah <b>neeche settle</b> hone do.",
  why="Kuch logon mein, aksar young men mein, <b>teenage ke baad bhi awaaz high</b> rehti hai (ise <b>puberphonia</b> kehte hain). Kuch log tension se voice box upar pakde rehte hain. Published case series batati hain ki voice therapy se bahut logon ko neechi, natural pitch milti hai, aksar kuch hi sessions mein. Is hafte aapke therapist kareeb se guide karenge.",
  plan=[("Day 1", "6A padho. “uh-huh” aur “hmm” se apna natural note dhoondho", "10"),
        ("Day 2", "Natural note pakdo: “hmm-one, hmm-two”", "10"),
        ("Day 3", "6B padho. Yawn-sigh aur voice box ko settle hote feel karo", "10"),
        ("Day 4", "Humming karte hue gardan par ungliyon se bahut halka check", "10"),
        ("Day 5", "Record karo: purani pitch vs nayi pitch. Therapist ko bhejo", "15"),
        ("Day 6", "Ek family member ke saath nayi pitch use karo", "10"),
        ("Day 7", "Practice Book Week 6 check + therapist ko photo", "10")],
  ready=["Main “uh-huh” par apna natural note dhoondh sakta/sakti hoon", "Main apni natural pitch mein 1–5 bol sakta/sakti hoon",
         "Mere therapist ne meri nayi pitch suni hai"],
  acts=[act(code="6A", title="Apni natural pitch dhoondho",
    want='Aap aisi awaaz chahte ho jo <b>aap se match kare</b>: na bahut high, na zabardasti low.<br>Par aapki bolne ki awaaz natural se high rehti hai.',
    why="Kyun? Aapki natural pitch aksar <b>apne-aap nikalne wali awaazon</b> mein dikhti hai: relaxed “uh-huh”, neecha “hmm”, ya halki khaansi. Hum inhe starting note ki tarah use karte hain.",
    wrong="UPAR PAKDI HUI", right="NATURAL NOTE",
    cap_wrong="Awaaz high aur patli pakdi rehti hai. Phat ya uchhal sakti hai.",
    cap_right="Awaaz neeche, steady, comfortable range mein rehti hai.",
    extra='<div class="note">💡 <b>Aapka goal aapki apni comfortable awaaz hai</b>, jo therapist ke saath decide ho. Bahut deep awaaz zabardasti kabhi mat nikaalo: isse folds par zor padta hai. Kisi aur reason se (jaise gender se juda) awaaz badalna chahte ho, toh apne liye bane plan ke baare mein therapist se pucho.</div>',
    steps=["Relaxed <b>“uh-huh”</b> (haan) bolo. Iska note dekho: yeh aksar bolne ki awaaz se neecha hota hai.",
           "Sochte hue jaisa neecha, aalsi <b>“hmm…”</b> bolo. 3 second pakdo.",
           "Speech Lab ke <b>Voice meters</b> mein dekho yeh note kahan hai.",
           "Ise word se jodo: <b>“hmm-one, hmm-two, hmm-three”</b>, usi note par.",
           "<b>Record</b> karo aur feedback ke liye therapist ko WhatsApp karo."],
    feel="Deep, bhari hui, aasaan. Shuru mein ajeeb ya “main nahi” jaisi lag sakti hai. Yeh common hai.",
    time="5–10 minute<br>din mein 2–3 baar", rep="10 “uh-huh”<br>+ 10 “hmm-one”",
    stop="Dard, bahut khaansi, ya awaaz ko zor se neeche dabaana. Ruko aur therapist se pucho.",
    ladder=[("Sounds", "uh-huh · hmm"), ("Ginti", "hmm-one … hmm-five"), ("Words", "ek syllable wale words"), ("Phrases", "chhote phrases")],
    mistakes=[("Deep lagne ke liye thodi neeche dabaana", "Sir seedha, aasaan awaaz"),
              ("Bahut deep awaaz zabardasti", "Goal comfort hai, sabse deep nahi")],
    challenge="Aaj ghar mein jab bhi kisi se agree karo, natural pitch mein “hmm-haan” bolo."),
   act(code="6B", title="Voice box ko settle hone do",
    want='Aap chahte ho nayi pitch <b>aasaan</b> lage.<br>Par voice box gardan mein <b>upar</b> khincha rehta hai, isliye pitch wapas upar chali jaati hai.',
    why="Kyun? Voice box high aur tight ho toh pitch upar jaati hai. <b>Yawn-sigh</b> se woh apne aap neeche settle hota hai. Therapist session mein gentle hand techniques bhi use kar sakte hain; ghar par sirf bahut halka ungli se chhoona.",
    wrong="HIGH AUR TIGHT", right="NEECHE AUR LOOSE",
    cap_wrong="Voice box upar khincha hai. Gardan tight hai. Pitch high hai.",
    cap_right="Voice box neeche settle hota hai. Gardan loose hai. Pitch comfortable hai.",
    steps=["Muh khol kar dheemi <b>ubaasi (yawn)</b> shuru karo. Gala chauda hota feel karo.",
           "Gardan ke aage ungliyan <b>bahut halke</b> rakho. Ek baar nigalo: voice box upar uthta, phir girta feel karo.",
           "Phir yawn lo aur halki, girti <b>aah</b> chhodo: “haaah”. Use neeche rehta feel karo.",
           "Aah se natural note par <b>“hmm-ah”</b> mein slide karo.",
           "Voice box uchhle toh <b>ruko, yawn lo, phir shuru karo</b>. Koi zor nahi."],
    feel="Khula aur jagah wala, jaise yawn ki shuruaat. Awaaz bina zor ke neechi lagti hai.",
    time="5 minute<br>din mein do baar", rep="5 yawn-sigh<br>+ 5 “hmm-ah”",
    stop="Gardan ko kabhi mat dabao. Kahin dard ho ya chakkar aaye toh ruko.",
    ladder=[("Yawn", "khula aur loose"), ("Sigh", "girta “haaah”"), ("Hum", "hmm-ah, natural note"), ("Words", "hmm-one, hmm-haan")],
    mistakes=[("Ungliyon se gardan dabaana", "Bas pankh jaisa halka chhoona, notice karne ke liye"),
              ("Yawn ko kas ke pakadna", "Aalsi aur loose rehne do")],
    challenge="Aaj phone uthaane se pehle ek chupchaap yawn-sigh lo.")]),

 dict(n=7, title="Nayi pitch ko steady banao",
  goal="Apni natural pitch ginti, words aur chhote phrases mein <b>steady</b> rakho, aur <b>Voice meters</b> se check karo.",
  why="Nayi pitch ko automatic banne ke liye bahut saare chhote, sahi repetitions chahiye. Feedback (meter ya recording) se aap sun aur dekh paate ho ki kab wapas upar slip hue.",
  plan=[("Day 1", "7A padho. Natural pitch mein 1–10 ginti", "10"),
        ("Day 2", "Natural pitch mein hafte ke din aur mahine", "10"),
        ("Day 3", "7B padho. Voice meters: line ko apne target zone mein rakho", "15"),
        ("Day 4", "Meter ke saath chhote phrases, phir bina meter", "15"),
        ("Day 5", "Ek paragraph padho. Jahan pitch uchhli, mark karo", "15"),
        ("Day 6", "2 logon ke saath nayi pitch use karo", "10"),
        ("Day 7", "Practice Book Week 7 check + therapist ko photo", "10")],
  ready=["Main natural pitch mein 20 tak gin sakta/sakti hoon", "Main ek phrase mein meter line ko target zone mein rakh sakta/sakti hoon",
         "Maine kam se kam 2 logon ke saath nayi pitch use ki hai"],
  acts=[act(code="7A", title="Ginti aur words mein natural pitch",
    want='Aap natural pitch mein sirf hum nahi, <b>bolna</b> chahte ho.<br>Par real words par purani high awaaz laut aati hai.',
    why="Kyun? Apne-aap boli jaane wali cheezein (ginti, din, mahine) control karna aasaan hai, isliye humming se bolne tak yeh sabse achha pul hai.",
    wrong="WAPAS UPAR SLIP", right="STEADY RAHE",
    cap_wrong="Pehla word neecha, phir awaaz purani high pitch par uchhal jaati hai.",
    cap_right="Poori list mein pitch ek hi comfortable range mein rehti hai.",
    steps=["Apne natural note par <b>“hmm-one”</b> se shuru karo.",
           "<b>1 se 10</b> gino, har number usi aasaan note par.",
           "<b>Hafte ke din</b> bolo: Monday, Tuesday… steady rakho.",
           "Phrases: <b>“Mera naam … hai”, “Main … se hoon”, “Thank you”</b>.",
           "<b>Record</b> karo aur suno: jis word par pitch uchhli, mark karo."],
    feel="Steady aur grounded. Har word usi comfortable jagah se shuru hota hai.",
    time="10 minute<br>din mein do baar", rep="20 tak ginti<br>+ 10 phrases",
    stop="Awaaz neeche dhakeli ya thaki lage. Aaram karo aur humming par lauto.",
    ladder=[("Ginti", "1–10, 1–20"), ("Lists", "din, mahine"), ("Phrases", "naam, shehar, thank you"), ("Padhna", "chhota paragraph")],
    mistakes=[("List mein jaldbaazi", "Dheere, ek-ek number"),
              ("Sirf akele practice", "Is hafte family ke saath use karo")],
    challenge="Aaj ek naye insaan ko apni natural pitch mein apna naam aur shehar batao."),
   act(code="7B", title="Pitch target practice",
    want='Aap <b>jaanna</b> chahte ho ki aap natural pitch mein ho ya nahi.<br>Par bolte waqt apni pitch sunna mushkil hai.',
    why="Meter kyun? Screen par pitch dekhne se turant feedback milta hai. Visual feedback par research dikhati hai ki isse naye speech patterns seekhne mein help milti hai. Ise guide ki tarah use karo, phir dheere-dheere iske bina zyada karo.",
    wrong="ANDAAZA", right="APNI PITCH DEKHO",
    cap_wrong="Aapko pata nahi chalta ki pitch phir upar gayi ya nahi.",
    cap_right="Meter ki line aapke green target zone ke andar rehti hai.",
    steps=["Vocalzz Speech Lab page par <b>Voice meters</b> kholo. Microphone allow karo.",
           "Target us zone par set karo jo <b>therapist ne</b> aapke saath decide kiya hai.",
           "<b>“hmm”</b> hum karo aur line ko 5 second green zone mein rakho.",
           "Line dekhte hue <b>1 se 10</b> gino. Phir bina dekhe gino.",
           "Roz apni <b>average pitch</b> Practice Book mein likho."],
    feel="Game jaisa: shaant focus. Kisi number ke liye zor nahi.",
    time="10 minute<br>roz", rep="5 hum + 3 baar ginti",
    stop="“Jeetne” ke liye awaaz neeche dhakelne lago. Aasaan hum par lauto.",
    ladder=[("Hum", "zone mein"), ("Ginti", "dekhte hue"), ("Ginti", "bina dekhe, phir check"), ("Phrases", "baad mein check")],
    mistakes=[("Har waqt meter dekhna", "Har din kam dekho"),
              ("Sabse kam number ke peeche bhaagna", "Decide kiye zone mein raho")],
    challenge="Bina meter dekhe 3 baar ginti karo. Baad mein average check karo.")]),

 dict(n=8, title="Aasaan shuruaat aur strong awaaz",
  goal="Words <b>halke se</b> shuru karo (koi jhatka nahi), aur <b>zaroorat par bina chillaye loud</b> bolo.",
  why="Vowel wale words par jhatke se shuruaat mein vocal folds zor se takraati hain. Gale se chillane par un par zor padta hai. Gentle start aur strong par aasaan awaaz folds ko bachaati hai aur confident lagti hai.",
  plan=[("Day 1", "8A padho. Vowels par easy start: aaa, eee, ooo", "10"),
        ("Day 2", "10 vowel words par easy start", "10"),
        ("Day 3", "Phrases mein easy start: “I am…”, “Aaj…”", "10"),
        ("Day 4", "8B padho. Buzz + saans, 1 kadam door insaan se baat", "15"),
        ("Day 5", "2 kadam, phir 3 kadam door, wahi aasaan feel", "15"),
        ("Day 6", "Aage ke buzz se ek baar group mein bolo", "10"),
        ("Day 7", "Practice Book Week 8 check + therapist ko photo", "10")],
  ready=["Main “apple” bina jhatke ke halke se shuru kar sakta/sakti hoon", "Main gale par zor daale bina room ke paar sunayi de sakta/sakti hoon",
         "Maine ek baar group mein bola"],
  acts=[act(code="8A", title="Vowel words ki easy start",
    want='Aap <b>“I am ready”</b> smooth bolna chahte ho.<br>Par yeh gale mein jhatke ya dhakke se shuru hota hai.',
    why="Kyun? Vowel words par awaaz shuru hone se pehle vocal folds zor se bhid sakti hain. Pehle thodi hawa se woh halke se milti hain.",
    wrong="JHATKE WALI SHURUAAT", right="EASY START",
    cap_wrong="Folds zor se band hoti hain, phir phat kar khulti hain. Shuru mein jhatka.",
    cap_right="Pehle thodi hawa behti hai. Folds halke milti hain aur awaaz dheere shuru hoti hai.",
    steps=["<b>Normal</b> saans lo.",
           "Pehle thodi hawa chhodo, jaise halka <b>“h”</b>.",
           "Awaaz ko <b>dheere</b> aane do, shuru mein soft.",
           "Word ko badhne do: <b>“hhh-apple”</b>.",
           "“h” kam karte jao jab tak bas <b>soft start</b> reh jaaye: “apple”."],
    feel="Shuru mein soft aah jaisa. Koi jhatka ya dhakka nahi.",
    time="5 minute<br>din mein 3 baar", rep="10 words, dheere",
    stop="Gale mein dard ho ya awaaz bhaari ho. Ruko aur aaram karo.",
    ladder=[("Vowels", "aaa · eee · ooo"), ("Words", "apple · I · aam · ek · upar"), ("Phrases", "I am fine · Aaj theek hoon · Ek din"), ("Sentences", "I applied in April.")],
    mistakes=[("Bahut zyada hawa (hawa wali awaaz)", "Bas zara si hawa"),
              ("Soft start, phir beech mein dhakka", "Poora word aasaan rakho")],
    challenge="Aaj “I…” ya “Main…” se shuru hone wale har sentence mein easy start use karo."),
   act(code="8B", title="Bina chillaye loud",
    want='Aap room ya group mein <b>sunayi dena</b> chahte ho.<br>Par loud bolne ki koshish mein aap gale se chillaate ho aur dard hota hai.',
    why="Kyun? Loudness <b>steady saans aur aage ke buzz</b> se aani chahiye, gala dabaane se nahi. Tab awaaz bina zor ke door tak jaati hai.",
    wrong="GALE SE CHILLANA", right="STRONG AUR AASAAN",
    cap_wrong="Gardan tight hoti hai, awaaz karkash hoti hai. Jaldi thakti hai.",
    cap_right="Shaant saans aur aage ka buzz. Awaaz kam zor mein door tak jaati hai.",
    steps=["Shaant, neeche ki saans lo. Gardan aur kandhe relaxed (Week 3).",
           "<b>“mmm-one”</b> par aage ka buzz dhoondho (Week 5).",
           "<b>1 kadam</b> door kisi se <b>“one, two, three”</b> bolo.",
           "Wahi words <b>2 kadam</b> door: zyada saans aur buzz, zyada gala nahi.",
           "Phir <b>3 kadam</b> ya room ke paar. Gala tight ho toh ruko."],
    feel="Badi aur bhari hui, par gala ab bhi aasaan.",
    time="10 minute<br>roz", rep="Har doori par 5 phrases",
    stop="Awaaz khurdari ho ya gale mein dard. Ek step peeche jao.",
    ladder=[("1 kadam", "normal baat"), ("2 kadam", "thoda strong"), ("Room", "room ke paar"), ("Group", "5+ logon se")],
    mistakes=[("Loud hone ke liye pitch upar karna", "Apni natural pitch rakho"),
              ("Saari hawa bahar dhakelna", "Steady saans, chhote phrases")],
    challenge="Aaj class, meeting ya group mein ek sawaal itna loud pucho ki sabko sunayi de.")]),

 dict(n=9, title="Expression aur presence",
  goal="Awaaz ko <b>interesting aur confident</b> banao: natural utaar-chadhaav (melody), key words par stress, aur shaant pauses.",
  why="Flat ya jaldbaaz awaaz bored ya nervous lag sakti hai, chahe aap na ho. Melody, stress aur pace mein chhote badlaav aapko confident aur samajhne mein aasaan banaate hain, jo interviews aur presentations mein zaroori hai.",
  plan=[("Day 1", "9A padho. Ek sentence 3 tarah bolo: bored, khush, pakka", "10"),
        ("Day 2", "Stress practice: wahi sentence, alag key words", "10"),
        ("Day 3", "Melody ke saath ek news paragraph padho. Record karo", "15"),
        ("Day 4", "9B padho. Phrases aur pauses: ek paragraph mark karo", "15"),
        ("Day 5", "Pauses ke saath 1 minute bolo. Record karo", "15"),
        ("Day 6", "Ek real baatcheet mein melody aur pauses use karo", "10"),
        ("Day 7", "Practice Book Week 9 check + therapist ko photo", "10")],
  ready=["Meri recording mein natural utaar-chadhaav hai", "Main sentence ke key word par stress de sakta/sakti hoon",
         "Main ideas ke beech bina jaldbaazi ke rukta/rukti hoon"],
  acts=[act(code="9A", title="Melody: ab flat awaaz nahi",
    want='Aap <b>interested aur confident</b> lagna chahte ho.<br>Par aapki awaaz ek hi note par rehti hai (monotone).',
    why="Kyun? Natural speech upar-neeche jaati hai. Key words par stress (thoda high, lamba aur strong) sunne wale ko batata hai ki kya zaroori hai.",
    wrong="FLAT", right="NATURAL MELODY",
    cap_wrong="Har word ek hi note par. Bored ya nervous lagti hai.",
    cap_right="Awaaz uthti-girti hai. Key words ubharte hain.",
    steps=["<b>“Really?”</b> teen tarah bolo: bored, hairaan, excited. Melody badalti suno.",
           "<b>“I LED the project”</b>, phir <b>“I led the PROJECT”</b>. Stress se matlab badalta hai.",
           "Apne interview answer mein <b>2–3 key words</b> underline karo (skills, results, numbers).",
           "<b>Record</b> karo. Kya key words ubharte hain?",
           "Family member ko aise batao jaise achhi khabar suna rahe ho."],
    feel="Lively par natural. Acting nahi, bas interest.",
    time="10 minute<br>roz", rep="5 sentences, har ek 3 tarah",
    stop="Stress wale words par awaaz bahut high jaaye. Stress apni natural range mein rakho.",
    ladder=[("Words", "Really? · Great! · Haan."), ("Sentences", "ek key word par stress"), ("Padhna", "melody ke saath news"), ("Baat", "aapka interview answer")],
    mistakes=[("Har word par stress", "Har sentence mein bas 2–3 key words"),
              ("Har sentence ke end mein awaaz upar", "Normal sentences end mein neeche aayein")],
    challenge="Aaj saaf melody aur stress ke saath kisi ko apne din ki ek achhi baat batao."),
   act(code="9B", title="Pace aur pauses",
    want='Aap <b>shaant aur control mein</b> lagna chahte ho.<br>Par aap jaldi bolte ho, hawa khatam hoti hai aur awaaz dab jaati hai.',
    why="Kyun? Pauses ke saath chhote phrases mein bolne se saans ka time milta hai, awaaz aasaan rehti hai aur aap zyada confident lagte ho.",
    wrong="JALDBAAZ", right="SHAANT PHRASES",
    cap_wrong="Tez bolna, koi pause nahi. Hawa khatam.",
    cap_right="Chhote pauses wale chhote phrases. Aap saans lete ho aur sunne wala samajhta hai.",
    steps=["Sentence ko 3–5 words ke <b>phrases</b> mein baanto: “I am Rahul / from Noida / a final-year student.”",
           "Har pause par chhoti, aasaan <b>saans</b> lo.",
           "<b>Comfortable speed</b> rakho: shaant news reader jitni.",
           "Pauses ke saath apne baare mein 1 minute <b>record</b> karo. Wapas suno.",
           "Interview answer mein pauses use karo. 1 second ka pause confident lagta hai."],
    feel="Shaant aur bina jaldi ke. Pauses normal lagte hain, awkward nahi.",
    time="10 minute<br>roz", rep="1 paragraph + 1 minute baat",
    stop="Pauses se tension badhe. Bolne se pehle padhne se shuru karo.",
    ladder=[("Padhna", "marked phrases"), ("Padhna", "bina mark"), ("Bolna", "akele 1 minute"), ("Real life", "ek baatcheet")],
    mistakes=[("Phrase ke beech mein rukna", "Ideas ke beech ruko"),
              ("Pause ko “umm” se bharna", "Chup pause theek hai")],
    challenge="Aaj ek baatcheet mein har idea ke baad saans ke liye ruko.")]),

 dict(n=10, title="Phone aur online calls",
  goal="Apni aasaan, natural awaaz <b>phone calls aur video calls</b> par use karo, jahan chehre aur gestures ka sahara nahi hota.",
  why="Call par saara matlab awaaz hi le jaati hai. Phone par nervous hone par bahut log wapas high, dabi ya soft awaaz par laut jaate hain. Calls ki step-by-step practice nayi awaaz ko wahan bhi automatic banaati hai.",
  plan=[("Day 1", "10A padho. Hum karo + phone ki opening line practice", "10"),
        ("Day 2", "Nayi awaaz mein family member ko call karo", "10"),
        ("Day 3", "Kisi shop ya helpline ko ek simple sawaal ke liye call karo", "10"),
        ("Day 4", "10B padho. Video calls ke liye mic aur room set karo", "15"),
        ("Day 5", "1 minute ki video call practice record karo", "15"),
        ("Day 6", "Ek real online call mein kam se kam ek baar bolo", "10"),
        ("Day 7", "Practice Book Week 10 check + therapist ko photo", "10")],
  ready=["Meri phone opening line aasaan aur natural pitch mein hai", "Maine 3 practice calls ki",
         "Mera mic aur room video calls ke liye set hai"],
  acts=[act(code="10A", title="Aapki phone wali awaaz",
    want='Aap <b>phone par confident</b> lagna chahte ho.<br>Par phone uthaate hi awaaz high ya kamzor ho jaati hai.',
    why="Kyun? Nervousness se tension aur pitch badhte hain. Chhota warm-up aur practice ki hui opening line awaaz ko uski aasaan, natural jagah par rakhte hain.",
    wrong="NERVOUS AWAAZ", right="SHAANT PHONE AWAAZ",
    cap_wrong="High, jaldi wala “Hello?” jo unsure lagta hai.",
    cap_right="Garam, natural “Hello, Rahul here” apni pitch mein.",
    steps=["Call se pehle: <b>30 second</b> humming ya straw.",
           "Opening practice karo: <b>“Hello, this is Rahul.”</b> Natural pitch, easy start.",
           "Phone muh se thoda door rakho. <b>Normal</b> loudness mein bolo.",
           "Pauses ke saath shaant pace rakho. Halki smile: awaaz garam hoti hai.",
           "Call ke baad <b>Practice Book</b> mein likho awaaz kaisi lagi."],
    feel="Garam aur steady. Aap apne jaise lagte ho.",
    time="5 minute<br>+ calls", rep="Din mein 1–3 calls",
    stop="Calls ke baad awaaz bahut thak jaaye. Calls ke beech break lo.",
    ladder=[("Voice note", "dost ko"), ("Family", "chhoti call"), ("Shop", "simple sawaal"), ("Office", "kaam ya college ki call")],
    mistakes=[("Bina warm-up phone uthaana", "Pehle 30 second hum karo"),
              ("Phone mein loud bolna", "Normal loudness kaafi hai")],
    challenge="Aaj ek aisi call karo jo aap usually avoid karte ho, apni opening line ke saath."),
   act(code="10B", title="Video calls aur microphones",
    want='Aap <b>video calls par saaf</b> sunayi dena chahte ho.<br>Par laptop tak awaaz pahunchaane ke liye zor lagaate ho aur thak jaate ho.',
    why="Kyun? Laptop mics aksar door hote hain aur rooms goonjte hain, isliye log loud aur tight bolte hain. Headset, shaant room aur paani ka ghoont bada fark daalte hain.",
    wrong="SUNAANE KE LIYE ZOR", right="MIC KO KAAM KARNE DO",
    cap_wrong="Jhuk kar door rakhe laptop mic mein loud bolna.",
    cap_right="Muh ke paas headset ya earphone mic. Normal awaaz.",
    steps=["<b>Mic wale earphones</b> ya headset use karo, muh ke paas.",
           "Test karo: <b>normal loudness</b> mein bolo aur pucho “Kya theek se sunayi de raha hai?”",
           "Paas mein <b>paani</b> rakho. Lambi calls mein ghoont lo.",
           "Join karne se pehle 30 second hum karo. <b>Aage ka buzz</b> use karo.",
           "1 minute ki test call <b>record</b> karo. Loudness aur pitch suno."],
    feel="Relaxed. Jaise table ke us paar kisi se baat kar rahe ho.",
    time="10 minute<br>setup + practice", rep="Har video call",
    stop="Lambi calls ke baad awaaz khurdari. Breaks jodo aur therapist ko batao.",
    ladder=[("Test", "khud ko record karo"), ("Dost", "chhoti video call"), ("Class", "ek baar bolo"), ("Interview", "online mock interview")],
    mistakes=[("Apna volume bahut kam rakhna", "Khud ko aaram se suno"),
              ("Lambi calls bina paani", "Har 15–20 minute ghoont")],
    challenge="Agli video call se pehle mic test karo aur ek baar normal awaaz mein bolo.")]),

 dict(n=11, title="Interviews aur lambi baat",
  goal="<b>Interviews</b> mein apni natural, aasaan awaaz use karo, aur <b>lambi baat</b> (presentations, teaching, meetings) mein use banaye rakho.",
  why="Interviews mein nervousness hoti hai aur lambi baat mein thakaan. Dono awaaz ko purani aadaton par dhakelte hain. Taiyaar answers, warm-ups aur awaaz bachaane ki tricks nayi awaaz ko steady rakhti hain.",
  plan=[("Day 1", "11A padho. Apna “Tell me about yourself” likho (4 parts)", "15"),
        ("Day 2", "Buzz, natural pitch aur pauses ke saath bolo. Record karo", "15"),
        ("Day 3", "Isi tarah 3 common sawaalon ki practice", "15"),
        ("Day 4", "11B padho. Voice breaks ke saath 5 minute ki baat plan karo", "15"),
        ("Day 5", "Family member ko 5 minute ki baat sunao", "15"),
        ("Day 6", "Dost ke saath ya online mock interview", "20"),
        ("Day 7", "Practice Book Week 11 check + therapist ko photo", "10")],
  ready=["Mera “Tell me about yourself” taiyaar aur recorded hai", "Maine ek mock interview kiya",
         "Main bina awaaz par zor daale 5 minute bol sakta/sakti hoon"],
  acts=[act(code="11A", title="Aapki interview wali awaaz",
    want='Aap <b>interviews mein impress</b> karna chahte ho.<br>Par nervousness se awaaz high, soft ya kaanpti ho jaati hai.',
    why="Kyun? Stress mein body tight hoti hai aur awaaz upar jaati hai. Warm-up, taiyaar pehla answer aur shaant pauses se aapki natural awaaz saamne aati hai.",
    wrong="NERVOUS AWAAZ", right="CONFIDENT AWAAZ",
    cap_wrong="High, jaldi aur soft. Achhi baatein kho jaati hain.",
    cap_right="Natural pitch, steady pace, key words par stress.",
    extra='<h2>“Tell me about yourself” 4 parts mein</h2><table class="info"><tr><td><b>1. Abhi</b></td><td>“I am a final-year B.Com student at …”</td></tr>'
          '<tr><td><b>2. Pehle</b></td><td>“During my internship at …, I …”</td></tr><tr><td><b>3. Strength</b></td><td>“I am good at …, for example …”</td></tr>'
          '<tr><td><b>4. Yeh job kyun</b></td><td>“I’d like to join … because …”</td></tr></table>',
    steps=["<b>2 minute</b> warm-up: straw ya humming, phir “hmm-one, hmm-two”.",
           "<b>Natural pitch</b> aur easy start se shuru karo: “I am …”.",
           "<b>Pauses wale phrases</b> mein bolo. 2–3 key words par stress do.",
           "Apna answer <b>record</b> karo. Pitch, pace aur loudness check karo.",
           "Dost, family ya therapist ke saath <b>mock interview</b> karo."],
    feel="Shaant, grounded aur saaf. Thodi nervousness normal hai.",
    time="15 minute<br>roz", rep="1 answer × 3 baar",
    stop="Practice ke baad awaaz bhaari ho. Chhote sessions, beech mein break.",
    ladder=[("Akele", "answer padho"), ("Akele", "yaad se bolo"), ("Family", "mock interview"), ("Real", "real interview")],
    mistakes=[("Answer word-by-word ratna", "4 parts yaad rakho, natural bolo"),
              ("Us din warm-up nahi", "Andar jaane se pehle 2 minute hum karo")],
    challenge="Aaj apna “Tell me about yourself” record karke therapist ko bhejo."),
   act(code="11B", title="Bina thake lambi baat",
    want='Aap chahte ho awaaz <b>lambi baat mein tiki rahe</b>.<br>Par 20 minute baad woh thaki, khurdari ya kamzor ho jaati hai.',
    why="Kyun? Lamba bolna lambi race jaisa hai: warm-up, steady pace, paani aur chhote rest chahiye. Teachers aur trainers yahi tricks use karte hain.",
    wrong="NON-STOP BOLNA", right="PLAN KI HUI BAAT",
    cap_wrong="Ek ghante tak loud bolna, na paani, na break.",
    cap_right="Warm-up, ho sake toh mic, paani, aur chhote voice breaks.",
    steps=["Saath mein <b>paani</b> rakho. Baar-baar ghoont lo.",
           "20 ya zyada logon ke liye ho sake toh <b>mic</b> use karo.",
           "Har 20 minute ek <b>voice break</b> plan karo: video, group activity, ya sawaal.",
           "<b>Aage ka buzz</b> aur natural pitch use karo. Loudness ko dhakelo mat.",
           "Pehle <b>5 minute ki baat</b>, phir 10 minute, breaks ke saath practice karo."],
    feel="Steady. End mein thodi thakaan normal hai, par dard nahi.",
    time="10–20 minute<br>practice", rep="1 baat, hafte mein 3 baar",
    stop="Dard, ya agli subah awaaz bhaari. Aaram karo aur therapist ko batao.",
    ladder=[("5 min", "family ko"), ("10 min", "family ko"), ("Class / team", "chhoti baat"), ("Lambi baat", "breaks aur paani ke saath")],
    mistakes=[("Shor wale group ke upar bolna", "Shaanti ka wait karo, ya signal do"),
              ("Busy hone par breaks chhodna", "Baat mein breaks pehle se plan karo")],
    challenge="Apni agli lambi class, meeting ya baat mein ek voice break plan karo.")]),

 dict(n=12, title="Awaaz ko healthy rakhna",
  goal="<b>10 minute ke daily routine</b> aur <b>kharab awaaz wale dino ke plan</b> se nayi awaaz lambe time tak banaye rakho.",
  why="Stress, bimaari ya zyada bolne se voice habits slip ho sakti hain. Chhota daily routine aur setback ka saaf plan programme ke baad bhi aapki progress bachaate hain.",
  plan=[("Day 1", "12A padho. Apna 10 minute ka routine likho", "10"),
        ("Day 2", "Routine karo. Likho awaaz kaisi lagi", "10"),
        ("Day 3", "12B padho. Apna setback plan likho", "10"),
        ("Day 4", "Practice Book mein “Before vs after” page bharo", "15"),
        ("Day 5", "1 minute padhna + bolna record karo. Week 1 se compare karo", "15"),
        ("Day 6", "Doubts ke liye pehli follow-up call book karo", "5"),
        ("Day 7", "Practice Book Week 12 check + therapist ko photo", "10")],
  ready=["Mere paas 10 minute ka routine hai jo main nibha sakta/sakti hoon", "Mere paas setback plan hai",
         "Maine Week 1 aur Week 12 ki recordings compare ki hain"],
  acts=[act(code="12A", title="Aapka 10 minute ka voice routine",
    want='Aap apni nayi awaaz <b>banaye rakhna</b> chahte ho.<br>Par programme ke baad aap practice chhod sakte ho.',
    why="Kyun? Chhota, regular routine muscles aur aadaton ko practice mein rakhta hai. Awaaz ko healthy rakhna baad mein phir theek karne se aasaan hai.",
    wrong="POORI TARAH CHHODNA", right="ROZ 10 MINUTE",
    cap_wrong="Aap saari practice chhod dete ho. Purani aadatein dheere-dheere lautti hain.",
    cap_right="Chhota daily routine awaaz ko aasaan aur steady rakhta hai.",
    steps=["<b>2 min</b>: straw phonation ya lip trills (Week 4).",
           "<b>2 min</b>: “mmm-ah” mein humming aur M-words (Week 5).",
           "<b>2 min</b>: natural pitch mein ginti, kabhi-kabhi meter se check (Weeks 6–7).",
           "<b>2 min</b>: easy start aur strong awaaz wale phrases (Week 8).",
           "<b>2 min</b>: melody aur pauses ke saath padho. Practice Book mein tick karo."],
    feel="Brush karne jaisa: chhota aur automatic.",
    time="10 minute<br>roz", rep="Roz, 6 mahine tak",
    stop="2 hafte se zyada awaaz bhaari rahe. Therapist se contact karo.",
    ladder=[("Roz", "poora routine"), ("Busy din", "2 minute straw"), ("Bade din se pehle", "extra warm-up"), ("Mahine mein", "recording se self-check")],
    mistakes=[("Sirf interview se pehle practice", "Roz thoda-thoda behtar hai"),
              ("Routine baar-baar badalna", "Wahi simple routine rakho")],
    challenge="Routine ke liye din ka ek fixed time chuno aur Practice Book mein likho."),
   act(code="12B", title="Jab awaaz ka din kharab ho",
    want='Aap chahte ho <b>awaaz bigadne par</b> aap shaant raho.<br>Par cold, lamba din ya stress purani awaaz wapas la sakte hain.',
    why="Plan kyun? Setback normal hain. Kya karna hai pata ho, toh kharab din bas chhota break banta hai, shuruaat par wapsi nahi.",
    wrong="PANIC KARKE ZOR LAGANA", right="APNA PLAN FOLLOW KARO",
    cap_wrong="Theek karne ke liye aap awaaz par aur zor daalte ho, aur woh bigadti hai.",
    cap_right="Aap aaram karte ho, paani peete ho, gentle warm-up karte ho, aur der tak rahe toh check karwate ho.",
    steps=["Signs <b>pehchaano</b>: bhaari, thaki, pitch high, gala tight.",
           "Awaaz ko <b>aaram</b> do: 1–2 din kam bolo. Zor se phusphusao mat.",
           "<b>Paani</b> piyo aur <b>steam</b> lo. Sirf 2 minute ka straw warm-up.",
           "<b>2 hafte</b> mein theek na ho toh therapist ko message karo.",
           "Warning signs (page 1B) hon ya <b>4 hafte</b> se bhaari awaaz, toh <b>ENT doctor</b> ko dikhao."],
    feel="Shaant aur control mein. Aapko pata hai kya karna hai.",
    time="Zaroorat ke hisaab se", rep="Har kharab awaaz wala din",
    stop="Dard, khoon, saans ki dikkat ya gardan mein gaanth: turant doctor ko dikhao.",
    ladder=[("Pehchaano", "signs"), ("Aaram", "1–2 din"), ("Gentle", "sirf straw"), ("Check", "therapist ya ENT")],
    mistakes=[("Kharab din mein zor lagaate rehna", "Aaram karo aur gentle raho"),
              ("Puchne se pehle mahino wait", "2 hafte: therapist. 4 hafte: ENT")],
    challenge="Aaj apna setback plan Practice Book mein likho.")]),
]

INFOS = [
 '''<div class="kicker">Week 1 · Samjho</div><h1>Awaaz kaise banti hai</h1>
<p class="lead">Aapki awaaz teen parts ke saath kaam karne se banti hai, jaise koi musical instrument:</p>
<table class="info"><tr><th>Part</th><th>Kya karta hai</th><th>Jaise…</th></tr>
<tr><td><b>1. Saans</b> (lungs)</td><td>Awaaz ko power dene wali hawa deti hai</td><td>Power</td></tr>
<tr><td><b>2. Voice box</b> (larynx, do <b>vocal folds</b> ke saath)</td><td>Folds vibrate karti hain (bahut tezi se khulti-band hoti hain) aur awaaz banti hai. Tez vibration = high pitch</td><td>Strings</td></tr>
<tr><td><b>3. Gala, muh aur naak</b></td><td>Awaaz ko shape dekar saaf words banaate hain</td><td>Speaker box</td></tr></table>
<h2>Upar se dekhi gayi aapki vocal folds</h2>%%FOLDS3%%
<p class="sm2">1. Saans lena: folds khuli. 2. Aasaan awaaz: folds halke band hokar vibrate. 3. Jhatke wali shuruaat ya zor: folds zor se takraati hain.</p>
<div class="note">💡 Aapki vocal folds chhoti hain (lagbhag 1.5–2 cm). Bolte waqt woh ek second mein lagbhag <b>100–250 baar</b> vibrate karti hain. Body ke kisi bhi mehnati part ki tarah unhe nami, aaram aur aasaan use chahiye.</div>''',
 '''<div class="kicker">Week 1 · Samjho</div><h1>Common voice problems</h1>
<table class="info"><tr><th>Problem</th><th>Aap kya notice kar sakte ho</th><th>Aksar kya help karta hai</th></tr>
<tr><td><b>Teenage ke baad high awaaz</b> (puberphonia)</td><td>Zyada-tar young men: voice box bada hone par bhi bolne ki awaaz high rehti ya phatti hai</td><td>Natural neechi pitch dhoondhne ke liye voice therapy. Case series mein zyada-tar logon mein achhe results</td></tr>
<tr><td><b>Zor wali ya thaki awaaz</b> (functional / muscle-tension dysphonia)</td><td>Bhaari, khurdari ya dabi awaaz; shaam tak thakaan; gardan tight</td><td>Voice therapy (exercises + care). Cochrane review mein fayda mila, haalaanki studies chhoti hain</td></tr>
<tr><td><b>Kamzor ya soft awaaz</b></td><td>Log dobara bolne ko kehte hain; hawa khatam ho jaati hai</td><td>Saans ka support, aage ka buzz, loudness practice</td></tr>
<tr><td><b>Flat ya jaldbaaz awaaz</b></td><td>Ek note, tez, nervous lagti hai</td><td>Melody, stress aur pause practice</td></tr>
<tr><td><b>Gaanth ya medical reason</b> (nodules, polyps, infection, reflux aadi)</td><td>Lambe time tak bhaari awaaz, dard, bimaari ya surgery ke baad badlaav</td><td><b>Pehle ENT check.</b> Ilaaj reason par depend; therapy aksar uska part</td></tr></table>
<h2>Voice box: upar pakda vs neeche settle</h2>%%THROATS%%
<p class="sm2">Left: voice box upar khincha aur tight, high pitch. Right: voice box neeche settle aur relaxed, natural pitch.</p>''',
 '''<div class="kicker">Week 1 · Samjho</div><h1>Myths aur facts</h1>
<table class="mf"><tr><th>Myth</th><th>Fact</th></tr>
<tr><td class="myth">✗ High ya kamzor awaaz bas aisi hi hai; kuch nahi badal sakta.</td><td class="fact">✓ Awaaz ke kai patterns seekhi hui aadatein hain. Voice therapy se bahut logon ko aasaan, natural awaaz milti hai.</td></tr>
<tr><td class="myth">✗ Phusphusaane se awaaz ko aaram milta hai.</td><td class="fact">✓ Zor se phusphusaana awaaz par zor daal sakta hai. Soft, aasaan awaaz ya chup rehna behtar hai.</td></tr>
<tr><td class="myth">✗ Garam drinks, shahad ya dawai se bhaari awaaz theek ho jaati hai.</td><td class="fact">✓ Garam drinks aaram de sakte hain, par paani, care aur therapy zyada zaroori hain. Lambe time tak bhaari awaaz ke liye ENT check chahiye.</td></tr>
<tr><td class="myth">✗ Loud awaaz ke liye chillana padta hai.</td><td class="fact">✓ Strong awaaz steady saans aur achhi goonj se aati hai, gala dabaane se nahi.</td></tr>
<tr><td class="myth">✗ Deep awaaz hamesha behtar hai.</td><td class="fact">✓ Goal aapki <b>natural, comfortable</b> pitch hai. Zabardasti bahut deep awaaz se zor padta hai.</td></tr></table>
<h2>Yeh programme kya kar sakta hai aur kya nahi</h2><div class="cando">
<div class="good"><b>✓ Yeh help kar sakta hai</b><ul><li>kam zor aur thakaan ke saath bolne mein</li><li>comfortable, natural pitch dhoondhne mein</li><li>bina chillaye sunayi dene mein</li><li>calls aur interviews mein confidence mein</li><li>lambe time tak awaaz ki care mein</li></ul></div>
<div class="bad"><b>✗ Koi imaandaari se promise nahi kar sakta</b><ul><li>fixed time mein fixed result ka</li><li>ki exercises medical ilaaj ki jagah le lengi</li><li>ki awaaz phir kabhi nahi badlegi</li></ul><p>Har insaan alag hai. Progress kaafi had tak <b>regular practice</b> aur zaroorat ho toh doctor ke check par depend hai.</p></div></div>''',
]

U = dict(
 tag="Voice · Hinglish", ptag="Practice Book · Voice", chips=("Voice", "Hinglish"),
 hb_cover=("Voice Handbook", "Teens aur adults ke liye 12 hafte ki step-by-step practice guide", "Version 1 · research par based · Therapist har hafte ke pages bhejenge"),
 welcome='''<div class="kicker">Yahan se shuru karo</div><h1>Welcome</h1>
<p class="lead">Yeh handbook agle 12 hafton ke liye aapki step-by-step guide hai. Yeh batati hai <b>kya practice karna hai</b>, <b>kaise karna hai</b>, <b>kaisa feel hona chahiye</b> aur <b>kitni der</b>, har step ke liye ek picture ke saath. Sessions ke beech aap ise khud kar sakte ho.</p>
<h2>Is handbook ko kaise use karein</h2><div class="tiles">
<div class="tile"><div class="ti">🩺</div><b>Pehle ENT check</b><p>Pakka karo ki doctor ne aapka gala check kiya hai (Week 1, activity 1B).</p></div>
<div class="tile"><div class="ti">📅</div><b>Ek baar mein ek hafta</b><p>Therapist har hafte ke pages bhejenge. Aage mat badho.</p></div>
<div class="tile"><div class="ti">⏱</div><b>Roz 10–20 minute</b><p>Hafte mein ek baar lambi practice se roz ki chhoti practice behtar hai.</p></div>
<div class="tile"><div class="ti">👣</div><b>Steps bilkul waise hi karo</b><p>Har activity mein picture ke saath numbered steps hain.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Practice Book bharo</b><p>Roz likho kya kiya aur awaaz kaisi lagi.</p></div>
<div class="tile"><div class="ti">📷</div><b>Har Sunday photo bhejo</b><p>Practice Book page ki photo therapist ko WhatsApp karo.</p></div></div>
<h2>Har activity kaise chalti hai</h2>
<div class="howpg"><div><span class="pg">Page 1 · Samjho</span><ol><li>Problem: aap kya chahte ho, aur kya hota hai</li><li>Aisa kyun hota hai</li><li>Galat vs sahi pictures</li></ol></div>
<div><span class="pg">Page 2 · Karo</span><ol><li>5 numbered steps, har ek ki picture</li><li>Kaisa lage · kitni der · kitni baar · kab ruko</li><li>Practice ladder, common mistakes, real-life challenge</li></ol></div></div>
<div class="note warn"><b>Please padho:</b> Yeh voice practice ki general guide hai. Yeh personal treatment plan nahi hai aur aapke sessions ya doctor ki advice ki jagah nahi leti. Har insaan alag hai, aur koi imaandaari se cure ka promise nahi kar sakta. <b>Jis exercise se dard, chakkar ya bhaari awaaz ho, use roko</b> aur therapist ko batao.</div>''',
 journey='''<div class="kicker">Aapka plan</div><h1>Aapki 3 mahine ki journey</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">Weeks 1–2</div><b>Samjho aur care</b><p>Awaaz kaise banti hai · ENT check · voice care</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">Weeks 3–5</div><b>Aasaan awaaz</b><p>Relaxed body · shaant saans · straw · aage ka buzz</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">Weeks 6–9</div><b>Aapki best awaaz</b><p>Natural pitch · easy start · strong awaaz · melody</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">Weeks 10–12</div><b>Real life</b><p>Calls · interviews · lambi baat · banaye rakhna</p></div></div>
<h2>Aapka programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, 30 minute ke, 3 mahine mein</span></div>
<div><b>12</b><span>hafton ke handbook pages, har hafte bheje jaayenge</span></div>
<div><b>1</b><span>roz ki practice aur progress likhne ke liye Practice Book</span></div>
<div><b>3–4</b><span>doubts ke liye follow-up calls, mahine mein ek tak, 6 mahine tak</span></div></div>
<h2>Aapki roz ki practice (10–20 minute)</h2><div class="daily">
<div><span class="dm">3 min</span><b>Warm-up</b><p>Relax, saans, phir straw ya humming (Week 4 se)</p></div>
<div><span class="dm">10 min</span><b>Is hafte ki skill</b><p>Is hafte ke activity pages ke steps karo</p></div>
<div><span class="dm">5 min</span><b>Real life</b><p>Challenge karo, phir Practice Book mein likho</p></div></div>
<div class="note">💡 <b>Ek din chhoot gaya?</b> Koi baat nahi. Agle din continue karo. Regular practice perfect practice se zyada zaroori hai.</div>''',
 approach='''<div class="kicker">Hamara tareeka</div><h1>Yeh programme kaise kaam karta hai, aur kyun</h1>
<p class="lead">Yeh handbook published research aur voice aur ENT bodies ki guidance par based hai. Ismein chaar parts hain:</p>
<table class="info"><tr><th>Part</th><th>Kya hai</th><th>Research kya kehti hai</th></tr>
<tr><td><b>1. Check aur care</b><br><span class="sm">Weeks 1–2</span></td><td>ENT check, paani, steam, zor wali aadatein kam</td><td>Guidelines lambe time tak bhaari awaaz mein doctor ke check ki salaah deti hain. Care ki advice exercises ke <b>saath</b> sabse achha kaam karti hai.</td></tr>
<tr><td><b>2. Aasaan awaaz ki exercises</b><br><span class="sm">Weeks 3–5, 8</span></td><td>Relaxed body, straw aur humming, aage ka buzz (resonant voice), easy start</td><td>Reviews dikhate hain ki straw jaisi exercises folds par zor kam karti hain; combined voice therapy functional problems mein help karti hai (chhoti studies).</td></tr>
<tr><td><b>3. Natural pitch</b><br><span class="sm">Weeks 6–7</span></td><td>Meter ke feedback ke saath comfortable pitch dhoondhna aur rakhna</td><td>Puberphonia ki voice therapy ki case series mein zyada-tar logon ko neechi, natural pitch mili.</td></tr>
<tr><td><b>4. Real life</b><br><span class="sm">Weeks 9–12</span></td><td>Melody, calls, interviews, lambi baat, banaye rakhna</td><td>Nayi aadaton ko automatic banne ke liye real situations mein practice chahiye.</td></tr></table>
<h2>Aapke do rating scales (roz use karo)</h2>
<div class="scales"><div><b>Effort (zor): 1 se 9</b><div class="sc">%%SC%%</div><p>1 = bilkul zor nahi · 9 = bahut zyada zor ya tightness</p></div>
<div><b>Target par: 1 se 9</b><div class="sc">%%SC%%</div><p>1 = bilkul wahi awaaz jo chahiye · 9 = usse bahut door</p></div></div>
<p class="sm2">Practice ke baad aur real baatcheet ke baad khud ko rate karo. Therapist aapki rating ko apni rating se match karne mein help karenge.</p>
<h2>Aapke goals aapke hain</h2><div class="note">Kuch log neechi, natural pitch chahte hain. Kuch aisi awaaz jo poora din chale. Kuch group mein sunayi dena chahte hain. <b>Yeh sab achhe goals hain.</b> Therapist aapke saath target decide karenge.</div>''',
 back='''<div class="kicker">Shaabaash</div><h1>Aapne 12 hafte poore kiye</h1>
<p class="lead">Aapki progress jaisi bhi ho, aapne apni awaaz use karne aur bachaane ke real tareeke seekhe hain. Continue karo.</p>
<div class="prog"><div><b>✓</b><span>10 minute ka daily routine continue karo (12A)</span></div><div><b>✓</b><span>Voice care ki aadatein rakho (Week 2)</span></div>
<div><b>✓</b><span>Kharab awaaz wale dino mein apna plan follow karo (12B)</span></div><div><b>✓</b><span>Doubts ke liye follow-up calls book karo</span></div></div>
<h2>Help chahiye?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (hafte ke 7 din) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">Yeh handbook voice practice ki general guide hai. Yeh personal treatment plan nahi hai aur therapist ke sessions ya doctor ki advice ki jagah nahi leti. 4 hafte ya zyada bhaari awaaz, dard, khoon, saans ki dikkat ya gardan mein gaanth ho toh doctor ka check zaroori hai.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. Sirf cover par likhe insaan ke use ke liye. Please copy ya share mat karo.</p>''',
 pb=dict(
  how='''<div class="kicker">Yahan se shuru karo</div><h1>Practice Book kaise use karein</h1>
<p class="lead">Is book mein aap likhte ho <b>kya practice kiya</b> aur <b>awaaz kaisi lagi</b>. Isse aapko apni progress dikhti hai, aur therapist ko aapko guide karne mein help milti hai.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print karo</b><p>Pages print karo, ya PDF app mein un par likho.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Roz: Daily log</b><p>Practice ke baad 2 minute: date, minutes, activities, kitna aasaan (1–5), aapki do ratings (1–9).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: Weekly check</b><p>Hafte ko rate karo, ek jeet, ek real try aur apne sawaal likho.</p></div>
<div class="tile"><div class="ti">📷</div><b>Photo bhejo</b><p>2 pages ki photo <b>+91 99106 71188</b> par WhatsApp karo.</p></div>
<div class="tile"><div class="ti">❓</div><b>Sawaalon ka box</b><p>Doubts aate hi likho. Agle session mein pucho.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Ise sirf aap aur therapist dekhte ho. Honest raho. Koi answer galat nahi.</p></div></div>
<h2>“Kitna aasaan tha?” kaise rate karein</h2><div class="ease">
<div><b>1</b>Bahut mushkil</div><div><b>2</b>Mushkil</div><div><b>3</b>Theek</div><div><b>4</b>Aasaan</div><div><b>5</b>Bahut aasaan</div></div>
<h2>Koi situation aapki awaaz ke liye kitni mushkil hai (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">Effort (1–9) aur target par (1–9) ratings <b>Handbook ke page 5</b> par samjhaayi gayi hain.</div>''',
  gauge=dict(g_aim="Aasaan: 2", g_hard="Bahut mushkil: 9", g_scale="0 = yahan awaaz bilkul aasaan · 10 = yahan awaaz sabse kharab"),
  situations=["Apna naam batana", "Phone calls", "Video calls", "Class / meeting mein jawaab", "Shor wali jagah par baat",
              "Interviews", "Group discussions", "Presentations / lambi baat", "Naye logon se milna", "Lambe din ka end"],
  start='''<div class="kicker">Week 1 se pehle</div><h1>Mera starting point</h1>
<p class="lead">Date: ____________ &nbsp; Honestly bharo. Week 12 mein yahi page phir bharoge aur compare karoge.</p>
<h2>Yahan meri awaaz ke liye kitna mushkil hai? (0–10 par gola)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Avoid karta/karti hoon?</th></tr>%%ROWS%%</table>
<h2>Abhi meri awaaz</h2><p class="sm2">Effort (1–9): ____ &nbsp; Target par (1–9): ____ &nbsp; Voice meter par average pitch (agar use kiya): ______ Hz</p>
<p class="sm2">☐ Bhaari &nbsp;☐ Shaam tak thaki &nbsp;☐ Bahut high &nbsp;☐ Bahut soft &nbsp;☐ Phatti hai &nbsp;☐ Gala saaf karna &nbsp;☐ Dard · ENT check: ☐ Ho gaya (date ______) ☐ Book ☐ Abhi nahi</p>
<h2>Is programme ke liye mere 3 goals</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">Week 12</div><h1>Before vs after</h1>
<p class="lead">Date: ____________ &nbsp; Honestly bharo. Phir apne starting point se compare karo.</p>
<h2>Yahan meri awaaz ke liye kitna mushkil hai? (0–10 par gola)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Avoid karta/karti hoon?</th></tr>%%ROWS%%</table>
<h2>Abhi meri awaaz</h2><p class="sm2">Effort (1–9): ____ &nbsp; Target par (1–9): ____ &nbsp; Voice meter par average pitch (agar use kiya): ______ Hz</p>
<p class="sm2">☐ Bhaari &nbsp;☐ Shaam tak thaki &nbsp;☐ Bahut high &nbsp;☐ Bahut soft &nbsp;☐ Phatti hai &nbsp;☐ Gala saaf karna &nbsp;☐ Dard</p>
<h2>Mere liye kya badla (apne words mein)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="R · A · G", must=("Mera naam", "Mera shehar", "College / company", "Job role", "“Hello, this is …”", "“Thank you”"),
  hide=("Baar-baar gala saaf karna", "Shor ke upar chillana", "Zor se phusphusana", "Ghanton bina break bolna", "Bahut kam paani",
        "Bahut chai / coffee", "Cold mein bahut bolna", "Bolte waqt saans rokna", "Other: __________"),
  lists='''<div class="kicker">Weeks 2, 5, 7</div><h1>Meri lists</h1>
<h2>Meri zor wali aadatein (Week 2): apni tick karo</h2><div class="ticks">%%HIDE%%</div>
<h2>Meri practice ke words aur phrases (Weeks 5–7)</h2><table class="pt"><tr><th>#</th><th>Word ya phrase</th><th>Tool</th><th>Abhi ka colour</th></tr>%%ROWS%%</table>
<h2>Natural awaaz mein mere must-say phrases</h2><table class="pt"><tr><th>Phrase</th><th>Mera</th><th>Aasaan? ☐</th></tr>%%MUST%%</table>''',
  ladder='''<div class="kicker">Weeks 7–11</div><h1>Meri voice ladder</h1>
<p class="lead">8 speaking situations likho, <b>sabse aasaan (1, neeche)</b> se <b>sabse mushkil (8, upar)</b> tak. Har step mein nayi awaaz kam se kam 3 baar use karo. Jab aasaan lage (4 ya kam), upar jao.</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Pehle mushkil (0–10)</th><th>Try 1</th><th>Try 2</th><th>Try 3</th></tr>%%ROWS%%</table>
<div class="note">Example: 1 Akele loud ginti · 2 Family se baat · 3 Dost ko voice note · 4 Counter par order · 5 Shop ko call · 6 Class / team mein bolna · 7 Video call · 8 Mock interview</div>''',
  logcols=("Day", "Date", "Minutes", "Kitna aasaan? (gola)", "Effort 1–9", "Target 1–9", "Aaj ka real try"),
  q="Therapist ke liye mere sawaal",
  check='''<div class="kicker">%%K%%</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>Is hafte meri awaaz ko kitna zor laga?</td><td>%%S1%%</td></tr>
<tr><td>Shaam tak meri awaaz kitni thaki?</td><td>%%S2%%</td></tr>
<tr><td>Maine kitne din practice ki?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>Ek real situation jo maine try ki</h2><table class="pt sit"><tr><td>Maine kya kiya</td><td></td></tr><tr><td>Meri awaaz kaisi thi</td><td></td></tr><tr><td>Agli baar main…</td><td></td></tr></table>
<h2>Is hafte meri jeet (badi ya chhoti)</h2><div class="lines"><div></div></div>
<h2>Therapist ke notes</h2><div class="tbox"></div>
<div class="photo">📷 Is page aur daily log ki photo lo aur <b>+91 99106 71188</b> par WhatsApp karo</div>''',
  special={
   1: '<h2>Is hafte: meri awaaz ka check</h2><p class="sm">Main kya sunta/sunti hoon: ☐ Pitch ☐ Quality ☐ Loudness ☐ Stamina · Zor kahan: ☐ Gardan ☐ Jabda ☐ Gala ☐ Chhaati · ENT check: ☐ Ho gaya ☐ Book</p>',
   2: '<h2>Is hafte: voice care</h2><p class="sm">Roz paani ke glass: ____ · Steam ke din: ____ · Gala saaf karne ki jagah ghoont: ☐ Kam ☐ Kabhi ☐ Aksar · Jis aadat par kaam kiya: ______________</p>',
   3: '<h2>Is hafte: body aur saans</h2><p class="sm">Practice se pehle release: ____ / 7 din · Ek saans mein sabse lambi aasaan ginti: 1 se ____</p>',
   4: '<h2>Is hafte: straw aur humming</h2><p class="sm">Straw hum aasaan? ☐ Abhi nahi ☐ Kabhi ☐ Haan · Glide smooth? ☐ Abhi nahi ☐ Kabhi ☐ Haan · Warm-up ke baad awaaz aasaan? ☐ Nahi ☐ Thodi ☐ Haan</p>',
   5: '<h2>Is hafte: aage ka buzz</h2><p class="sm">Buzz kahan: ☐ Hoth ☐ Naak ☐ Abhi nahi · Buzz ke saath M-phrases: ☐ Abhi nahi ☐ Kabhi ☐ Haan</p>',
   6: '<h2>Is hafte: natural pitch</h2><p class="sm">Purani pitch: ______ Hz · Natural note (“hmm”): ______ Hz · Therapist ne nayi pitch suni? ☐ Haan ☐ Abhi nahi</p>',
   7: '<h2>Is hafte: steady pitch</h2><p class="sm">Meter par average pitch: Day 3 ______ Hz · Day 5 ______ Hz · Jinke saath nayi awaaz use ki: ____ log</p>',
   8: '<h2>Is hafte: easy start aur loudness</h2><p class="sm">Bina jhatke easy start: ☐ Abhi nahi ☐ Kabhi ☐ Haan · Aasaan awaaz ki sabse door doori: ☐ 1 kadam ☐ 2 kadam ☐ Room ☐ Group</p>',
   9: '<h2>Is hafte: expression</h2><p class="sm">Recording mein melody? ☐ Abhi nahi ☐ Zyada-tar ☐ Haan · Ideas ke beech pause: ☐ Abhi nahi ☐ Kabhi ☐ Aksar</p>',
   10: '<h2>Is hafte: calls</h2><p class="sm">Phone calls ki: ____ · Video calls jinmein bola: ____ · Mic / headset set? ☐ Haan ☐ Abhi nahi</p>',
   11: '<h2>Is hafte: interviews aur baat</h2><p class="sm">“Tell me about yourself” recorded? ☐ Haan ☐ Nahi · Mock interviews: ____ · Bina zor sabse lambi baat: ____ minute</p>',
   12: '<h2>Is hafte: routine</h2><p class="sm">10 minute ka routine kiya: ____ / 7 din · Setback plan likha? ☐ Haan ☐ Abhi nahi · Pehli follow-up call book? ☐ Haan ☐ Abhi nahi</p>'},
  end='''<div class="kicker">Week 12 ke baad</div><h1>Agle 6 mahine ka mera plan</h1>
<h2>Mera 10 minute ka daily routine</h2><table class="pt sit"><tr><td>Din ka time</td><td></td></tr><tr><td>2 min: straw ya lip trills</td><td></td></tr>
<tr><td>2 min: humming aur M-words</td><td></td></tr><tr><td>2 min: natural pitch mein ginti</td><td></td></tr><tr><td>2 min: easy start + strong awaaz</td><td></td></tr><tr><td>2 min: melody aur pauses ke saath padhna</td><td></td></tr></table>
<h2>Mera setback plan</h2><table class="pt sit"><tr><td>Kharab awaaz wale din ke signs</td><td></td></tr><tr><td>2 din main kya karunga/karungi</td><td></td></tr><tr><td>Therapist / ENT ko kab bataunga/bataungi</td><td></td></tr></table>
<h2>Meri follow-up calls (6 mahine mein 3–4, sirf doubts)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>Mere sawaal</th><th>Aage kya try karunga/karungi</th></tr>%%ROWS%%</table>'''),
)
