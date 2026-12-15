"""Clear Sounds Handbook + Practice Book, Hinglish edition (Roman Hindi + English), version 1 (15 Dec 2026).
Text only; pictures are in clear_pics.py. Translated from clear_en.py. English practice words stay in English.
Dr. Tanu must check before any client gets it.
"""


def act(**k):
    return k


WEEKS = [
 dict(n=1, title="Apni sounds ko samjho", info=True,
  goal="Pata karo ki <b>kaun si sounds</b> aapke liye unclear hain, aur apne <b>kaan</b> ko sahi aur galat sound ka fark sunna sikhao.",
  why="Aap wahi sound badal sakte ho jo aapko saaf sunayi deti hai. Is hafte aap apni sounds <b>suno, notice karo aur list banao</b>. Muh ki practice agle hafte se.",
  plan=[("Day 1", "Speech sounds, accent vs unclear sounds aur myths wale pages padho", "15"),
        ("Day 2", "1 minute padhte hue aur 1 minute baat karte hue record karo", "10"),
        ("Day 3", "Suno aur jo sounds aur words unclear the, unki list banao", "10"),
        ("Day 4", "1B padho. Therapist ki recording se ear training", "10"),
        ("Day 5", "Apne 20 words judge karo: sahi ya abhi nahi?", "10"),
        ("Day 6", "Ek real baatcheet mein apni sounds notice karo", "10"),
        ("Day 7", "Practice Book Week 1 check + therapist ko photo", "10")],
  ready=["Mujhe pata hai main kin 1–3 sounds par kaam kar raha/rahi hoon", "Model mein mujhe sahi aur galat sound sunayi deti hai",
         "Mere paas 1 minute ki recordings hain"],
  acts=[act(code="1A", title="Sound detective bano",
    want='Aap chahte ho log aapko <b>pehli baar mein samjhein</b>.<br>Par kuch words unclear nikalte hain, aur pata nahi kaun si sound wajah hai.',
    why="Pehle notice kyun? Zyada-tar logon ki bas <b>1–3 sounds</b> par kaam chahiye. Unhe dhoondhne se time aur mehnat bachti hai.",
    wrong="CHHUPAO AUR JALDI BOLO", right="APNI SOUNDS DHOONDHO",
    cap_wrong="Aap tez bolte ho aur kuch words avoid karte ho. Pata nahi kya theek karna hai.",
    cap_right="Aap record karte ho, shaanti se sunte ho aur exact sounds aur words ki list banaate ho.",
    extra='<h2>Common sounds jin par kaam chahiye</h2><table class="info"><tr><th>Sound</th><th>Kya ho sakta hai</th><th>Week</th></tr>'
          '<tr><td><b>S, Z</b></td><td>“Sir” ka “Thir” jaisa lagna (lisp); “zero” → “jero”</td><td>3–4</td></tr>'
          '<tr><td><b>SH (श)</b></td><td>“ship” → “sip”, शहर → सहर</td><td>4</td></tr>'
          '<tr><td><b>F, V, W</b></td><td>“fan” → “phan”; “vest” ↔ “west”</td><td>5</td></tr>'
          '<tr><td><b>TH</b></td><td>“three” → “tree”; “this” → “dis”</td><td>6</td></tr>'
          '<tr><td><b>R, र, L</b></td><td>“red” → “wed”; र unclear; R aur L mix</td><td>7–8</td></tr></table>',
    steps=["Ek chhota article padhte hue apni <b>1 minute</b> recording karo.",
           "Apne din ke baare mein baat karte hue <b>1 minute</b> record karo.",
           "Ek baar suno. Jo bhi word <b>unclear</b> laga, likho.",
           "Dekho unmein <b>kaun si sound</b> common hai (S? R? TH?). Apni 1–3 sounds par gola lagao.",
           "Unhe <b>Practice Book</b> mein likho. Therapist confirm karenge."],
    feel="Apni awaaz sunna ajeeb lag sakta hai. Coach ki tarah apne saath naram raho.",
    time="10 minute<br>din mein ek baar", rep="Roz 1 chhoti<br>recording",
    stop="Sunkar bahut bura lage. Break lo aur therapist ko batao.",
    ladder=[("Akele", "recording suno"), ("Akele", "padhte waqt notice karo"), ("Family", "ek baatcheet mein"), ("Bahar", "ek real baatcheet mein")],
    mistakes=[("“Meri speech bahut kharab hai.”", "Exact bolo: “Mera S, TH jaisa nikalta hai.”"),
              ("Ek saath har sound theek karna", "Therapist ke saath 1–3 sounds chuno")],
    challenge="Aaj ek word notice karo jo kisi ne dobara bolne ko kaha. Usmein kaun si sound thi?"),
   act(code="1B", title="Kaan ko train karo",
    want='Aap sound <b>sahi bolna</b> chahte ho.<br>Par aapko hamesha apni sound aur sahi sound ka fark <b>sunayi</b> nahi deta.',
    why="Ear training kyun? Classic speech therapy kaan se shuru hoti hai: jab aap fark achhe se sun paate ho, toh muh jaldi seekhta hai.",
    wrong="FARK SUNAYI NAHI DETA", right="FARK SUNO",
    cap_wrong="Dono sounds aapko ek jaisi lagti hain, isliye pata nahi chalta sahi bola ya nahi.",
    cap_right="Aapko sahi aur galat sound saaf sunayi deti hai aur aap apni speech judge kar paate ho.",
    steps=["Therapist ki <b>model recording</b> chalao (sahi vs galat).",
           "Aankhein band karke suno. Har ek ke liye <b>“sahi”</b> ya <b>“galat”</b> bolo.",
           "10 mein se score do. Jab tak <b>9 ya 10</b> na aaye, dohraao.",
           "Ab <b>apne</b> recorded words judge karo: sahi ya abhi nahi?",
           "Score <b>Practice Book</b> mein tick karo."],
    feel="Sunne ka game jaisa. Shaant focus.",
    time="5–10 minute<br>roz", rep="20 baar sunna",
    stop="Frustration ho. Ruko aur kal phir try karo.",
    ladder=[("Model", "therapist ka sahi vs galat"), ("Words", "words ke jode"), ("Aapke words", "aapki recording"), ("Live", "baat karte waqt notice")],
    mistakes=[("Doosre kaam karte hue sunna", "Aankhein band karo aur focus karo"),
              ("Jaldi judge karna", "Decide karne se pehle do baar suno")],
    challenge="Apne 10 recorded words judge karo aur score likho.")]),

 dict(n=2, title="Aapka mouth map",
  goal="Muh ki woh <b>jagahein</b> seekho jahan sounds banti hain, aur feel karo ki jeebh, hoth aur daant kahan jaate hain.",
  why="Har sound ki ek jagah hoti hai. Jagahein feel kar paoge toh aage ke hafton ke instructions (“jeebh ki nok upar ke daanton ke peeche”) follow karna aasaan hoga.",
  plan=[("Day 1", "2A padho. Mirror aur jeebh se 7 jagahein dhoondho", "10"),
        ("Day 2", "Upar ke daanton ke peeche ka ridge feel karo: t, d, n bolo", "10"),
        ("Day 3", "Jeebh ka peechla hissa feel karo: k, g bolo", "10"),
        ("Day 4", "2B padho. t, d, n, l, k par halka touch", "10"),
        ("Day 5", "Mirror practice: 10 sounds par hoth, daant aur jeebh", "10"),
        ("Day 6", "Family member ko dikhao 3 sounds kahan banti hain", "10"),
        ("Day 7", "Practice Book Week 2 check + therapist ko photo", "10")],
  ready=["Main mouth map ki 7 jagahein point kar sakta/sakti hoon", "Mujhe upar ke daanton ke peeche ka ridge feel hota hai",
         "Main t, n, l aur k halke touch se bol sakta/sakti hoon"],
  acts=[act(code="2A", title="Muh mein jagahein dhoondho",
    want='Aap jeebh ko <b>sahi jagah</b> rakhna chahte ho.<br>Par muh ke andar jeebh kya kar rahi hai, feel karna mushkil hai.',
    why="Map kyun? Sounds tab banti hain jab hoth, daant aur jeebh alag jagahon ko chhoote ya unke paas aate hain. Naam pata ho toh practice saaf hoti hai.",
    wrong="KOI MAP NAHI", right="MOUTH MAP",
    cap_wrong="Pata nahi jeebh kahan hai, toh aap andaaza lagaate ho.",
    cap_right="1 hoth · 2 daant · 3 ridge · 4 taalu · 5 naram taalu · 6 jeebh ki nok · 7 jeebh ka peechla hissa.",
    steps=["<b>Mouth map</b> dekho. Har jagah apne muh mein dhoondho.",
           "<b>Mirror</b> use karo. Hoth, daant aur jeebh ki nok dekho.",
           "Jeebh ki nok se <b>ridge</b> chhuo (upar ke daanton ke theek peeche ka khurdara hissa).",
           "Jeebh ko <b>taalu</b> par peeche ki taraf slide karo. Peeche naram hota feel karo.",
           "<b>“t, k, p”</b> bolo. Feel karo har ek kaun si jagah use karta hai."],
    feel="Curious aur relaxed. Aap explore kar rahe ho, test nahi.",
    time="5–10 minute<br>roz", rep="Har jagah 3 baar",
    stop="Jabde ya muh mein dard ho. Ruko aur therapist ko batao.",
    ladder=[("Dekho", "mirror"), ("Feel", "har jagah par jeebh"), ("Sounds", "t, k, p"), ("Words", "top, cap, pick")],
    mistakes=[("Muh bahut zyada kholna", "Normal, relaxed khulna"),
              ("Map mein jaldbaazi", "Ek baar mein ek jagah")],
    challenge="Ghar mein kisi ko dikhao “t” aur “k” kahan bante hain."),
   act(code="2B", title="Real sounds se jagahein feel karo",
    want='Aap jeebh par <b>control</b> chahte ho.<br>Par videos wali tongue exercises se speech badalti nahi lagti.',
    why="Real sounds kyun? Research reviews mein yeh <b>nahi</b> dikha ki bina speech ki tongue workouts (phoonkna, chaatna, dhakelna) se speech sounds sudharti hain. <b>Sounds ki hi</b> practice behtar kaam karti hai, isliye hum t, n, l, k se jagahein feel karte hain.",
    wrong="ZOR SE DABAANA", right="HALKA, EXACT TOUCH",
    cap_wrong="Jeebh zor se dabti aur phailti hai. Sounds bhaari aur unclear.",
    cap_right="Jeebh ki nok ek exact jagah halke se chhooti hai. Sounds crisp.",
    steps=["Halke se <b>“t-t-t”</b> bolo. Nok ko ridge par tap karte feel karo.",
           "<b>“nnn”</b> aur <b>“lll”</b> bolo. Nok ko ridge par tikte feel karo.",
           "<b>“k-k-k”</b> bolo. Jeebh ka peechla hissa naram taalu ko chhoota feel karo.",
           "<b>“p-p-p”</b> bolo. Sirf hoth chhoote feel karo.",
           "Tez par halka badlo: <b>“t-k, t-k, p-t-k”</b>."],
    feel="Halka aur quick, jaise phone screen par tap.",
    time="5 minute<br>din mein do baar", rep="Har sound 10 baar",
    stop="Jabda thak jaaye. Aaram karo.",
    ladder=[("Sounds", "t · n · l · k · p"), ("Syllables", "ta · na · la · ka · pa"), ("Words", "ten · no · love · cup · pen"), ("Tez", "p-t-k dheere se tez")],
    mistakes=[("Saaf bolne ke liye zor se dabaana", "Saaf sounds exact, halke touch se aati hain"),
              ("Bina speech ki tongue workouts", "Uski jagah sounds practice karo")],
    challenge="“pa-ta-ka” 5 baar dheere, phir thoda tez bolo, halka rehte hue.")]),

 dict(n=3, title="S ki sound",
  goal="<b>Saaf S</b> bolo: jeebh ki nok upar ke daanton ke <b>peeche</b> (beech mein nahi), jeebh ke side upar, hawa beech se.",
  why="S sabse common sound hai jis par kaam chahiye (“lisp”). Agar S aapki sound nahi hai, toh therapist is hafte aapki apni sound ki extra practice de sakte hain.",
  plan=[("Day 1", "3A padho. Mirror: daant lagbhag band, nok daanton ke peeche", "10"),
        ("Day 2", "Lamba “sssss” 10 baar. Sound X-ray se check karo", "10"),
        ("Day 3", "Words ki shuruaat mein S: sun, sir, seven", "10"),
        ("Day 4", "3B padho. Beech aur end mein S: missing, bus", "10"),
        ("Day 5", "S blends: stop, spoon, sky, school", "15"),
        ("Day 6", "Sentences mein S; kisi ko saaf “Sir” bolo", "10"),
        ("Day 7", "Practice Book Week 3 check + therapist ko photo", "10")],
  ready=["Main 5 second tak saaf “sssss” pakad sakta/sakti hoon", "10 mein se 8 words mein S sahi bolta/bolti hoon",
         "Meri jeebh daanton ke peeche rehti hai"],
  acts=[act(code="3A", title="Saaf S: jeebh daanton ke peeche",
    want='Aap <b>“Sir”</b> bolna chahte ho.<br>Par woh <b>“Thir”</b> jaisa nikalta hai.',
    why="Kyun? Jeebh ki nok <b>daanton ke beech</b> aa jaati hai, isliye hawa tez “s” ki jagah “th” banaati hai.",
    wrong="JEEBH DAANTON KE BEECH", right="JEEBH DAANTON KE PEECHE",
    cap_wrong="Jeebh ki nok daanton ke beech se bahar aati hai. “th” jaisa lagta hai.",
    cap_right="Nok upar ke daanton ke peeche rehti hai. Hawa chhoti naali se sssss karti hai.",
    steps=["Thoda smile karo. Daant <b>lagbhag band</b> karo (chhota gap).",
           "Jeebh ki nok upar ke saamne ke daanton ke <b>theek peeche</b> rakho. Daanton ko mat chhuo.",
           "Jeebh ke <b>side</b> upar ke side wale daanton ko chhooen (cup jaisa).",
           "Beech se hawa ki patli dhaar chhodo: <b>“sssss”</b>, saanp jaisi.",
           "<b>Mirror</b> mein check karo: daanton ke beech jeebh na dikhe."],
    feel="Saamne ke daanton par tez, patli sssss. Hawa se jeebh ki nok thandi lagti hai.",
    time="5 minute<br>din mein 3 baar", rep="10 lambe “sssss”",
    stop="Jabda zor se bhincha ho. Relax karo aur chhota gap rakho.",
    ladder=[("Sound", "sssss (5 second)"), ("Syllables", "sa · see · so · sue"), ("Words", "sun · sir · seven · sit"), ("Phrases", "See you soon · Sit, sir")],
    mistakes=[("Daant kas ke bhinchna", "Chhota, relaxed gap"),
              ("Jeebh daanton ke peeche chhoo rahi", "Theek peeche, chhoona nahi")],
    challenge="Aaj kisi ko saaf “Yes, sir” bolo."),
   act(code="3B", title="Word ke har hisse mein S",
    want='Ab aap S <b>akele</b> bol lete ho.<br>Par word ke beech ya end mein, aur “st” jaise blends mein, woh phisal jaata hai.',
    why="Positions kyun? Har position mein jeebh ko alag sound se S mein jaana padta hai. Shuruaat, beech, end aur blends ki practice se poora control banta hai.",
    wrong="SIRF SHURUAAT MEIN", right="HAR JAGAH",
    cap_wrong="“sun” mein S saaf, par “bus” ya “stop” mein phisalta hai.",
    cap_right="S shuruaat, beech, end aur blends mein saaf.",
    extra='<h2>Practice list</h2><table class="info"><tr><th>Shuruaat</th><th>Beech</th><th>End</th><th>Blends</th></tr>'
          '<tr><td>sun, sir, seven, soap, city</td><td>missing, lesson, basic, policy</td><td>bus, yes, class, price, nice</td><td>stop, spoon, sky, school, small, slow</td></tr>'
          '<tr><td>sab, saal, seedha</td><td>asal, basna</td><td>bas, das, paas</td><td>school, station</td></tr></table>',
    steps=["Warm up: <b>“sssss”</b> 5 baar, jeebh daanton ke peeche.",
           "Shuruaat wale words: <b>sun, sir, seven</b>. S ko thoda kheencho: “ssun”.",
           "Beech wale words: <b>missing, lesson</b>. S par dheeme ho.",
           "End wale words: <b>bus, yes, class</b>. Saaf sssss par khatam karo.",
           "Blends: <b>stop, spoon, sky, school</b>. Pehle S, phir agli sound."],
    feel="Har position mein wahi tez sssss.",
    time="10 minute<br>roz", rep="Har position 10 words",
    stop="10 mein se 5 se kam sahi aa rahe hon. Ek step peeche jao.",
    ladder=[("Shuruaat", "sun, sir"), ("Beech", "missing, lesson"), ("End", "bus, class"), ("Blends", "stop, school, sky")],
    mistakes=[("S par jaldbaazi", "S par thoda dheeme ho"),
              ("Sirf aasaan words", "Apne real words lo: naam, jagahein")],
    challenge="Aaj ek real baatcheet mein 5 S-words saaf bolo.")]),

 dict(n=4, title="Z aur SH",
  goal="<b>Z</b> ko awaaz on wale S ki tarah bolo (J nahi), aur <b>SH (श)</b> ko jeebh thoda peeche aur hoth gol karke.",
  why="Z aur SH, S ke kareebi rishtedaar hain. S saaf ho gaya toh Z aur SH aasaan hain. Bahut Indian speakers Z ko J jaisa (“jero”) bolte hain ya स aur श mix karte hain; dono practice se badal sakte hain.",
  plan=[("Day 1", "4A padho. Gale par haath: “sss” (off) phir “zzz” (on)", "10"),
        ("Day 2", "Z words: zero, zoo, zone, busy, size", "10"),
        ("Day 3", "Z vs J jode: zoo/Jew, zip/jip. Sound X-ray se check", "10"),
        ("Day 4", "4B padho. Gol hothon se SH: “shhh”", "10"),
        ("Day 5", "S vs SH jode: sip/ship, see/she, सहर/शहर", "15"),
        ("Day 6", "Sentences mein Z aur SH, phir ek real baatcheet", "10"),
        ("Day 7", "Practice Book Week 4 check + therapist ko photo", "10")],
  ready=["Z par mujhe awaaz on hoti feel hoti hai", "Main “zero” bol sakta/sakti hoon (“jero” nahi)",
         "Main “sip” aur “ship” ka fark sun aur bol sakta/sakti hoon"],
  acts=[act(code="4A", title="Z = S + awaaz on",
    want='Aap <b>“zero”</b> bolna chahte ho.<br>Par woh <b>“jero”</b> jaisa nikalta hai.',
    why="Kyun? J mein jeebh taalu ko <b>chhookar</b> hawa rokti hai. Z mein jeebh S ki jagah rehti hai (chhooti nahi) aur <b>awaaz</b> bhinbhinaati hai.",
    wrong="JEEBH CHHOOTI HAI (J)", right="S KI JAGAH + AWAAZ (Z)",
    cap_wrong="Jeebh taalu ko chhooti hai. Rukna, phir jhatka: “j”.",
    cap_right="Jeebh S ki jagah, chhooti nahi. Sssss + awaaz: “zzz”.",
    steps=["Lamba <b>“sssss”</b> karo. Jeebh daanton ke peeche.",
           "Gale par haath rakho. Jeebh hilaaye bina <b>awaaz on karo</b>.",
           "Aapko <b>“zzzzz”</b> milega, madhumakkhi jaisa. Gale mein buzz feel karo.",
           "<b>Sound X-ray</b> mein check: upar sssss + neeche buzz ki patti.",
           "Jode: <b>zoo / Jew, zip / jip, zone / Joan</b>. Fark feel karo."],
    feel="Bhinbhinaati sssss. Jeebh kabhi taalu nahi chhooti.",
    time="5 minute<br>din mein 3 baar", rep="10 “zzz” + 10 words",
    stop="Jeebh baar-baar chhoo rahi ho. Lambe “sss” par lauto aur dheere awaaz jodo.",
    ladder=[("Sound", "sss → zzz"), ("Words", "zero · zoo · zone · size · busy"), ("Phrases", "zero to six · a busy zone"), ("Sentences", "My zone is busy.")],
    mistakes=[("Z ke liye taalu chhoona", "S wali position rakho; bas awaaz jodo"),
              ("Bina awaaz Z (S jaisa lagta hai)", "Gale par haath: buzz feel karo")],
    challenge="Aaj numbers bolte waqt (phone number, price) “zero” 5 baar saaf bolo."),
   act(code="4B", title="SH (श) vs S (स)",
    want='Aap <b>“ship”</b> ya <b>शहर</b> bolna chahte ho.<br>Par woh <b>“sip”</b> ya <b>सहर</b> jaisa nikalta hai.',
    why="Kyun? SH mein jeebh S ki jagah se <b>thoda peeche</b> jaati hai aur hoth <b>gol hokar aage</b> aate hain. Isse neechi, naram “shh” banti hai.",
    wrong="S (TEZ)", right="SH (NARAM)",
    cap_wrong="Jeebh S ki jagah, hoth flat: tez “sss”.",
    cap_right="Jeebh thoda peeche, hoth gol: naram “shhh”, jaise “chup raho please”.",
    steps=["<b>“sssss”</b> bolo. Phir jeebh <b>thoda peeche</b> slide karo.",
           "Hoth gol karo aur thoda <b>aage</b> dhakelo.",
           "Phoonko: <b>“shhhh”</b>, jaise kisi ko chup karaate ho.",
           "<b>Sound X-ray</b> mein check: SH, S se neechi patti dikhata hai.",
           "Jode: <b>sip / ship, see / she, सहर / शहर</b>."],
    feel="S daanton par tez lagta hai. SH naram aur chauda, gol hothon ke saath.",
    time="5 minute<br>din mein 3 baar", rep="10 “shhh” + 10 jode",
    stop="Dono ab bhi ek jaise lagein. In jodon ke saath ear training (1B) par lauto.",
    ladder=[("Sound", "sss ↔ shhh"), ("Jode", "sip/ship · see/she"), ("Words", "shop · fresh · station · shahar · shaam"), ("Sentences", "She sells fresh fish.")],
    mistakes=[("SH ke liye flat hoth", "Hoth gol karke aage"),
              ("Jeebh bahut peeche le jaana", "S ki jagah se bas thoda peeche")],
    challenge="Aaj baatcheet mein 3 SH words (shop, sure, station, shaam) saaf bolo.")]),

 dict(n=5, title="F, V aur W",
  goal="<b>F</b> ko upar ke daant neeche ke hoth par rakh kar bolo (“Ph” nahi), aur <b>V</b> aur <b>W</b> ko alag karo.",
  why="Bahut Hindi speakers F ko फ jaisa (hoth popping) bolte hain aur V-W mix karte hain, kyunki Hindi mein dono ke liye व hai. Yeh common hai, aur saaf English ka hissa hai, disorder ka sign nahi. Agar kaam ya interviews ke liye zaroori hai, toh seekhna aasaan hai.",
  plan=[("Day 1", "5A padho. Mirror: upar ke daant neeche ke hoth par, “fffff”", "10"),
        ("Day 2", "F words: fan, five, first, office, laugh", "10"),
        ("Day 3", "F vs Ph jode: fan/pan, fine/pine", "10"),
        ("Day 4", "5B padho. V = awaaz wala F; W = gol hoth", "10"),
        ("Day 5", "V vs W jode: vest/west, vine/wine", "15"),
        ("Day 6", "Sentences mein F, V, W aur ek real baatcheet", "10"),
        ("Day 7", "Practice Book Week 5 check + therapist ko photo", "10")],
  ready=["Main daant hoth par rakh kar “fffff” pakad sakta/sakti hoon", "Main “five” aur “office” naram F se bolta/bolti hoon",
         "Main “vest” aur “west” alag bol sakta/sakti hoon"],
  acts=[act(code="5A", title="F, Ph nahi",
    want='Aap <b>“fan”</b> bolna chahte ho.<br>Par woh hothon ke pop ke saath <b>“phan”</b> jaisa nikalta hai.',
    why="Kyun? फ / Ph mein dono hoth dabkar phat-te hain. F mein <b>upar ke daant neeche ke hoth par halke tikte</b> hain aur hawa smooth behti hai. Koi pop nahi.",
    wrong="HOTH POP (PH)", right="DAANT HOTH PAR (F)",
    cap_wrong="Dono hoth dabkar khulte hain: hawa ka pop.",
    cap_right="Upar ke daant neeche ke hoth par. Naram, steady hawa.",
    steps=["<b>Mirror</b> dekho. <b>Upar ke daant</b> halke se <b>neeche ke hoth</b> par rakho.",
           "Upar ka hoth upar aur raaste se hata rakho.",
           "Halke phoonko: <b>“fffff”</b>. Jitni saans hai utna chal sakta hai.",
           "Words: <b>fan, five, first, food</b>. Lambe “ffff-an” se shuru karo.",
           "Jode: <b>fan / pan, fine / pine, fast / past</b>."],
    feel="Hoth par naram, steady sssss jaisi hawa. Hoth kabhi pop nahi karte.",
    time="5 minute<br>din mein 3 baar", rep="10 “ffff” + 10 words",
    stop="Neeche ka hoth dukhe. Halka touch.",
    ladder=[("Sound", "fffff"), ("Words", "fan · five · food · office · laugh"), ("Phrases", "five fans · a free form"), ("Sentences", "I work in a finance office.")],
    mistakes=[("Hoth zor se kaatna", "Daant hoth par halke tikte hain"),
              ("Pehle hawa rokna", "F shuru se behta hai, pop nahi")],
    challenge="Aaj numbers mein “five” aur “fifty” saaf bolo."),
   act(code="5B", title="V vs W",
    want='Aap <b>“very well”</b> bolna chahte ho.<br>Par V aur W ek jaise lagte hain: “wery vell”.',
    why="Kyun? V, F ki tarah (daant hoth par) <b>awaaz on</b> ke saath banta hai. W <b>gol hothon</b> se banta hai, daant nahi chhoote.",
    wrong="V KE LIYE GOL HOTH", right="V KE LIYE DAANT HOTH PAR",
    cap_wrong="W: “oo” jaise gol hoth. Daant hoth par nahi.",
    cap_right="V: upar ke daant neeche ke hoth par, awaaz bhinbhinaati.",
    steps=["<b>“fffff”</b> karo: daant hoth par.",
           "Bina hile <b>awaaz on karo</b>: <b>“vvvvv”</b>. Hoth par buzz feel karo.",
           "V words: <b>very, van, video, seven</b>. Har baar daant hoth par.",
           "Ab W: hoth “oo” jaise gol karke kholo: <b>“oo-west”, “win”, “well”</b>.",
           "Jode: <b>vest / west, vine / wine, vet / wet</b>."],
    feel="V hoth par buzz karta hai. W gol hothon se smooth glide hai.",
    time="5 minute<br>din mein 3 baar", rep="10 V + 10 W + 10 jode",
    stop="Confusion ho. Ek din sirf V, phir W practice karo.",
    ladder=[("Sounds", "vvv · oo-w"), ("Jode", "vest/west · vine/wine"), ("Words", "very · video · when · always"), ("Sentences", "We have a very good view.")],
    mistakes=[("W ke liye daant hoth par", "W sirf gol hoth use karta hai"),
              ("V bina awaaz (F jaisa)", "Buzz feel karo")],
    challenge="Aaj kisi ko saaf “very well” bolo.")]),

 dict(n=6, title="TH ki sounds",
  goal="English <b>TH</b> ko jeebh ki nok halke se daanton ke <b>beech</b> rakh kar bolo: “think” mein naram TH, “this” mein awaaz wala TH.",
  why="Hindi mein exact TH nahi hai, isliye bahut speakers “three” ki jagah “tree” ya “this” ki jagah “dis” bolte hain. Yeh accent feature hai, disorder nahi. Kaam ya interviews ke liye chahiye toh yeh seekhne mein aasaan sounds mein se hai.",
  plan=[("Day 1", "6A padho. Mirror: jeebh ki nok halke se daanton ke beech", "10"),
        ("Day 2", "Naram TH words: think, three, thank, birthday", "10"),
        ("Day 3", "TH vs T jode: three/tree, thin/tin", "10"),
        ("Day 4", "6B padho. Awaaz wala TH: the, this, that, mother", "10"),
        ("Day 5", "TH vs D jode: they/day, then/den", "15"),
        ("Day 6", "Sentences mein TH aur ek real baatcheet", "10"),
        ("Day 7", "Practice Book Week 6 check + therapist ko photo", "10")],
  ready=["Main naram TH se “thank you” bol sakta/sakti hoon", "Main “three” bolta/bolti hoon, “tree” nahi",
         "Main awaaz wale TH se “this” aur “that” bol sakta/sakti hoon"],
  acts=[act(code="6A", title="TH jaise “think” mein",
    want='Aap <b>“three”</b> bolna chahte ho.<br>Par woh <b>“tree”</b> jaisa nikalta hai.',
    why="Kyun? T mein jeebh <b>ridge par dabkar</b> hawa rokti hai. TH mein jeebh ki nok <b>halke se daanton ke beech</b> tikti hai aur hawa uske upar se behti hai.",
    wrong="T: JEEBH RIDGE PAR", right="TH: JEEBH DAANTON KE BEECH",
    cap_wrong="Jeebh daanton ke peeche ridge par tap karti hai: sakht “t”.",
    cap_right="Jeebh ki nok halke se daanton ke beech jhaankti hai. Upar se naram hawa.",
    steps=["<b>Mirror</b> dekho. Jeebh ki nok daanton ke <b>beech halke se</b> rakho.",
           "Halke phoonko: <b>“thhhh”</b>. Hawa jeebh ke upar se behti hai.",
           "Pakdo, phir vowel jodo: <b>“thhh-ink”, “thhh-ree”</b>.",
           "Words: <b>think, three, thank, Thursday, birthday</b>.",
           "Jode: <b>three / tree, thin / tin, thank / tank</b>."],
    feel="Jeebh ki nok par naram hawa. Koi tap ya pop nahi.",
    time="5 minute<br>din mein 3 baar", rep="10 “thhh” + 10 words",
    stop="Jeebh kat jaaye. Touch halka karo.",
    ladder=[("Sound", "thhh"), ("Words", "think · three · thank · month"), ("Jode", "three/tree · thin/tin"), ("Sentences", "Thank you for the three things.")],
    mistakes=[("Jeebh bahut bahar nikaalna", "Bas nok, halke se"),
              ("T jaisa tap karna", "Hawa behne do, roko mat")],
    challenge="Aaj 5 baar naram TH se “Thank you” bolo."),
   act(code="6B", title="TH jaise “this” mein",
    want='Aap <b>“this one”</b> bolna chahte ho.<br>Par woh <b>“dis one”</b> jaisa nikalta hai.',
    why="Kyun? Awaaz wala TH “think” jaisi hi jeebh position hai, par <b>awaaz on</b> hoti hai. D mein jeebh ridge par tap karti hai.",
    wrong="D: JEEBH RIDGE PAR", right="AWAAZ WALA TH",
    cap_wrong="Jeebh ridge par tap karti hai: “dis”, “dat”.",
    cap_right="Jeebh ki nok daanton ke beech, awaaz bhinbhinaati: “this”, “that”.",
    steps=["Naram <b>“thhhh”</b> karo (jaise think mein).",
           "<b>Awaaz on karo</b>: jeebh ki nok par buzz feel hoga.",
           "Words: <b>the, this, that, they, mother, weather</b>.",
           "Phrases: <b>“this one”, “that day”, “the other”</b>.",
           "Jode: <b>day / they, den / then, dare / there</b>."],
    feel="Jeebh ki nok daanton ke beech, bhinbhinaati naram sound.",
    time="5 minute<br>din mein 3 baar", rep="10 words + 10 jode",
    stop="Bahut zabardasti lage. Is hafte sirf dheemi speed par practice.",
    ladder=[("Sound", "thhh → awaaz ke saath"), ("Words", "the · this · that · they"), ("Phrases", "this one · the other"), ("Sentences", "They said that this is better.")],
    mistakes=[("“the” mein bhool jaana", "“the” sabse common word hai: iski practice karo"),
              ("Tez speech mein overdo karna", "Normal speed mein halka aur quick")],
    challenge="Aaj ek baatcheet mein “this” aur “that” saaf use karo.")]),

 dict(n=7, title="R ki sound",
  goal="Saaf <b>English R</b> (jeebh upar, chhooti nahi, hoth kaam nahi karte) aur saaf <b>Hindi र</b> (ek quick tap) bolo.",
  why="R badalne mein sabse mushkil sounds mein se hai. Teens aur young adults par research dikhati hai ki bahut saare chhote, sahi practice turns aur visual feedback se yeh sudhar sakta hai. Sabar rakho: R aksar doosri sounds se zyada time leta hai.",
  plan=[("Day 1", "7A padho. “ee” ya “la” se R ki position dhoondho", "10"),
        ("Day 2", "Lamba “rrr” (English): jeebh upar, chhooti nahi", "10"),
        ("Day 3", "R words: red, run, right, around", "10"),
        ("Day 4", "7B padho. Hindi र: ek quick tap: रा, रे, री", "10"),
        ("Day 5", "र words: राम, रात, बारह, चार", "15"),
        ("Day 6", "Sentences mein R aur र; record karke therapist ko bhejo", "10"),
        ("Day 7", "Practice Book Week 7 check + therapist ko photo", "10")],
  ready=["Main 3 second tak saaf English “rrr” pakad sakta/sakti hoon", "10 mein se 7 baar “red” bolta/bolti hoon (“wed” nahi)",
         "Mera Hindi र ek quick tap hai"],
  acts=[act(code="7A", title="English R",
    want='Aap <b>“red”</b> bolna chahte ho.<br>Par woh <b>“wed”</b> ya kamzor, unclear R jaisa nikalta hai.',
    why="Kyun? Agar <b>hoth</b> kaam karein toh R, W jaisa lagta hai. Saaf R ke liye <b>jeebh</b> muh ke andar upar uthti hai (nok upar ya jeebh guchha) par taalu ko <b>chhooti nahi</b>, aur side peeche ke daanton ko chhoote hain.",
    wrong="HOTH KAAM KARTE HAIN", right="JEEBH UPAR, CHHOOTI NAHI",
    cap_wrong="Hoth aage, jeebh neeche: “w” jaisa lagta hai.",
    cap_right="Jeebh upar, taalu ke paas par chhooti nahi. Side peeche ke daanton ko chhoote hain.",
    steps=["<b>“la”</b> bolo. Ab jeebh ki nok thoda <b>peeche</b> slide karo taaki <b>chhooe nahi</b>.",
           "Jeebh ke <b>side</b> upar ke peeche ke daanton se lage rakho.",
           "Awaaz on karo: <b>“rrrr”</b>. Hoth relaxed, gol nahi.",
           "Words: <b>red, run, right, ring</b>. Lambe “rrr-ed” se shuru karo.",
           "Jode: <b>wed / red, wing / ring, white / right</b>."],
    feel="Muh ke andar buzz, jeebh upar uthi hui. Hoth loose.",
    time="5–10 minute<br>din mein 3 baar", rep="10 “rrr” + 10 words",
    stop="Jeebh ya jabda thake ya tight ho. Aaram karo. R mein time lagta hai.",
    ladder=[("Sound", "rrr (3 second)"), ("Syllables", "ra · ree · roo"), ("Words", "red · right · around · carry"), ("Sentences", "Run around the red room.")],
    mistakes=[("Hoth gol karna", "Hoth relax; kaam jeebh karti hai"),
              ("Taalu chhoona", "Paas, par chhoona nahi")],
    challenge="10 R-words record karke feedback ke liye therapist ko bhejo."),
   act(code="7B", title="Hindi र: ek quick tap",
    want='Aap <b>राम, बारह, चार</b> jaise words mein saaf <b>र</b> chahte ho.<br>Par woh ल jaisa, naram English R jaisa, ya gayab ho jaata hai.',
    why="Kyun? Hindi र jeebh ki nok ka ridge par <b>ek quick tap</b> hai, jaise word ke beech bahut tez “d”. Yeh English R se alag hai.",
    wrong="TAP NAHI", right="EK QUICK TAP",
    cap_wrong="Jeebh tap nahi karti, ya ल ki tarah tik jaati hai.",
    cap_right="Jeebh ki nok upar jhatak kar ridge par ek baar bahut tez tap karti hai.",
    steps=["Tez <b>“ta-da, ta-da”</b> bolo. Nok ko ridge par tap karte feel karo.",
           "<b>“bada”</b> bahut tez bolo: d, र jaisa tap ban jaata hai.",
           "Syllables: <b>रा, रे, री, रो</b>. Har ek ek quick tap.",
           "Words: <b>राम, रात, बारह, चार, घर</b>.",
           "Sentence: <b>“Mera ghar baarah number par hai.”</b>"],
    feel="Halka, quick jhatka. Lamba buzz nahi.",
    time="5 minute<br>din mein 3 baar", rep="10 syllables + 10 words",
    stop="Yeh lamba rolled “rrrr” ban jaaye. Ek tap kaafi hai.",
    ladder=[("Tap", "tez ta-da"), ("Syllables", "रा · रे · री · रो"), ("Words", "राम · बारह · चार · घर"), ("Sentences", "Mera ghar baarah number par hai.")],
    mistakes=[("Jeebh ridge par tikaana (ल jaisa)", "Tap karo aur chhodo"),
              ("Hindi words mein English R", "Hindi र ek tap hai")],
    challenge="Aaj apna address ya phone number Hindi mein saaf र ke saath bolo.")]),

 dict(n=8, title="L ki sound, aur R vs L",
  goal="Saaf <b>L</b> bolo (nok ridge par, hawa sides se), aur words mein <b>R aur L</b> alag rakho.",
  why="L mein jeebh ki nok ridge chhooti hai aur awaaz sides se behti hai. Jab R aur L dono alag feel hone lagein, toh unhe saath-saath practice karna unhe alag rakhne mein help karta hai.",
  plan=[("Day 1", "8A padho. Nok ridge par: “lllll”", "10"),
        ("Day 2", "Shuruaat mein L: light, love, late", "10"),
        ("Day 3", "End mein L: ball, school, feel", "10"),
        ("Day 4", "8B padho. R vs L jode: right/light, road/load", "10"),
        ("Day 5", "20 jode record karo. Khud ko score do", "15"),
        ("Day 6", "Sentences mein R aur L aur ek real baatcheet", "10"),
        ("Day 7", "Practice Book Week 8 check + therapist ko photo", "10")],
  ready=["Main saaf “lll” pakad sakta/sakti hoon", "Main words ki shuruaat aur end mein L bolta/bolti hoon",
         "10 mein se 8 R vs L jode sahi"],
  acts=[act(code="8A", title="Saaf L",
    want='Aap <b>“light”</b> ya <b>“school”</b> saaf bolna chahte ho.<br>Par L kamzor hai, ya R ya W jaisa lagta hai.',
    why="Kyun? L mein jeebh ki nok <b>ridge chhooti</b> hai aur wahin rehti hai, jabki awaaz jeebh ke <b>sides se</b> bahar behti hai.",
    wrong="JEEBH CHHOOTI NAHI", right="NOK RIDGE PAR",
    cap_wrong="Jeebh ki nok bina chhooe upar rehti hai: R jaisa lagta hai.",
    cap_right="Nok ridge chhooti hai. Awaaz sides se behti hai.",
    steps=["Jeebh ki nok upar ke daanton ke peeche <b>ridge</b> par rakho.",
           "Wahin rakh kar awaaz on karo: <b>“lllll”</b>.",
           "Awaaz jeebh ke <b>sides se</b> behti feel karo.",
           "Shuruaat wale words: <b>light, love, late, lunch</b>.",
           "End wale words: <b>ball, school, feel, hotel</b>. End mein nok chhooe."],
    feel="Nok ridge par tiki. Smooth, gaane jaisi sound.",
    time="5 minute<br>din mein 3 baar", rep="10 “lll” + 20 words",
    stop="Jeebh thak jaaye. Aaram karo.",
    ladder=[("Sound", "lllll"), ("Shuruaat", "light · love · late"), ("End", "ball · school · feel"), ("Sentences", "Let's have lunch at the hotel.")],
    mistakes=[("End ka L chhod dena (“schoo”)", "End mein ridge chhuo"),
              ("Zor se dabaana", "Halka, steady touch")],
    challenge="Aaj saaf “Hello” aur “All the best” bolo."),
   act(code="8B", title="R aur L alag rakho",
    want='Aap chahte ho <b>“right”</b> aur <b>“light”</b> alag lagein.<br>Par tez bolne par dono ek jaise lagte hain.',
    why="Kyun? R aur L lagbhag ek hi area mein bante hain. Fark hai <b>chhoona</b> (L) ya <b>na chhoona</b> (R). Jodon ki practice kaan aur jeebh dono ko saath train karti hai.",
    wrong="EK HI SOUND", right="DO ALAG SOUNDS",
    cap_wrong="R aur L mil jaate hain. Sunne wala samajh nahi paata kaunsa word.",
    cap_right="L ridge chhoota hai. R bina chhooe uthta hai. Har word saaf.",
    steps=["<b>“lll”</b> (chhuo), phir <b>“rrr”</b> (uthao, mat chhuo) bolo. Badlaav feel karo.",
           "Dheere: <b>“lll-ight”, “rrr-ight”</b>.",
           "Jode: <b>right / light, road / load, rice / lice, pray / play</b>.",
           "20 jode wale words <b>record</b> karo. 20 mein se score do.",
           "Sentences: <b>“The road is long.” “Play the right role.”</b>"],
    feel="L ke liye chhoona aur R ke liye uthna feel hota hai.",
    time="10 minute<br>roz", rep="20 jode",
    stop="20 mein 12 se kam score. Single sounds par lauto.",
    ladder=[("Sounds", "lll ↔ rrr"), ("Jode", "right/light · road/load"), ("Phrases", "real life · long road"), ("Sentences", "Please play the right role.")],
    mistakes=[("Bahut jaldi speed badhaana", "Pehle saaf, phir tez"),
              ("Score ka andaaza", "Record karke suno")],
    challenge="Aaj ek baatcheet mein 3 R words aur 3 L words saaf use karo.")]),

 dict(n=9, title="Words se sentences tak",
  goal="Apni nayi sounds <b>word pairs, sentences aur padhne</b> mein bhi saaf rakho, sirf single words mein nahi.",
  why="Classic speech therapy step-by-step chalti hai: sound → syllables → words → phrases → sentences → baatcheet. Motor learning par research batati hai ki alag-alag words aur context mix karne se nayi sound real baat tak pahunchti hai.",
  plan=[("Day 1", "9A padho. Apni sound ke 20 word pairs", "10"),
        ("Day 2", "Mixed list: alag words aur positions mein apni sound", "10"),
        ("Day 3", "9B padho. Apni sound wale 10 sentences. Pehle underline karo", "15"),
        ("Day 4", "Ek paragraph zor se padho. Har baar sound mark karo", "15"),
        ("Day 5", "Paragraph record karo. Sahi sounds gino", "15"),
        ("Day 6", "Ghar mein kisi ko padh kar sunao", "10"),
        ("Day 7", "Practice Book Week 9 check + therapist ko photo", "10")],
  ready=["10 mein se 9 word pairs sahi", "10 mein se 8 sentences mein sound sahi",
         "Main paragraph mein apni sound zyada-tar sahi padh sakta/sakti hoon"],
  acts=[act(code="9A", title="Word pairs (minimal pairs)",
    want='Aap chahte ho log <b>wahi word sunein jo aapka matlab hai</b>.<br>Par aapke bolne par “sip” aur “ship”, ya “wet” aur “vet” ek jaise lagte hain.',
    why="Pairs kyun? Do words jo sirf aapki sound se alag hain, fark ko <b>zaroori</b> bana dete hain. Sunne wala sahi word chune, toh aapki sound saaf thi.",
    wrong="SUNNE WALA ANDAAZA LAGAATA", right="SUNNE WALA JAANTA HAI",
    cap_wrong="Dono words ek jaise lagte hain. Sunne wale ko andaaza lagana padta hai.",
    cap_right="Har word saaf. Sunne wala sahi word par ungli rakhta hai.",
    extra='<h2>Pair lists</h2><table class="info"><tr><th>Sound</th><th>Jode</th></tr>'
          '<tr><td>S / TH</td><td>sink–think · sum–thumb · mass–math</td></tr><tr><td>S / SH</td><td>sip–ship · see–she · save–shave</td></tr>'
          '<tr><td>Z / J</td><td>zoo–Jew · zip–jip · zest–jest</td></tr><tr><td>F / P</td><td>fan–pan · fine–pine · fast–past</td></tr>'
          '<tr><td>V / W</td><td>vest–west · vine–wine · vet–wet</td></tr><tr><td>TH / T</td><td>three–tree · thin–tin · thank–tank</td></tr>'
          '<tr><td>R / W, R / L</td><td>red–wed · ring–wing · right–light · road–load</td></tr></table>',
    steps=["List se apni sound ke <b>10 jode</b> chuno.",
           "Family member se kaho jo word sunein uspar <b>ungli rakhein</b>.",
           "Har jode se ek word <b>random</b> order mein bolo.",
           "<b>Record</b> karo aur gino kitne sahi pehchaane.",
           "<b>10 mein 9</b> ka target. Phir naye jode."],
    feel="Game jaisa. Sunne wale ka jawaab aapka feedback hai.",
    time="10 minute<br>roz", rep="10–20 jode",
    stop="6 se kam score. Us sound ke single words par lauto.",
    ladder=[("Akele", "dono dheere bolo"), ("Partner", "partner ungli rakhe"), ("Random", "random order"), ("Tez", "normal speed")],
    mistakes=[("Hamesha ek hi order", "Order mix karo taaki sunne wala dhyaan se sune"),
              ("Sound ko bahut exaggerate karna", "Saaf, par natural")],
    challenge="Aaj ghar mein kisi ke saath ungli wala game khelo."),
   act(code="9B", title="Sentences aur padhna",
    want='Aap chahte ho sound <b>poore sentences</b> mein saaf rahe.<br>Par kya bolna hai sochte waqt woh phisal jaati hai.',
    why="Kyun? Sentences mein dimaag matlab mein busy hota hai, isliye purani aadat laut aati hai. Sound ko <b>mark</b> karke, phir bina mark practice se automatic control banta hai.",
    wrong="SENTENCES MEIN PHISALTI", right="SENTENCES MEIN SAAF",
    cap_wrong="Words mein sound saaf, par tez sentences mein phisalti hai.",
    cap_right="Aap apni sound par thoda dheeme hote ho aur woh saaf rehti hai.",
    steps=["Apni sound wale <b>10 sentences</b> likho. Har baar <b>underline</b> karo.",
           "<b>Thodi dheemi</b> speed se padho.",
           "Ek <b>paragraph</b> (news ya kitaab) padho. Pehle pencil se sound mark karo.",
           "<b>Record</b> karo. 10 mein se sahi sounds gino.",
           "Wahi paragraph <b>bina mark</b> padho. Phir gino."],
    feel="Focused par shaant. Usual se thoda dheema theek hai.",
    time="15 minute<br>roz", rep="10 sentences + 1 paragraph",
    stop="Score bahut gire. Marked sentences par lauto.",
    ladder=[("Marked", "chhote sentences"), ("Marked", "paragraph"), ("Bina mark", "paragraph"), ("Baat", "picture describe karo")],
    mistakes=[("Bahut tez padhna", "Apni sound par thoda dheeme ho"),
              ("Hamesha wahi sentences", "Roz naya text lo")],
    challenge="Aaj ek news paragraph zor se padho aur sahi sounds gino.")]),

 dict(n=10, title="Real baatcheet mein",
  goal="Nayi sounds <b>roz ki baat</b> mein use karo, aur slips ko khud <b>pakadna aur theek karna</b> seekho.",
  why="Baatcheet tak le jaana sabse mushkil step hai. Self-monitoring par studies dikhati hain ki jo log apni sounds khud notice aur correct karna seekhte hain, woh jaldi aage badhte hain. Feedback tools (mirror, recording, Sound X-ray) help karte hain, aur time ke saath inka use kam hota jaata hai.",
  plan=[("Day 1", "10A padho. 1 minute bolo; slips pakdo", "10"),
        ("Day 2", "Roz 1 “sound time” chuno (khaana, ek call)", "10"),
        ("Day 3", "10B padho. Sound X-ray + mirror practice", "15"),
        ("Day 4", "2 minute ki baat record karo. Sahi sounds gino", "15"),
        ("Day 5", "Family member se kaho slip sunein toh ishaara karein", "10"),
        ("Day 6", "Aaj do “sound times”", "10"),
        ("Day 7", "Practice Book Week 10 check + therapist ko photo", "10")],
  ready=["1 minute ki baat mein main zyada-tar slips pakad leta/leti hoon", "Baatcheet mein 10 mein 7–8 baar sound sahi",
         "Feedback tools pehle se kam use karta/karti hoon"],
  acts=[act(code="10A", title="Pakdo aur theek karo",
    want='Aap chahte ho sound <b>bina soche</b> saaf ho.<br>Par normal baat mein slips baad mein pata chalti hain, ya kabhi nahi.',
    why="Kyun? Apni slips khud notice karna (self-monitoring) practice se real life ka pul hai. Har baar slip pakad kar theek karne se nayi aadat mazboot hoti hai.",
    wrong="SLIP IGNORE KARO", right="PAKDO AUR THEEK KARO",
    cap_wrong="Purani sound nikalti hai aur aap bina notice kiye aage badh jaate ho.",
    cap_right="Aap slip notice karte ho, word dobara sahi bolte ho, aur aage badhte ho.",
    steps=["Apne din par <b>1 minute</b> bolo. Khud ko suno.",
           "Slip sunayi de toh kaagaz par ek box <b>tick</b> karo.",
           "Word <b>dobara</b>, sahi, shaanti se bolo. Phir aage badho.",
           "Gino: <b>sahi ✓ vs slips ✗</b>. Score likho.",
           "Roz ek <b>“sound time”</b> chuno (dinner, ek call) jismein jaan-boojh kar sound use karo."],
    feel="Shaant aur aware. Slip ek information hai, failure nahi.",
    time="10 minute<br>roz", rep="Din mein 1–2 “sound times”",
    stop="Har word check karne se anxiety ho. Sirf apni 1–2 sounds, thodi der check karo.",
    ladder=[("Akele", "1 minute baat"), ("Family", "dinner par baat"), ("Dost", "chhoti call"), ("Bahar", "dukaan ya office")],
    mistakes=[("Public mein har word correct karna", "Public mein bas note karo; baad mein practice"),
              ("Slips par gussa", "Notice ki hui slip progress hai")],
    challenge="Aaj 5 minute ka ek “sound time” karo aur sahi sounds gino."),
   act(code="10B", title="Khud ko dekho aur suno",
    want='Aap <b>jaanna</b> chahte ho ki sound sahi hai.<br>Par bolte waqt judge karna mushkil hai.',
    why="Feedback kyun? Apni sound dekhna (mirror ya Sound X-ray) ya recording par sunna saaf information deta hai. Visual feedback ki studies kuch logon mein tez seekhna dikhati hain. Shuru mein zyada use karo, phir kam.",
    wrong="KOI FEEDBACK NAHI", right="DEKHO AUR SUNO",
    cap_wrong="Aap andaaza lagaate ho ki sound sahi thi ya nahi.",
    cap_right="Mirror, recording ya Sound X-ray aapko dikhata hai.",
    steps=["<b>Mirror</b>: apni sound par hoth, daant aur jeebh ki nok check karo.",
           "10 words <b>record</b> karo. Wapas suno aur score do.",
           "Vocalzz Speech Lab mein <b>Sound X-ray</b> kholo. Sound bolo; example se compare karo.",
           "S mein <b>upar chamakti patti</b> dikhni chahiye; SH mein <b>neechi patti</b>.",
           "Roz pehla try <b>bina</b> feedback, phir check."],
    feel="Curious, jaise fitness tracker check karna.",
    time="10 minute<br>roz", rep="10 words + 5 X-ray tries",
    stop="Tool ke bina kuch na ho paaye. Therapist ke saath dheere-dheere kam karo.",
    ladder=[("Mirror", "har word"), ("Recording", "har list ke baad"), ("X-ray", "pehle try, phir check"), ("Kuch nahi", "din mein ek baar check")],
    mistakes=[("Tool hamesha use karna", "Har hafte kam use karo"),
              ("Doosron se compare", "Apne purane scores se compare karo")],
    challenge="Apne 5 sabse mushkil words bina feedback bolo, phir recording se check karo.")]),

 dict(n=11, title="Interviews aur tez baat",
  goal="<b>Interview words</b> (naam, numbers, college, company) par aur <b>tez ya phone par</b> baat karte waqt sounds saaf rakho.",
  why="Interviews aur phone calls mein pressure aur speed badhti hai, isliye purani sounds laut aati hain. Exact zaroori words ki practice aur key words par thoda dheeme hona aapko zaroorat ke waqt saaf rakhta hai.",
  plan=[("Day 1", "11A padho. Interview words ki list banao. Sounds mark karo", "15"),
        ("Day 2", "Har word 5 baar saaf bolo", "10"),
        ("Day 3", "Numbers practice: six, sixty, three, thirteen, seventy", "10"),
        ("Day 4", "11B padho. Speed ladder: dheema → medium → normal", "15"),
        ("Day 5", "Phone practice: kisi ko call karke apni details bolo", "10"),
        ("Day 6", "Mock interview; record karke sounds gino", "20"),
        ("Day 7", "Practice Book Week 11 check + therapist ko photo", "10")],
  ready=["Mere interview words saaf hain", "Mere numbers saaf hain (six, sixty, three)",
         "Normal speed par 10 mein 8 sounds saaf"],
  acts=[act(code="11A", title="Aapke interview words",
    want='Aap interviews mein <b>saaf aur professional</b> lagna chahte ho.<br>Par aapke naam, college ya numbers mein sabse mushkil sounds hain.',
    why="Kyun? Interview mein sabse zyada bole jaane wale words se hi log aapko judge karte hain. <b>Apne exact words</b> ki practice unhe automatic banaati hai.",
    wrong="BINA PRACTICE", right="TAIYAAR WORDS",
    cap_wrong="Nervous hone par key words unclear nikalte hain.",
    cap_right="Key words itni baar practice kiye ki saaf nikalte hain.",
    extra='<h2>Aapki interview word list</h2><table class="info"><tr><td><b>Aapke baare mein</b></td><td>naam · shehar · college · degree · company · job title</td></tr>'
          '<tr><td><b>Numbers</b></td><td>six · sixty · seven · three · thirteen · thirty · percentage · salary</td></tr>'
          '<tr><td><b>Common words</b></td><td>experience · skills · project · responsibility · thank you · this role</td></tr></table>',
    steps=["Apne <b>interview words</b> likho (list use karo). Apni sounds underline karo.",
           "Har word <b>5 baar</b>, saaf aur dheere bolo.",
           "Sentences mein daalo: <b>“I have six years of experience.”</b>",
           "Apna “Tell me about yourself” <b>record</b> karo. Sounds gino.",
           "Dost, family ya therapist ke saath <b>mock interview</b> karo."],
    feel="Taiyaar aur confident. Yeh words jaane-pehchaane lagte hain.",
    time="15 minute<br>roz", rep="Har word 5 baar + 1 answer",
    stop="Bahut anxiety hone lage. Chhoti practice, zyada baar.",
    ladder=[("Words", "aapki list"), ("Sentences", "aapke baare mein"), ("Answer", "Tell me about yourself"), ("Mock", "kisi insaan ke saath")],
    mistakes=[("Poori script word-by-word ratna", "Key words aur 4 parts yaad karo"),
              ("Numbers mein jaldbaazi", "Numbers aur naam par dheeme ho")],
    challenge="Aaj apna introduction record karke therapist ko bhejo."),
   act(code="11B", title="Normal speed aur phone par saaf",
    want='Aap <b>tez bolte</b> ya <b>phone par</b> saaf rehna chahte ho.<br>Par speed mein purani sounds laut aati hain.',
    why="Kyun? Speed aur pressure dimaag ko purani aadaton par le jaate hain. <b>Speed ladder</b> (dheema → medium → normal) aur <b>sirf key words</b> par dheeme hona aapko saaf rakhta hai.",
    wrong="BAHUT TEZ", right="SAAF SPEED",
    cap_wrong="Tez baat: sounds dhundhli aur sunne wala dobara puchta hai.",
    cap_right="Normal speed, key words par zara sa dheeme.",
    steps=["Ek sentence <b>dheere</b> padho, saari sounds saaf.",
           "Use <b>medium</b> speed se padho. Phir <b>normal</b> speed.",
           "<b>Phone</b> par naam aur numbers par thoda dheeme ho.",
           "1 minute ki phone jaisi baat <b>record</b> karo. Sounds gino.",
           "<b>Group</b> mein ek comment mein apni sound saaf use karo."],
    feel="Natural speed, control ke saath. Jaldbaazi se thoda dheema.",
    time="10 minute<br>roz", rep="5 sentences × 3 speeds",
    stop="Normal speed par score 6 se neeche. Ek hafta medium par raho.",
    ladder=[("Dheema", "padhna"), ("Medium", "padhna"), ("Normal", "baat"), ("Phone", "real call")],
    mistakes=[("Nervous hone par tez bolna", "Key words par dheeme ho"),
              ("Har sound alag-alag bolna", "Saaf, par natural rhythm")],
    challenge="Aaj ek phone call karke apna naam aur number saaf bolo.")]),

 dict(n=12, title="Sounds ko saaf rakhna",
  goal="<b>10 minute ke routine</b> aur <b>slip wale dino ke plan</b> se nayi sounds lambe time tak rakho.",
  why="Stress, speed ya thakaan mein nayi sounds phisal sakti hain. Chhota routine aur saaf plan programme ke baad bhi progress bachaate hain.",
  plan=[("Day 1", "12A padho. Apna 10 minute ka routine likho", "10"),
        ("Day 2", "Routine karo; likho kaisa raha", "10"),
        ("Day 3", "12B padho. Apna slip-day plan likho", "10"),
        ("Day 4", "Practice Book mein “Before vs after” page bharo", "15"),
        ("Day 5", "1 minute padhna + bolna record karo. Week 1 se compare", "15"),
        ("Day 6", "Doubts ke liye pehli follow-up call book karo", "5"),
        ("Day 7", "Practice Book Week 12 check + therapist ko photo", "10")],
  ready=["Mere paas 10 minute ka routine hai jo main nibha sakta/sakti hoon", "Mere paas slip-day plan hai",
         "Maine Week 1 aur Week 12 ki recordings compare ki hain"],
  acts=[act(code="12A", title="Aapka 10 minute ka routine",
    want='Aap nayi sounds <b>banaye rakhna</b> chahte ho.<br>Par programme ke baad aap practice chhod sakte ho.',
    why="Kyun? Chhoti, regular practice nayi sound ko automatic rakhti hai. Sound ko rakhna dobara seekhne se aasaan hai.",
    wrong="POORI TARAH CHHODNA", right="ROZ 10 MINUTE",
    cap_wrong="Aap saari practice chhod dete ho. Purani sounds dheere-dheere lautti hain.",
    cap_right="Chhota daily routine sounds ko saaf rakhta hai.",
    steps=["<b>2 min</b>: ear check: apni model recording suno.",
           "<b>2 min</b>: apni sounds akele aur syllables mein.",
           "<b>2 min</b>: apni sounds wale word pairs.",
           "<b>2 min</b>: apni sounds ke saath chhota paragraph padho.",
           "<b>2 min</b>: 30 second ki baat record karke score do. Practice Book tick karo."],
    feel="Quick aur aasaan, brush karne jaisa.",
    time="10 minute<br>roz", rep="Roz, 6 mahine tak",
    stop="2 hafte se slips badh rahi hon. Therapist se contact karo.",
    ladder=[("Roz", "poora routine"), ("Busy din", "2 minute jode"), ("Bade din se pehle", "interview words"), ("Mahine mein", "1 minute recording check")],
    mistakes=[("Sirf interviews se pehle practice", "Roz thoda-thoda behtar"),
              ("Recording chhodna", "Recording aapko honest rakhti hai")],
    challenge="Routine ke liye fixed time chuno aur Practice Book mein likho."),
   act(code="12B", title="Jab sounds phisal jaayein",
    want='Aap chahte ho <b>purani sound laut aaye</b> toh shaant raho.<br>Par stress wala din ya tez baat slips la sakte hain.',
    why="Plan kyun? Slips normal hain, khaaskar thakaan ya jaldi mein. Kya karna hai pata ho, toh slip day bas chhota reminder banta hai, shuruaat par wapsi nahi.",
    wrong="HAAR MAAN LO", right="APNA PLAN FOLLOW KARO",
    cap_wrong="Aap sochte ho “Wapas aa gaya, mujhse nahi hoga”, aur practice chhod dete ho.",
    cap_right="Aap notice karte ho, dheeme hote ho, ek ladder step peeche jaate ho, aur kuch din practice karte ho.",
    steps=["<b>Notice</b> karo: kaun si sound phisli, aur kab (thakaan, tez, nervous)?",
           "Agli baatcheet mein thoda <b>dheeme</b> bolo.",
           "3 din ke liye <b>ek ladder step</b> peeche jao (jaise baat se sentences par).",
           "3 din baad <b>record</b> karke score do.",
           "<b>2 hafte</b> baad bhi phisal rahi? Therapist ke saath follow-up call book karo."],
    feel="Shaant aur control mein. Aapko pata hai kya karna hai.",
    time="Zaroorat ke hisaab se", rep="3 din extra practice",
    stop="Apni speech ko lekar bahut udaas feel ho. Therapist se baat karo.",
    ladder=[("Notice", "kaun si sound, kab"), ("Dheeme", "key words"), ("Peeche", "ek ladder step"), ("Check", "zaroorat ho toh therapist call")],
    mistakes=[("“Sab khatam ho gaya.”", "Ek slip day progress nahi mitaata"),
              ("Puchne se pehle mahino wait", "2 hafte: follow-up call book karo")],
    challenge="Aaj apna slip-day plan Practice Book mein likho.")]),
]

INFOS = [
 '''<div class="kicker">Week 1 · Samjho</div><h1>Speech sounds kaise banti hain</h1>
<p class="lead">Har sound tab banti hai jab <b>hoth, daant aur jeebh</b> muh mein kisi jagah ko chhoote ya uske paas aate hain, aur hawa (kabhi awaaz bhi) bahar behti hai.</p>
<h2>Aapka mouth map</h2><div class="pair2"><div>%%MAP%%</div><div><table class="info"><tr><td><b>1</b> Hoth</td><td>p, b, m, w</td></tr>
<tr><td><b>2</b> Daant</td><td>f, v (daant hoth par) · th (jeebh daanton ke beech)</td></tr><tr><td><b>3</b> Ridge</td><td>t, d, n, l, s, z, र</td></tr>
<tr><td><b>4</b> Taalu</td><td>sh, ch, j, y</td></tr><tr><td><b>5</b> Naram taalu</td><td>k, g</td></tr><tr><td><b>6</b> Jeebh ki nok</td><td>zyada-tar aage ki sounds</td></tr><tr><td><b>7</b> Jeebh ka peechla hissa</td><td>k, g</td></tr></table></div></div>
<h2>Awaaz on ya off?</h2><p class="sm2">Gale par haath rakho. “sss” bolo (awaaz <b>off</b>) phir “zzz” (awaaz <b>on</b>): buzz feel hoga. Aise hi jode: f/v, s/z, th (think)/th (this), p/b, t/d, k/g.</p>
<div class="note">💡 Teens aur adults mein unclear sound aksar bachpan mein seekhi gayi <b>aadat</b> hoti hai: jeebh ya hoth thodi galat jagah jaate hain. Sahi practice se aadatein badal sakti hain.</div>''',
 '''<div class="kicker">Week 1 · Samjho</div><h1>Unclear sounds ya accent?</h1>
<p class="lead">Speech therapy bodies saaf kehti hain: <b>accent disorder nahi hai</b>. Sabka accent hota hai. Yeh programme <b>clarity</b> ke baare mein hai, taaki log aapko aasaani se samjhein, us tarah jaise <b>aap</b> bolna chahte ho.</p>
<table class="info"><tr><th></th><th>Sound error (misarticulation)</th><th>Accent feature</th></tr>
<tr><td><b>Kya hai</b></td><td>Sound ka aise banna jaise aapki apni bhasha ke log usually nahi banaate (jaise S par lisp, ya R ki jagah W)</td><td>English sounds bolne ka normal tareeka jo pehli bhasha se aata hai (jaise F ko फ jaisa, ya TH ko ट jaisa)</td></tr>
<tr><td><b>Problem hai?</b></td><td>Speech samajhna mushkil ho sakta hai ya dhyaan khinch sakta hai</td><td>Nahi. Badalna aapki choice hai, jaise interviews ya kaam ke liye</td></tr>
<tr><td><b>Is book mein</b></td><td>S, Z, SH, R, L, र (Weeks 3–4, 7–8)</td><td>F, V/W, TH (Weeks 5–6), sirf agar aap chahein</td></tr></table>
<h2>S: sahi vs lisp</h2>%%SPAIR%%
<p class="sm2">Left: jeebh daanton ke peeche (saaf S). Right: jeebh daanton ke beech (lisp).</p>''',
 '''<div class="kicker">Week 1 · Samjho</div><h1>Aisa kyun hota hai, aur myths vs facts</h1>
<table class="info"><tr><td><b>Seekhi hui aadatein</b></td><td>Adults mein zyada-tar unclear sounds bachpan ki aadatein hain jo kabhi poori theek nahi hui. Lagbhag 100 mein 1–2 young logon mein teenage mein bhi sound error rehta hai.</td></tr>
<tr><td><b>Sunna</b></td><td>Koi sound achhe se sunayi na de toh bolna mushkil hota hai. Hearing check ki salaah di ja sakti hai.</td></tr>
<tr><td><b>Muh ki banawat</b></td><td>Daanton mein gap, braces ya (kabhi-kabhi) tight tongue-tie kuch sounds par asar daal sakte hain. Therapist dentist ya doctor suggest kar sakte hain.</td></tr>
<tr><td><b>Doosri speech conditions</b></td><td>Stroke, chot ya kuch medical conditions ke baad speech alag tarah se unclear ho sakti hai. Yeh book uske liye <b>nahi</b> bani: please therapist se milo.</td></tr></table>
<table class="mf"><tr><th>Myth</th><th>Fact</th></tr>
<tr><td class="myth">✗ Adults sounds bolne ka tareeka nahi badal sakte.</td><td class="fact">✓ Teens aur adults regular, focused practice se nayi sounds seekh sakte hain. Kuch sounds (jaise R) mein zyada time lagta hai.</td></tr>
<tr><td class="myth">✗ Tongue exercises (phoonkna, chaatna, dhakelna) se speech theek hoti hai.</td><td class="fact">✓ Research ne yeh nahi dikhaya. <b>Sounds ki hi</b> practice behtar kaam karti hai.</td></tr>
<tr><td class="myth">✗ Tongue-tie katwaane se speech hamesha theek hoti hai.</td><td class="fact">✓ Adults ke speech errors ki wajah tongue-tie bahut kam hoti hai. Sirf doctor decide kar sakte hain.</td></tr>
<tr><td class="myth">✗ Indian accent galat hai.</td><td class="fact">✓ Accent disorder nahi hai. Badalna aapki choice hai.</td></tr></table>
<div class="cando"><div class="good"><b>✓ Yeh help kar sakta hai</b><ul><li>apni target sounds saaf bolne mein</li><li>pehli baar mein samjhe jaane mein</li><li>interviews aur calls mein confidence mein</li></ul></div>
<div class="bad"><b>✗ Koi imaandaari se promise nahi kar sakta</b><ul><li>fixed time mein fixed result ka</li><li>ki har sound ek jitni tezi se badlegi</li></ul><p>Har insaan alag hai. Progress kaafi had tak <b>regular practice</b> par depend hai.</p></div></div>''',
]

U = dict(
 tag="Clear Sounds · Hinglish", ptag="Practice Book · Clear Sounds", chips=("Clear Sounds", "Hinglish"),
 hb_cover=("Clear Sounds Handbook", "Teens aur adults ke liye 12 hafte ki step-by-step practice guide", "Version 1 · research par based · Therapist har hafte ke pages bhejenge"),
 welcome='''<div class="kicker">Yahan se shuru karo</div><h1>Welcome</h1>
<p class="lead">Yeh handbook agle 12 hafton ke liye aapki step-by-step guide hai. Yeh batati hai <b>kya practice karna hai</b>, <b>kaise karna hai</b>, <b>kaisa feel hona chahiye</b> aur <b>kitni der</b>, har step ke liye ek picture ke saath. Sessions ke beech aap ise khud kar sakte ho.</p>
<h2>Is handbook ko kaise use karein</h2><div class="tiles">
<div class="tile"><div class="ti">🎯</div><b>Sirf aapki sounds</b><p>Therapist batayenge kaun se sound weeks aapke liye hain. Jo sounds pehle se saaf hain, chhod do.</p></div>
<div class="tile"><div class="ti">📅</div><b>Ek baar mein ek hafta</b><p>Therapist har hafte ke pages bhejenge. Aage mat badho.</p></div>
<div class="tile"><div class="ti">⏱</div><b>Roz 10–15 minute</b><p>Roz bahut saare chhote, sahi tries ek lambe session se behtar hain.</p></div>
<div class="tile"><div class="ti">👣</div><b>Steps bilkul waise hi karo</b><p>Har activity mein picture ke saath numbered steps hain.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Practice Book bharo</b><p>Likho kya kiya aur kitne tries sahi the.</p></div>
<div class="tile"><div class="ti">📷</div><b>Har Sunday photo bhejo</b><p>Practice Book page ki photo therapist ko WhatsApp karo.</p></div></div>
<h2>Har activity kaise chalti hai</h2>
<div class="howpg"><div><span class="pg">Page 1 · Samjho</span><ol><li>Problem: aap kya bolna chahte ho, aur kya hota hai</li><li>Aisa kyun hota hai</li><li>Galat vs sahi pictures</li></ol></div>
<div><span class="pg">Page 2 · Karo</span><ol><li>5 numbered steps, har ek ki picture</li><li>Kaisa lage · kitni der · kitni baar · kab ruko</li><li>Practice ladder, common mistakes, real-life challenge</li></ol></div></div>
<div class="note warn"><b>Please padho:</b> Yeh speech sounds practice ki general guide hai. Yeh personal treatment plan nahi hai aur aapke sessions ki jagah nahi leti. Accent disorder nahi hai: use badalna aapki choice hai. Har insaan alag hai, aur koi imaandaari se fixed time mein result ka promise nahi kar sakta.</div>''',
 journey='''<div class="kicker">Aapka plan</div><h1>Aapki 3 mahine ki journey</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">Weeks 1–2</div><b>Suno aur feel karo</b><p>Apni sounds dhoondho · ear training · mouth map</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">Weeks 3–8</div><b>Aapki sounds</b><p>S · Z · SH · F · V/W · TH · R · र · L (sirf jo chahiye)</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">Weeks 9–10</div><b>Speech mein</b><p>Word pairs · sentences · pakdo aur theek karo</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">Weeks 11–12</div><b>Real life</b><p>Interviews · phone · banaye rakhna</p></div></div>
<h2>Aapka programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, 30 minute ke, 3 mahine mein</span></div>
<div><b>12</b><span>hafton ke handbook pages, har hafte bheje jaayenge</span></div>
<div><b>1</b><span>roz ki practice aur progress likhne ke liye Practice Book</span></div>
<div><b>3–4</b><span>doubts ke liye follow-up calls, mahine mein ek tak, 6 mahine tak</span></div></div>
<h2>Aapki roz ki practice (10–15 minute)</h2><div class="daily">
<div><span class="dm">2 min</span><b>Ear check</b><p>Apni sound ka sahi vs galat model suno</p></div>
<div><span class="dm">10 min</span><b>Is hafte ki skill</b><p>Steps follow karke bahut saare chhote, sahi tries</p></div>
<div><span class="dm">3 min</span><b>Real life</b><p>Challenge karo, phir Practice Book mein likho</p></div></div>
<div class="note">💡 <b>Is hafte aapki sound nahi?</b> Therapist ki salaah se woh time apni sounds ki extra practice mein lagao.</div>''',
 approach='''<div class="kicker">Hamara tareeka</div><h1>Yeh programme kaise kaam karta hai, aur kyun</h1>
<p class="lead">Yeh handbook published research aur speech therapy bodies ki guidance par based hai. Ismein chaar parts hain:</p>
<table class="info"><tr><th>Part</th><th>Kya hai</th><th>Research kya kehti hai</th></tr>
<tr><td><b>1. Ear training</b><br><span class="sm">Week 1, phir roz</span></td><td>Model mein aur apni speech mein sahi vs galat sound sunna</td><td>Classic articulation therapy ka hissa; apne tries judge karne mein help karta hai.</td></tr>
<tr><td><b>2. Step-by-step sound practice</b><br><span class="sm">Weeks 2–9</span></td><td>Har sound akele → syllables → words → sentences → baat, mirror aur pictures ke saath</td><td>Speech therapy guidance ka standard tareeka. Bina speech ki tongue workouts se <b>sounds</b> ki practice behtar kaam karti hai.</td></tr>
<tr><td><b>3. Feedback</b><br><span class="sm">Weeks 3–10</span></td><td>Mirror, recordings aur Sound X-ray, time ke saath kam</td><td>Visual feedback kuch teens aur adults ko tez seekhne mein help karta hai, khaaskar R jaisi mushkil sounds mein.</td></tr>
<tr><td><b>4. Carryover</b><br><span class="sm">Weeks 10–12</span></td><td>Apni slips khud pakadna aur theek karna; real-life words</td><td>Self-monitoring nayi sounds ko baatcheet tak le jaane mein help karti hai.</td></tr></table>
<h2>Aapke do scores (roz use karo)</h2>
<div class="scales"><div><b>10 mein se sahi</b><div class="sc"><i style="background:#21a366">10</i><i style="background:#8cc56a">8</i><i style="background:#f5c33b">6</i><i style="background:#ef7a3b">4</i><i style="background:#e0464a">2</i></div><p>10 tries bolo. Gino kitne sahi the. <b>8 ya zyada</b> par ladder mein upar jao.</p></div>
<div><b>Natural: 1 se 9</b><div class="sc">%%SC%%</div><p>1 = bilkul natural · 9 = bahut dheema ya soch-soch kar</p></div></div>
<h2>Aapke goals aapke hain</h2><div class="note">Kuch log interviews ke liye ek sound theek karna chahte hain. Kuch phone par samjhe jaana chahte hain. Kuch kaam ke liye kuch accent features badalna chahte hain. <b>Yeh sab achhe goals hain.</b> Therapist aapke saath sounds decide karenge.</div>''',
 back='''<div class="kicker">Shaabaash</div><h1>Aapne 12 hafte poore kiye</h1>
<p class="lead">Aapki progress jaisi bhi ho, aapne seekha hai ki aapki sounds kaise kaam karti hain aur unki practice kaise karni hai. Continue karo.</p>
<div class="prog"><div><b>✓</b><span>10 minute ka daily routine continue karo (12A)</span></div><div><b>✓</b><span>Slips pakadte aur theek karte raho (10A)</span></div>
<div><b>✓</b><span>Apna slip-day plan use karo (12B)</span></div><div><b>✓</b><span>Doubts ke liye follow-up calls book karo</span></div></div>
<h2>Help chahiye?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (hafte ke 7 din) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">Yeh handbook speech sounds practice ki general guide hai. Yeh personal treatment plan nahi hai aur therapist ke sessions ki jagah nahi leti. Accent disorder nahi hai. Har insaan alag hai.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. Sirf cover par likhe insaan ke use ke liye. Please copy ya share mat karo.</p>''',
 pb=dict(
  how='''<div class="kicker">Yahan se shuru karo</div><h1>Practice Book kaise use karein</h1>
<p class="lead">Is book mein aap likhte ho <b>kya practice kiya</b> aur <b>kitne tries sahi the</b>. Isse aapko apni progress dikhti hai, aur therapist ko aapko guide karne mein help milti hai.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print karo</b><p>Pages print karo, ya PDF app mein un par likho.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Roz: Daily log</b><p>Practice ke baad 2 minute: date, minutes, activities, kitna aasaan (1–5), 10 mein se sahi, natural (1–9).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: Weekly check</b><p>Hafte ko rate karo, ek jeet, ek real try aur apne sawaal likho.</p></div>
<div class="tile"><div class="ti">📷</div><b>Photo bhejo</b><p>2 pages ki photo <b>+91 99106 71188</b> par WhatsApp karo.</p></div>
<div class="tile"><div class="ti">❓</div><b>Sawaalon ka box</b><p>Doubts aate hi likho. Agle session mein pucho.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Ise sirf aap aur therapist dekhte ho. Honest raho. Koi answer galat nahi.</p></div></div>
<h2>“Kitna aasaan tha?” kaise rate karein</h2><div class="ease">
<div><b>1</b>Bahut mushkil</div><div><b>2</b>Mushkil</div><div><b>3</b>Theek</div><div><b>4</b>Aasaan</div><div><b>5</b>Bahut aasaan</div></div>
<h2>Kisi situation mein apni speech ko lekar kitni chinta hai (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">“10 mein se sahi” aur “Natural (1–9)” <b>Handbook ke page 5</b> par samjhaaye gaye hain.</div>''',
  gauge=dict(g_aim="Shaant: 2", g_hard="Bahut chinta: 9", g_scale="0 = bilkul chinta nahi · 10 = sabse zyada chinta"),
  situations=["Apna naam batana", "Numbers / phone number bolna", "Phone calls", "Class / meeting mein jawaab", "Khaana order ya shopping",
              "Interviews", "Group discussions", "Presentations", "Naye logon se baat", "Zor se padhna"],
  start='''<div class="kicker">Week 1 se pehle</div><h1>Mera starting point</h1>
<p class="lead">Date: ____________ &nbsp; Honestly bharo. Week 12 mein yahi page phir bharoge aur compare karoge.</p>
<h2>Yahan apni speech ko lekar kitni chinta hai? (0–10 par gola)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Avoid karta/karti hoon?</th></tr>%%ROWS%%</table>
<h2>Meri sounds (therapist ke saath decide)</h2><table class="pt cnt"><tr><th>Sound</th><th>Words: sahi /10</th><th>Sentences: sahi /10</th><th>Baat: sahi /10</th></tr>
<tr><td>1.</td><td></td><td></td><td></td></tr><tr><td>2.</td><td></td><td></td><td></td></tr><tr><td>3.</td><td></td><td></td><td></td></tr></table>
<h2>Is programme ke liye mere 3 goals</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">Week 12</div><h1>Before vs after</h1>
<p class="lead">Date: ____________ &nbsp; Honestly bharo. Phir apne starting point se compare karo.</p>
<h2>Yahan apni speech ko lekar kitni chinta hai? (0–10 par gola)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Avoid karta/karti hoon?</th></tr>%%ROWS%%</table>
<h2>Meri sounds ab</h2><table class="pt cnt"><tr><th>Sound</th><th>Words: sahi /10</th><th>Sentences: sahi /10</th><th>Baat: sahi /10</th></tr>
<tr><td>1.</td><td></td><td></td><td></td></tr><tr><td>2.</td><td></td><td></td><td></td></tr><tr><td>3.</td><td></td><td></td><td></td></tr></table>
<h2>Mere liye kya badla (apne words mein)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="R · A · G", must=("Pehla naam", "Surname", "Shehar", "College / company", "Job role", "Phone number"),
  hide=("Apni sound wale words avoid karna", "Bahut tez bolna", "Bahut dheemi awaaz mein bolna", "Doosron ko apni jagah bolne dena", "Call ki jagah text karna",
        "Naam bolne ki jagah spell karna", "Sawaal na puchna", "Muh dhakna", "Other: __________"),
  lists='''<div class="kicker">Weeks 1, 9, 11</div><h1>Meri lists</h1>
<h2>Mere mushkil words (Weeks 1 aur 9)</h2><table class="pt"><tr><th>#</th><th>Word</th><th>Usmein meri sound</th><th>Abhi ka colour</th></tr>%%ROWS%%</table>
<h2>Mere must-say words (Week 11)</h2><table class="pt"><tr><th>Word</th><th>Mera</th><th>Usmein meri sound</th></tr>%%MUST%%</table>
<h2>Apni sounds chhupaane ke liye main kya karta/karti hoon: tick karo</h2><div class="ticks">%%HIDE%%</div>''',
  ladder='''<div class="kicker">Weeks 9–11</div><h1>Meri sound ladder</h1>
<p class="lead">8 speaking situations likho, <b>sabse aasaan (1, neeche)</b> se <b>sabse mushkil (8, upar)</b> tak. Har step mein nayi sounds kam se kam 3 baar use karo. <b>10 mein 8</b> sahi hon toh upar jao.</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Pehle chinta (0–10)</th><th>Try 1 /10</th><th>Try 2 /10</th><th>Try 3 /10</th></tr>%%ROWS%%</table>
<div class="note">Example: 1 Akele words padho · 2 Akele sentences padho · 3 Family ke saath ungli wala game · 4 Dinner par baat · 5 Counter par order · 6 Phone call · 7 Group mein bolo · 8 Mock interview</div>''',
  logcols=("Day", "Date", "Minutes", "Kitna aasaan? (gola)", "Sahi /10", "Natural 1–9", "Aaj ka real try"),
  q="Therapist ke liye mere sawaal",
  check='''<div class="kicker">%%K%%</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>Is hafte meri sounds kitni saaf thi?</td><td>%%S1%%</td></tr>
<tr><td>Apni speech ko lekar kitni chinta thi?</td><td>%%S2%%</td></tr>
<tr><td>Maine kitne din practice ki?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>Ek real situation jo maine try ki</h2><table class="pt sit"><tr><td>Maine kya kiya</td><td></td></tr><tr><td>Meri sounds kaisi thi</td><td></td></tr><tr><td>Agli baar main…</td><td></td></tr></table>
<h2>Is hafte meri jeet (badi ya chhoti)</h2><div class="lines"><div></div></div>
<h2>Therapist ke notes</h2><div class="tbox"></div>
<div class="photo">📷 Is page aur daily log ki photo lo aur <b>+91 99106 71188</b> par WhatsApp karo</div>''',
  special={
   1: '<h2>Is hafte: meri sounds</h2><p class="sm">Meri 1–3 sounds: ______ ______ ______ · Ear training score (Day 5): ____ /10 · Therapist ne confirm kiya? ☐ Haan ☐ Abhi nahi</p>',
   2: '<h2>Is hafte: mouth map</h2><p class="sm">Ridge feel hota hai: ☐ Haan ☐ Abhi nahi · t, n, l, k par halka touch: ☐ Abhi nahi ☐ Kabhi ☐ Haan</p>',
   3: '<h2>Is hafte: S</h2><table class="pt cnt"><tr><th></th><th>Shuruaat</th><th>Beech</th><th>End</th><th>Blends</th></tr><tr><td>Sahi /10</td><td></td><td></td><td></td><td></td></tr></table>',
   4: '<h2>Is hafte: Z aur SH</h2><p class="sm">“zero” (“jero” nahi): ____ /10 · sip/ship jode: ____ /10 · स/श jode: ____ /10</p>',
   5: '<h2>Is hafte: F, V, W</h2><p class="sm">F words (bina pop): ____ /10 · fan/pan jode: ____ /10 · vest/west jode: ____ /10</p>',
   6: '<h2>Is hafte: TH</h2><p class="sm">think-words: ____ /10 · three/tree jode: ____ /10 · this/that words: ____ /10</p>',
   7: '<h2>Is hafte: R aur र</h2><p class="sm">English R words: ____ /10 · red/wed jode: ____ /10 · Hindi र words: ____ /10 · Recording therapist ko bheji? ☐ Haan ☐ Nahi</p>',
   8: '<h2>Is hafte: L, R vs L</h2><p class="sm">Shuruaat mein L: ____ /10 · End mein L: ____ /10 · right/light jode: ____ /20</p>',
   9: '<h2>Is hafte: jode aur sentences</h2><p class="sm">Ungli wala game: ____ /10 · Marked sentences: ____ /10 · Paragraph (bina mark): ____ /10</p>',
   10: '<h2>Is hafte: baatcheet</h2><p class="sm">“Sound times” kiye: ____ · Slips pakdi aur theek ki: ____ · 2 minute baat: ____ /10 sahi</p>',
   11: '<h2>Is hafte: interviews aur speed</h2><p class="sm">Interview words saaf: ____ /10 · Numbers saaf: ____ /10 · Normal speed: ____ /10 · Mock interviews: ____</p>',
   12: '<h2>Is hafte: routine</h2><p class="sm">10 minute ka routine kiya: ____ / 7 din · Slip-day plan likha? ☐ Haan ☐ Abhi nahi · Pehli follow-up call book? ☐ Haan ☐ Abhi nahi</p>'},
  end='''<div class="kicker">Week 12 ke baad</div><h1>Agle 6 mahine ka mera plan</h1>
<h2>Mera 10 minute ka daily routine</h2><table class="pt sit"><tr><td>Din ka time</td><td></td></tr><tr><td>2 min: ear check</td><td></td></tr>
<tr><td>2 min: meri sounds akele aur syllables mein</td><td></td></tr><tr><td>2 min: word pairs</td><td></td></tr><tr><td>2 min: padhna</td><td></td></tr><tr><td>2 min: 30 second ki baat record karke score</td><td></td></tr></table>
<h2>Mera slip-day plan</h2><table class="pt sit"><tr><td>Sounds phisalne ke signs</td><td></td></tr><tr><td>3 din main kya karunga/karungi</td><td></td></tr><tr><td>Therapist ko kab call karunga/karungi</td><td></td></tr></table>
<h2>Meri follow-up calls (6 mahine mein 3–4, sirf doubts)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>Mere sawaal</th><th>Aage kya try karunga/karungi</th></tr>%%ROWS%%</table>'''),
)
