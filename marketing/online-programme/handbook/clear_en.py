"""Clear Sounds Handbook + Practice Book (speech sound errors / misarticulation), English edition, version 1 (15 Dec 2026).
Text only; pictures are in clear_pics.py. General guidance, not personal therapy.
Dr. Tanu must check before any client gets it. Respectful framing: clarity, not accent.
"""


def act(**k):
    return k


WEEKS = [
 dict(n=1, title="Understanding your sounds", info=True,
  goal="Find out <b>which sounds</b> are unclear for you, and train your <b>ear</b> to hear the difference between the right and the wrong sound.",
  why="You can only change a sound you can hear clearly. This week you <b>listen, notice and list</b> your sounds. Mouth practice starts next week.",
  plan=[("Day 1", "Read the pages on speech sounds, accent vs unclear sounds, and myths", "15"),
        ("Day 2", "Record 1 minute of reading and 1 minute of talking", "10"),
        ("Day 3", "Listen and list the sounds and words that were unclear", "10"),
        ("Day 4", "Read 1B. Ear training with your therapist's recording", "10"),
        ("Day 5", "Judge 20 of your own words: right or not yet?", "10"),
        ("Day 6", "Notice your sounds in one real conversation", "10"),
        ("Day 7", "Practice Book Week 1 check + photo to your therapist", "10")],
  ready=["I know which 1–3 sounds I am working on", "I can hear the right and wrong sound in a model",
         "I have my 1-minute recordings"],
  acts=[act(code="1A", title="Be a sound detective",
    want='You want people to <b>understand you the first time</b>.<br>But some words come out unclear, and you are not sure which sounds cause it.',
    why="Why notice first? Most people have only <b>1–3 sounds</b> that need work. Finding them saves time and effort.",
    wrong="HIDE AND RUSH", right="FIND YOUR SOUNDS",
    cap_wrong="You speak fast and avoid some words. You don't know what to fix.",
    cap_right="You record, listen calmly and list the exact sounds and words.",
    extra='<h2>Common sounds that need work</h2><table class="info"><tr><th>Sound</th><th>What may happen</th><th>Week</th></tr>'
          '<tr><td><b>S, Z</b></td><td>“Sir” sounds like “Thir” (lisp); “zero” → “jero”</td><td>3–4</td></tr>'
          '<tr><td><b>SH (श)</b></td><td>“ship” → “sip”, शहर → सहर</td><td>4</td></tr>'
          '<tr><td><b>F, V, W</b></td><td>“fan” → “phan”; “vest” ↔ “west”</td><td>5</td></tr>'
          '<tr><td><b>TH</b></td><td>“three” → “tree”; “this” → “dis”</td><td>6</td></tr>'
          '<tr><td><b>R, र, L</b></td><td>“red” → “wed”; र unclear; R and L mixed up</td><td>7–8</td></tr></table>',
    steps=["Record <b>1 minute</b> of yourself reading a short article aloud.",
           "Record <b>1 minute</b> of yourself talking about your day.",
           "Listen once. Write every word that sounded <b>unclear</b>.",
           "Look for the <b>sound</b> they share (S? R? TH?). Circle your 1–3 sounds.",
           "Write them in your <b>Practice Book</b>. Your therapist will confirm them."],
    feel="It can feel strange to hear yourself. Be kind, like a coach.",
    time="10 minutes<br>once a day", rep="1 short recording<br>every day",
    stop="Listening makes you very upset. Take a break and tell your therapist.",
    ladder=[("Alone", "listen to a recording"), ("Alone", "notice while reading"), ("Family", "notice in one chat"), ("Outside", "notice in one real talk")],
    mistakes=[("“My speech is so bad.”", "Be exact: “My S comes out like TH.”"),
              ("Trying to fix every sound at once", "Pick 1–3 sounds with your therapist")],
    challenge="Notice one word today that someone asked you to repeat. Which sound was in it?"),
   act(code="1B", title="Train your ear",
    want='You want to <b>say</b> the sound correctly.<br>But you can\'t always <b>hear</b> the difference between your sound and the right one.',
    why="Why ear training? Classic speech therapy starts with the ear: when you can hear the difference reliably, your mouth learns faster.",
    wrong="CAN'T HEAR IT", right="HEAR THE DIFFERENCE",
    cap_wrong="Both sounds seem the same to you, so you can't tell if you got it right.",
    cap_right="You hear the right and wrong sound clearly and can judge your own speech.",
    steps=["Play your therapist's <b>model recording</b> of your sound (right vs wrong).",
           "Listen with eyes closed. Say <b>“right”</b> or <b>“wrong”</b> for each one.",
           "Score yourself out of 10. Repeat until you get <b>9 or 10</b>.",
           "Now judge <b>your own</b> recorded words: right or not yet?",
           "Tick your score in the <b>Practice Book</b>."],
    feel="Like a listening game. Calm focus.",
    time="5–10 minutes<br>daily", rep="20 listening turns",
    stop="You feel frustrated. Stop and try again tomorrow.",
    ladder=[("Model", "therapist's right vs wrong"), ("Words", "pairs of words"), ("Your words", "your own recording"), ("Live", "notice while talking")],
    mistakes=[("Listening while doing other things", "Close your eyes and focus"),
              ("Judging too fast", "Listen twice before you decide")],
    challenge="Judge 10 of your own recorded words and write your score.")]),

 dict(n=2, title="Your mouth map",
  goal="Learn the <b>places in your mouth</b> where sounds are made, and feel where your tongue, lips and teeth go.",
  why="Every sound has a place. When you can feel the places, the instructions in later weeks (“tongue tip behind the top teeth”) become easy to follow.",
  plan=[("Day 1", "Read 2A. Find the 7 places with a mirror and your tongue", "10"),
        ("Day 2", "Feel the ridge behind the top teeth: say t, d, n", "10"),
        ("Day 3", "Feel the back of the tongue: say k, g", "10"),
        ("Day 4", "Read 2B. Light touch on t, d, n, l, k", "10"),
        ("Day 5", "Mirror practice: lips, teeth and tongue on 10 sounds", "10"),
        ("Day 6", "Show a family member where 3 sounds are made", "10"),
        ("Day 7", "Practice Book Week 2 check + photo to your therapist", "10")],
  ready=["I can point to the 7 places on the mouth map", "I can feel the ridge behind my top teeth",
         "I can make t, n, l and k with a light touch"],
  acts=[act(code="2A", title="Find the places in your mouth",
    want='You want to put your tongue in the <b>right place</b>.<br>But it is hard to feel what your tongue is doing inside your mouth.',
    why="Why learn the map? Sounds are made by the lips, teeth and tongue touching or coming close to different places. Knowing the names makes practice clear.",
    wrong="NO MAP", right="MOUTH MAP",
    cap_wrong="You don't know where your tongue is, so you guess.",
    cap_right="1 lips · 2 teeth · 3 ridge · 4 roof · 5 soft roof · 6 tongue tip · 7 back of tongue.",
    steps=["Look at the <b>mouth map</b>. Find each place in your own mouth.",
           "Use a <b>mirror</b>. Look at your lips, teeth and tongue tip.",
           "Touch the <b>ridge</b> (the bumpy part just behind the top teeth) with your tongue tip.",
           "Slide your tongue back along the <b>roof</b>. Feel it get soft at the back.",
           "Say <b>“t, k, p”</b>. Feel which place each one uses."],
    feel="Curious and relaxed. You are exploring, not testing.",
    time="5–10 minutes<br>daily", rep="Each place 3 times",
    stop="Anything hurts in your jaw or mouth. Stop and tell your therapist.",
    ladder=[("Look", "mirror"), ("Feel", "tongue on each place"), ("Sounds", "t, k, p"), ("Words", "top, cap, pick")],
    mistakes=[("Opening the mouth very wide", "Normal, relaxed opening"),
              ("Rushing the map", "One place at a time")],
    challenge="Show someone at home where “t” and “k” are made."),
   act(code="2B", title="Feel the places with real sounds",
    want='You want <b>control</b> of your tongue.<br>But tongue exercises from videos don\'t seem to change your speech.',
    why="Why use real sounds? Research reviews have <b>not</b> shown that tongue workouts without speech (blowing, licking, pushing) improve speech sounds. Practising the <b>sounds themselves</b> works better, so we use t, n, l, k to feel the places.",
    wrong="PRESSING HARD", right="LIGHT, EXACT TOUCH",
    cap_wrong="The tongue presses hard and spreads. Sounds get heavy and unclear.",
    cap_right="The tongue tip touches lightly at one exact place. Sounds are crisp.",
    steps=["Say <b>“t-t-t”</b> lightly. Feel the tip tap the ridge.",
           "Say <b>“nnn”</b> and <b>“lll”</b>. Feel the tip rest on the ridge.",
           "Say <b>“k-k-k”</b>. Feel the back of the tongue touch the soft roof.",
           "Say <b>“p-p-p”</b>. Feel only the lips touch.",
           "Switch fast but light: <b>“t-k, t-k, p-t-k”</b>."],
    feel="Light and quick, like tapping a phone screen.",
    time="5 minutes<br>twice a day", rep="10 of each sound",
    stop="Your jaw gets tired. Rest.",
    ladder=[("Sounds", "t · n · l · k · p"), ("Syllables", "ta · na · la · ka · pa"), ("Words", "ten · no · love · cup · pen"), ("Fast", "p-t-k slowly to fast")],
    mistakes=[("Pressing hard to be clear", "Clear sounds come from exact, light touches"),
              ("Doing non-speech tongue workouts", "Practise the sounds instead")],
    challenge="Say “pa-ta-ka” 5 times slowly, then a little faster, staying light.")]),

 dict(n=3, title="The S sound",
  goal="Say a <b>clear S</b>: tongue tip <b>behind</b> the top teeth (not between them), sides of the tongue up, air down the middle.",
  why="S is one of the most common sounds that needs work (the “lisp”). If S is not one of your sounds, your therapist may give you extra practice on your own sound this week instead.",
  plan=[("Day 1", "Read 3A. Mirror: teeth almost closed, tip behind teeth", "10"),
        ("Day 2", "Long “sssss” 10 times. Check with the Sound X-ray", "10"),
        ("Day 3", "S at the start of words: sun, sir, seven", "10"),
        ("Day 4", "Read 3B. S in the middle and end: missing, bus", "10"),
        ("Day 5", "S blends: stop, spoon, sky, school", "15"),
        ("Day 6", "S in sentences; say “Sir” clearly to someone", "10"),
        ("Day 7", "Practice Book Week 3 check + photo to your therapist", "10")],
  ready=["I can hold a clear “sssss” for 5 seconds", "I say S correctly in 8 out of 10 words",
         "My tongue stays behind my teeth"],
  acts=[act(code="3A", title="A clear S: tongue behind the teeth",
    want='You want to say <b>“Sir”</b>.<br>But it comes out like <b>“Thir”</b>.',
    why="Why? The tongue tip comes out <b>between the teeth</b>, so the air makes a “th” sound instead of a sharp “s”.",
    wrong="TONGUE BETWEEN TEETH", right="TONGUE BEHIND TEETH",
    cap_wrong="The tongue tip pokes between the teeth. It sounds like “th”.",
    cap_right="The tip stays behind the top teeth. The air hisses through a small groove.",
    steps=["Smile a little. Bring your teeth <b>almost together</b> (a tiny gap).",
           "Put your tongue tip just <b>behind the top front teeth</b>. Don't let it touch the teeth.",
           "Let the <b>sides</b> of your tongue touch the upper side teeth (like a cup).",
           "Blow a thin stream of air down the middle: <b>“sssss”</b>, like a snake.",
           "Check in a <b>mirror</b>: no tongue showing between the teeth."],
    feel="A sharp, high hiss at the front teeth. The tongue tip feels cool from the air.",
    time="5 minutes<br>3 times a day", rep="10 long “sssss”",
    stop="Your jaw is clenched hard. Relax and keep a tiny gap.",
    ladder=[("Sound", "sssss (5 seconds)"), ("Syllables", "sa · see · so · sue"), ("Words", "sun · sir · seven · sit"), ("Phrases", "See you soon · Sit, sir")],
    mistakes=[("Clenching the teeth tightly", "A tiny, relaxed gap"),
              ("Tongue touching the back of the teeth", "Just behind, not touching")],
    challenge="Say “Yes, sir” clearly to someone today."),
   act(code="3B", title="S in every part of the word",
    want='You can now say S <b>alone</b>.<br>But in the middle or end of words, and in blends like “st”, it slips back.',
    why="Why practise positions? Each position needs the tongue to move into S from a different sound. Practising start, middle, end and blends builds full control.",
    wrong="ONLY AT THE START", right="EVERYWHERE",
    cap_wrong="S is clear in “sun” but slips in “bus” or “stop”.",
    cap_right="S is clear at the start, middle and end, and in blends.",
    extra='<h2>Practice list</h2><table class="info"><tr><th>Start</th><th>Middle</th><th>End</th><th>Blends</th></tr>'
          '<tr><td>sun, sir, seven, soap, city</td><td>missing, lesson, basic, policy</td><td>bus, yes, class, price, nice</td><td>stop, spoon, sky, school, small, slow</td></tr>'
          '<tr><td>सब, साल, सीधा</td><td>असल, बसना</td><td>बस, दस, पास</td><td>स्कूल, स्टेशन</td></tr></table>',
    steps=["Warm up: <b>“sssss”</b> 5 times, tongue behind teeth.",
           "Start words: <b>sun, sir, seven</b>. Stretch the S a little: “ssun”.",
           "Middle words: <b>missing, lesson</b>. Slow down at the S.",
           "End words: <b>bus, yes, class</b>. Finish with a clear hiss.",
           "Blends: <b>stop, spoon, sky, school</b>. S first, then the next sound."],
    feel="The same sharp hiss in every position.",
    time="10 minutes<br>daily", rep="10 words per position",
    stop="You are getting fewer than 5 out of 10 right. Go back one step.",
    ladder=[("Start", "sun, sir"), ("Middle", "missing, lesson"), ("End", "bus, class"), ("Blends", "stop, school, sky")],
    mistakes=[("Rushing through the S", "Slow down a little at the S"),
              ("Practising only easy words", "Include your real words: names, places")],
    challenge="Use 5 S-words in one real conversation today, clearly.")]),

 dict(n=4, title="Z and SH",
  goal="Say <b>Z</b> as an S with the voice on (not J), and <b>SH (श)</b> with the tongue a little further back and lips rounded.",
  why="Z and SH are close cousins of S. Once your S is clear, Z and SH are easier. Many Indian speakers say Z like J (“jero”) or mix स and श; both can be changed with practice.",
  plan=[("Day 1", "Read 4A. Hand on throat: “sss” (off) then “zzz” (on)", "10"),
        ("Day 2", "Z words: zero, zoo, zone, busy, size", "10"),
        ("Day 3", "Z vs J pairs: zoo/Jew, zip/jip. Check with Sound X-ray", "10"),
        ("Day 4", "Read 4B. SH with rounded lips: “shhh”", "10"),
        ("Day 5", "S vs SH pairs: sip/ship, see/she, सहर/शहर", "15"),
        ("Day 6", "Use Z and SH in sentences, then one real chat", "10"),
        ("Day 7", "Practice Book Week 4 check + photo to your therapist", "10")],
  ready=["I can feel my voice switch on for Z", "I can say “zero” (not “jero”)",
         "I can hear and say the difference between “sip” and “ship”"],
  acts=[act(code="4A", title="Z is S with the voice on",
    want='You want to say <b>“zero”</b>.<br>But it comes out like <b>“jero”</b>.',
    why="Why? For J the tongue <b>touches</b> the roof and stops the air. For Z the tongue stays in the S place (not touching) and the <b>voice</b> buzzes.",
    wrong="TONGUE TOUCHES (J)", right="S PLACE + VOICE (Z)",
    cap_wrong="The tongue blade touches the roof. A stop, then a burst: “j”.",
    cap_right="The tongue is in the S place, not touching. Hiss + voice: “zzz”.",
    steps=["Make a long <b>“sssss”</b>. Tongue behind the teeth.",
           "Put your hand on your throat. <b>Switch your voice on</b> without moving your tongue.",
           "You get <b>“zzzzz”</b>, like a bee. Feel the buzz in your throat.",
           "Check in the <b>Sound X-ray</b>: hiss at the top + a buzz bar at the bottom.",
           "Pairs: <b>zoo / Jew, zip / jip, zone / Joan</b>. Feel the difference."],
    feel="A buzzing hiss. The tongue never touches the roof.",
    time="5 minutes<br>3 times a day", rep="10 “zzz” + 10 words",
    stop="Your tongue keeps touching. Go back to a long “sss” and add the voice slowly.",
    ladder=[("Sound", "sss → zzz"), ("Words", "zero · zoo · zone · size · busy"), ("Phrases", "zero to six · a busy zone"), ("Sentences", "My zone is busy.")],
    mistakes=[("Touching the roof for Z", "Keep the S position; just add voice"),
              ("Saying Z without voice (sounds like S)", "Hand on throat: feel the buzz")],
    challenge="Say “zero” clearly 5 times today when you say numbers (phone numbers, prices)."),
   act(code="4B", title="SH (श) vs S (स)",
    want='You want to say <b>“ship”</b> or <b>शहर</b>.<br>But it comes out like <b>“sip”</b> or <b>सहर</b>.',
    why="Why? For SH the tongue moves <b>a little back</b> from the S place and the lips <b>round and push forward</b>. This makes a lower, softer “shh”.",
    wrong="S (SHARP)", right="SH (SOFT)",
    cap_wrong="Tongue in the S place, lips flat: sharp “sss”.",
    cap_right="Tongue a little back, lips rounded: soft “shhh”, like “quiet please”.",
    steps=["Say <b>“sssss”</b>. Then slide your tongue <b>a little back</b>.",
           "Round your lips and push them <b>forward</b> a little.",
           "Blow: <b>“shhhh”</b>, like asking someone to be quiet.",
           "Check in the <b>Sound X-ray</b>: SH shows a lower band than S.",
           "Pairs: <b>sip / ship, see / she, सहर / शहर</b>."],
    feel="S feels sharp at the teeth. SH feels softer and wider, with round lips.",
    time="5 minutes<br>3 times a day", rep="10 “shhh” + 10 pairs",
    stop="Both still sound the same. Go back to ear training (1B) with these pairs.",
    ladder=[("Sound", "sss ↔ shhh"), ("Pairs", "sip/ship · see/she"), ("Words", "shop · fresh · station · शहर · शाम"), ("Sentences", "She sells fresh fish.")],
    mistakes=[("Flat lips for SH", "Round and push the lips forward"),
              ("Moving the tongue too far back", "Just a little behind the S place")],
    challenge="Say 3 SH words (shop, sure, station, शाम) clearly in conversation today.")]),

 dict(n=5, title="F, V and W",
  goal="Say <b>F</b> with the top teeth on the lower lip (not “Ph”), and tell <b>V</b> and <b>W</b> apart.",
  why="Many Hindi speakers say F like फ (lips pop) and mix V and W, because Hindi uses व for both. These are common, and are part of clear English, not a sign of a disorder. If they matter for your work or interviews, they are easy to learn.",
  plan=[("Day 1", "Read 5A. Mirror: top teeth on lower lip, “fffff”", "10"),
        ("Day 2", "F words: fan, five, first, office, laugh", "10"),
        ("Day 3", "F vs Ph pairs: fan/pan, fine/pine", "10"),
        ("Day 4", "Read 5B. V = F with voice; W = round lips", "10"),
        ("Day 5", "V vs W pairs: vest/west, vine/wine", "15"),
        ("Day 6", "F, V, W in sentences and one real chat", "10"),
        ("Day 7", "Practice Book Week 5 check + photo to your therapist", "10")],
  ready=["I can hold “fffff” with teeth on lip", "I say “five” and “office” with a soft F",
         "I can say “vest” and “west” differently"],
  acts=[act(code="5A", title="F, not Ph",
    want='You want to say <b>“fan”</b>.<br>But it comes out like <b>“phan”</b>, with the lips popping.',
    why="Why? For फ / Ph both lips press together and pop. For F the <b>top teeth rest lightly on the lower lip</b> and air flows out smoothly. No pop.",
    wrong="LIPS POP (PH)", right="TEETH ON LIP (F)",
    cap_wrong="Both lips press and burst open: a pop of air.",
    cap_right="Top teeth rest on the lower lip. A soft, steady stream of air.",
    steps=["Look in a <b>mirror</b>. Rest your <b>top teeth</b> gently on your <b>lower lip</b>.",
           "Keep the upper lip up and out of the way.",
           "Blow softly: <b>“fffff”</b>. It can last as long as your breath.",
           "Words: <b>fan, five, first, food</b>. Start with a long “ffff-an”.",
           "Pairs: <b>fan / pan, fine / pine, fast / past</b>."],
    feel="A soft, steady hiss at the lip. The lips never pop.",
    time="5 minutes<br>3 times a day", rep="10 “ffff” + 10 words",
    stop="Your lower lip hurts. Lighter touch.",
    ladder=[("Sound", "fffff"), ("Words", "fan · five · food · office · laugh"), ("Phrases", "five fans · a free form"), ("Sentences", "I work in a finance office.")],
    mistakes=[("Biting the lip hard", "Teeth rest lightly on the lip"),
              ("Stopping the air first", "F flows from the start, no pop"),],
    challenge="Say “five” and “fifty” clearly when you use numbers today."),
   act(code="5B", title="V vs W",
    want='You want to say <b>“very well”</b>.<br>But V and W sound the same: “wery vell”.',
    why="Why? V is made like F (teeth on lip) <b>with the voice on</b>. W is made with <b>rounded lips</b> and no teeth touching.",
    wrong="ROUND LIPS FOR V", right="TEETH ON LIP FOR V",
    cap_wrong="W: lips rounded like “oo”. No teeth on the lip.",
    cap_right="V: top teeth on the lower lip, voice buzzing.",
    steps=["Make <b>“fffff”</b>: teeth on lip.",
           "Switch your <b>voice on</b> without moving: <b>“vvvvv”</b>. Feel the buzz on the lip.",
           "V words: <b>very, van, video, seven</b>. Teeth on lip every time.",
           "Now W: round your lips like “oo” and open: <b>“oo-west”, “win”, “well”</b>.",
           "Pairs: <b>vest / west, vine / wine, vet / wet</b>."],
    feel="V buzzes at the lip. W is a smooth glide from round lips.",
    time="5 minutes<br>3 times a day", rep="10 V + 10 W + 10 pairs",
    stop="You get mixed up. Practise V alone for a day, then W.",
    ladder=[("Sounds", "vvv · oo-w"), ("Pairs", "vest/west · vine/wine"), ("Words", "very · video · when · always"), ("Sentences", "We have a very good view.")],
    mistakes=[("Teeth on lip for W", "W only uses round lips"),
              ("No voice for V (sounds like F)", "Feel the buzz")],
    challenge="Say “very well” clearly to someone today.")]),

 dict(n=6, title="TH sounds",
  goal="Say English <b>TH</b> with the tongue tip lightly <b>between</b> the teeth: soft TH in “think”, voiced TH in “this”.",
  why="Hindi has no exact TH, so many speakers say “tree” for “three” or “dis” for “this”. This is an accent feature, not a disorder. If you want it for work or interviews, it is one of the easier sounds to learn.",
  plan=[("Day 1", "Read 6A. Mirror: tongue tip lightly between the teeth", "10"),
        ("Day 2", "Soft TH words: think, three, thank, birthday", "10"),
        ("Day 3", "TH vs T pairs: three/tree, thin/tin", "10"),
        ("Day 4", "Read 6B. Voiced TH: the, this, that, mother", "10"),
        ("Day 5", "TH vs D pairs: they/day, then/den", "15"),
        ("Day 6", "TH in sentences and one real chat", "10"),
        ("Day 7", "Practice Book Week 6 check + photo to your therapist", "10")],
  ready=["I can say “thank you” with a soft TH", "I say “three”, not “tree”",
         "I can say “this” and “that” with a voiced TH"],
  acts=[act(code="6A", title="TH as in “think”",
    want='You want to say <b>“three”</b>.<br>But it comes out like <b>“tree”</b>.',
    why="Why? For T the tongue <b>presses on the ridge</b> and stops the air. For TH the tongue tip rests <b>lightly between the teeth</b> and air flows over it.",
    wrong="T: TONGUE ON RIDGE", right="TH: TONGUE BETWEEN TEETH",
    cap_wrong="The tongue taps the ridge behind the teeth: a hard “t”.",
    cap_right="The tongue tip peeks lightly between the teeth. Soft air flows over it.",
    steps=["Look in a <b>mirror</b>. Put your tongue tip <b>lightly between</b> your teeth.",
           "Blow gently: <b>“thhhh”</b>. Air flows over the tongue.",
           "Hold it, then add a vowel: <b>“thhh-ink”, “thhh-ree”</b>.",
           "Words: <b>think, three, thank, Thursday, birthday</b>.",
           "Pairs: <b>three / tree, thin / tin, thank / tank</b>."],
    feel="Soft air over the tongue tip. No tap or pop.",
    time="5 minutes<br>3 times a day", rep="10 “thhh” + 10 words",
    stop="You bite your tongue. Make the touch lighter.",
    ladder=[("Sound", "thhh"), ("Words", "think · three · thank · month"), ("Pairs", "three/tree · thin/tin"), ("Sentences", "Thank you for the three things.")],
    mistakes=[("Pushing the tongue far out", "Just the tip, lightly"),
              ("Tapping like T", "Let the air flow, no stop")],
    challenge="Say “Thank you” with a soft TH 5 times today."),
   act(code="6B", title="TH as in “this”",
    want='You want to say <b>“this one”</b>.<br>But it comes out like <b>“dis one”</b>.',
    why="Why? Voiced TH is the same tongue position as “think”, but the <b>voice is on</b>. D taps the ridge instead.",
    wrong="D: TONGUE ON RIDGE", right="VOICED TH",
    cap_wrong="The tongue taps the ridge: “dis”, “dat”.",
    cap_right="Tongue tip between the teeth, voice buzzing: “this”, “that”.",
    steps=["Make a soft <b>“thhhh”</b> (as in think).",
           "Switch your <b>voice on</b>: you feel a buzz on the tongue tip.",
           "Words: <b>the, this, that, they, mother, weather</b>.",
           "Phrases: <b>“this one”, “that day”, “the other”</b>.",
           "Pairs: <b>day / they, den / then, dare / there</b>."],
    feel="A buzzy, soft sound with the tongue tip between the teeth.",
    time="5 minutes<br>3 times a day", rep="10 words + 10 pairs",
    stop="It feels very forced. Practise at slow speed only this week.",
    ladder=[("Sound", "thhh → voiced"), ("Words", "the · this · that · they"), ("Phrases", "this one · the other"), ("Sentences", "They said that this is better.")],
    mistakes=[("Forgetting it in “the”", "“The” is the most common word: practise it"),
              ("Overdoing it in fast speech", "Light and quick in normal speed")],
    challenge="Use “this” and “that” clearly in one conversation today.")]),

 dict(n=7, title="The R sound",
  goal="Say a clear <b>English R</b> (tongue up, not touching, lips not doing the work) and a clear <b>Hindi र</b> (one quick tap).",
  why="R is one of the hardest sounds to change. Research on teens and young adults shows it can improve with many short, accurate practice turns and with visual feedback. Be patient: R often takes longer than other sounds.",
  plan=[("Day 1", "Read 7A. Find the R position from “ee” or “la”", "10"),
        ("Day 2", "Long “rrr” (English): tongue up, not touching", "10"),
        ("Day 3", "R words: red, run, right, around", "10"),
        ("Day 4", "Read 7B. Hindi र: one quick tap: रा, रे, री", "10"),
        ("Day 5", "र words: राम, रात, बारह, चार", "15"),
        ("Day 6", "R and र in sentences; record and send to your therapist", "10"),
        ("Day 7", "Practice Book Week 7 check + photo to your therapist", "10")],
  ready=["I can hold a clear English “rrr” for 3 seconds", "I say “red” (not “wed”) in 7 out of 10 tries",
         "My Hindi र is one quick tap"],
  acts=[act(code="7A", title="English R",
    want='You want to say <b>“red”</b>.<br>But it comes out like <b>“wed”</b> or a weak, unclear R.',
    why="Why? If the <b>lips</b> do the work, R sounds like W. For a clear R, the <b>tongue</b> lifts up inside the mouth (tip raised or tongue bunched) but does <b>not touch</b> the roof, and the sides touch the back teeth.",
    wrong="LIPS DO THE WORK", right="TONGUE UP, NOT TOUCHING",
    cap_wrong="Lips pushed forward, tongue low: it sounds like “w”.",
    cap_right="Tongue lifted, close to the roof but not touching. Sides touch the back teeth.",
    steps=["Say <b>“la”</b>. Now slide the tongue tip <b>back</b> a little so it does <b>not touch</b>.",
           "Keep the <b>sides</b> of the tongue against the upper back teeth.",
           "Turn the voice on: <b>“rrrr”</b>. Lips relaxed, not rounded.",
           "Words: <b>red, run, right, ring</b>. Start with a long “rrr-ed”.",
           "Pairs: <b>wed / red, wing / ring, white / right</b>."],
    feel="A buzz inside the mouth, with the tongue held up. Lips loose.",
    time="5–10 minutes<br>3 times a day", rep="10 “rrr” + 10 words",
    stop="Your tongue or jaw gets tired or tense. Rest. R takes time.",
    ladder=[("Sound", "rrr (3 seconds)"), ("Syllables", "ra · ree · roo"), ("Words", "red · right · around · carry"), ("Sentences", "Run around the red room.")],
    mistakes=[("Rounding the lips", "Relax the lips; the tongue does the work"),
              ("Touching the roof", "Close, but not touching")],
    challenge="Record 10 R-words and send them to your therapist for feedback."),
   act(code="7B", title="Hindi र: one quick tap",
    want='You want a clear <b>र</b> in words like <b>राम, बारह, चार</b>.<br>But it sounds like ल, or like a soft English R, or it disappears.',
    why="Why? Hindi र is a <b>single quick tap</b> of the tongue tip on the ridge, like a very fast “d” in the middle of a word. It is different from English R.",
    wrong="NO TAP", right="ONE QUICK TAP",
    cap_wrong="The tongue does not tap, or it rests like ल.",
    cap_right="The tongue tip flicks up and taps the ridge once, very quickly.",
    steps=["Say <b>“ta-da, ta-da”</b> fast. Feel the tip tap the ridge.",
           "Say <b>“bada”</b> very fast: the d becomes a tap like र.",
           "Syllables: <b>रा, रे, री, रो</b>. One quick tap each.",
           "Words: <b>राम, रात, बारह, चार, घर</b>.",
           "Sentences: <b>“मेरा घर बारह नंबर पर है।”</b>"],
    feel="A light, quick flick. Not a long buzz.",
    time="5 minutes<br>3 times a day", rep="10 syllables + 10 words",
    stop="It becomes a long rolled “rrrr”. One tap is enough.",
    ladder=[("Tap", "ta-da fast"), ("Syllables", "रा · रे · री · रो"), ("Words", "राम · बारह · चार · घर"), ("Sentences", "मेरा घर बारह नंबर पर है।")],
    mistakes=[("Holding the tongue on the ridge (sounds like ल)", "Tap and let go"),
              ("Using English R in Hindi words", "Hindi र is a tap")],
    challenge="Say your address or phone number in Hindi with a clear र today.")]),

 dict(n=8, title="The L sound, and R vs L",
  goal="Say a clear <b>L</b> (tip on the ridge, air around the sides), and keep <b>R and L</b> apart in words.",
  why="L is made by touching the ridge with the tongue tip while the voice flows around the sides. Once R and L each feel different, practising them side by side helps you keep them apart.",
  plan=[("Day 1", "Read 8A. Tip on the ridge: “lllll”", "10"),
        ("Day 2", "L words at the start: light, love, late", "10"),
        ("Day 3", "L at the end: ball, school, feel", "10"),
        ("Day 4", "Read 8B. R vs L pairs: right/light, road/load", "10"),
        ("Day 5", "Record 20 pairs. Score yourself", "15"),
        ("Day 6", "R and L in sentences and one real chat", "10"),
        ("Day 7", "Practice Book Week 8 check + photo to your therapist", "10")],
  ready=["I can hold a clear “lll”", "I say L at the start and end of words",
         "I get 8 out of 10 R vs L pairs right"],
  acts=[act(code="8A", title="A clear L",
    want='You want to say <b>“light”</b> or <b>“school”</b> clearly.<br>But the L is weak, or sounds like R or W.',
    why="Why? For L the tongue tip <b>touches the ridge</b> and stays there while the voice flows out <b>around the sides</b> of the tongue.",
    wrong="TONGUE NOT TOUCHING", right="TIP ON THE RIDGE",
    cap_wrong="The tongue tip stays up without touching: it sounds like R.",
    cap_right="The tip touches the ridge. The voice flows around the sides.",
    steps=["Put your tongue tip on the <b>ridge</b> behind the top teeth.",
           "Keep it there and turn on your voice: <b>“lllll”</b>.",
           "Feel the voice flow <b>around the sides</b> of the tongue.",
           "Start words: <b>light, love, late, lunch</b>.",
           "End words: <b>ball, school, feel, hotel</b>. Tip touches at the end."],
    feel="The tip rests on the ridge. A smooth, singing sound.",
    time="5 minutes<br>3 times a day", rep="10 “lll” + 20 words",
    stop="Your tongue gets tired. Rest.",
    ladder=[("Sound", "lllll"), ("Start", "light · love · late"), ("End", "ball · school · feel"), ("Sentences", "Let's have lunch at the hotel.")],
    mistakes=[("Dropping the L at the end (“schoo”)", "Touch the ridge at the end"),
              ("Pressing hard", "A light, steady touch")],
    challenge="Say “Hello” and “All the best” clearly today."),
   act(code="8B", title="Keep R and L apart",
    want='You want <b>“right”</b> to sound different from <b>“light”</b>.<br>But they sound the same when you speak fast.',
    why="Why? R and L are made in nearly the same area. The difference is <b>touching</b> (L) or <b>not touching</b> (R). Practising pairs trains your ear and tongue together.",
    wrong="SAME SOUND", right="TWO DIFFERENT SOUNDS",
    cap_wrong="R and L blur together. The listener can't tell which word you mean.",
    cap_right="L touches the ridge. R lifts without touching. Each word is clear.",
    steps=["Say <b>“lll”</b> (touch), then <b>“rrr”</b> (lift, don't touch). Feel the change.",
           "Slowly: <b>“lll-ight”, “rrr-ight”</b>.",
           "Pairs: <b>right / light, road / load, rice / lice, pray / play</b>.",
           "<b>Record</b> 20 pair words. Score yourself out of 20.",
           "Sentences: <b>“The road is long.” “Play the right role.”</b>"],
    feel="You can feel the touch for L and the lift for R.",
    time="10 minutes<br>daily", rep="20 pairs",
    stop="You score below 12 out of 20. Go back to single sounds.",
    ladder=[("Sounds", "lll ↔ rrr"), ("Pairs", "right/light · road/load"), ("Phrases", "real life · long road"), ("Sentences", "Please play the right role.")],
    mistakes=[("Speeding up too early", "Clear first, then faster"),
              ("Guessing your score", "Record and listen")],
    challenge="Use 3 R words and 3 L words clearly in one conversation today.")]),

 dict(n=9, title="From words to sentences",
  goal="Keep your new sounds clear in <b>word pairs, sentences and reading</b>, not just in single words.",
  why="Classic speech therapy moves step by step: sound → syllables → words → phrases → sentences → conversation. Research on motor learning suggests mixing different words and contexts helps the new sound carry over to real talk.",
  plan=[("Day 1", "Read 9A. 20 word pairs with your sound", "10"),
        ("Day 2", "Mixed list: your sound in different words and positions", "10"),
        ("Day 3", "Read 9B. 10 sentences with your sound. Underline it first", "15"),
        ("Day 4", "Read a paragraph aloud. Mark the sound each time", "15"),
        ("Day 5", "Record the paragraph. Count correct sounds", "15"),
        ("Day 6", "Read aloud to someone at home", "10"),
        ("Day 7", "Practice Book Week 9 check + photo to your therapist", "10")],
  ready=["I get 9 out of 10 word pairs right", "My sound is correct in 8 out of 10 sentences",
         "I can read a paragraph with my sound mostly correct"],
  acts=[act(code="9A", title="Word pairs (minimal pairs)",
    want='You want people to hear <b>the word you mean</b>.<br>But “sip” and “ship”, or “wet” and “vet”, sound the same when you say them.',
    why="Why pairs? Two words that differ by only your sound make the difference <b>matter</b>. If the listener picks the right word, your sound was clear.",
    wrong="LISTENER GUESSES", right="LISTENER KNOWS",
    cap_wrong="Both words sound the same. The listener has to guess.",
    cap_right="Each word is clear. The listener points to the right one.",
    extra='<h2>Pair lists</h2><table class="info"><tr><th>Sound</th><th>Pairs</th></tr>'
          '<tr><td>S / TH</td><td>sink–think · sum–thumb · mass–math</td></tr><tr><td>S / SH</td><td>sip–ship · see–she · save–shave</td></tr>'
          '<tr><td>Z / J</td><td>zoo–Jew · zip–jip · zest–jest</td></tr><tr><td>F / P</td><td>fan–pan · fine–pine · fast–past</td></tr>'
          '<tr><td>V / W</td><td>vest–west · vine–wine · vet–wet</td></tr><tr><td>TH / T</td><td>three–tree · thin–tin · thank–tank</td></tr>'
          '<tr><td>R / W, R / L</td><td>red–wed · ring–wing · right–light · road–load</td></tr></table>',
    steps=["Choose <b>10 pairs</b> for your sound from the list.",
           "Ask a family member to <b>point</b> to the word they hear.",
           "Say one word from each pair in a <b>random</b> order.",
           "<b>Record</b> and count how many they got right.",
           "Aim for <b>9 out of 10</b>. Then try new pairs."],
    feel="Like a game. The listener's answer is your feedback.",
    time="10 minutes<br>daily", rep="10–20 pairs",
    stop="You score below 6. Go back to single words for that sound.",
    ladder=[("Alone", "say both, slowly"), ("Partner", "partner points"), ("Random", "random order"), ("Faster", "normal speed")],
    mistakes=[("Always saying them in the same order", "Mix the order so the listener must listen"),
              ("Exaggerating the sound", "Clear, but natural")],
    challenge="Play the pointing game with someone at home today."),
   act(code="9B", title="Sentences and reading",
    want='You want your sound to stay clear in <b>full sentences</b>.<br>But it slips when you are thinking about what to say.',
    why="Why? In sentences, your brain is busy with meaning, so the old habit comes back. Practising with your sound <b>marked</b>, then unmarked, builds automatic control.",
    wrong="SLIPS IN SENTENCES", right="CLEAR IN SENTENCES",
    cap_wrong="The sound is clear in words but slips in fast sentences.",
    cap_right="You slow down a little on your sound and it stays clear.",
    steps=["Write <b>10 sentences</b> with your sound. <b>Underline</b> it each time.",
           "Read them at a <b>slightly slow</b> speed.",
           "Read a <b>paragraph</b> (news or a book). Mark your sound with a pencil first.",
           "<b>Record</b> it. Count correct sounds out of 10.",
           "Read the same paragraph <b>without marks</b>. Count again."],
    feel="Focused but calm. A little slower than usual is fine.",
    time="15 minutes<br>daily", rep="10 sentences + 1 paragraph",
    stop="Your score drops a lot. Go back to marked sentences.",
    ladder=[("Marked", "short sentences"), ("Marked", "paragraph"), ("Unmarked", "paragraph"), ("Talking", "describe a picture")],
    mistakes=[("Reading too fast", "Slow down a little on your sound"),
              ("Only practising the same sentences", "Use new text each day")],
    challenge="Read one news paragraph aloud today and count your correct sounds.")]),

 dict(n=10, title="Into real conversation",
  goal="Use your new sounds in <b>everyday talk</b>, and learn to <b>catch and fix</b> slips yourself.",
  why="Carryover into conversation is the hardest step. Studies on self-monitoring show that people who learn to notice and correct their own sounds carry them over faster. Feedback tools (mirror, recording, the Sound X-ray) help, and you use them less and less over time.",
  plan=[("Day 1", "Read 10A. Talk for 1 minute; catch your slips", "10"),
        ("Day 2", "Choose 1 “sound time” each day (meals, a call)", "10"),
        ("Day 3", "Read 10B. Sound X-ray + mirror practice", "15"),
        ("Day 4", "Record a 2-minute chat. Count correct sounds", "15"),
        ("Day 5", "Ask a family member to signal when they hear a slip", "10"),
        ("Day 6", "Two “sound times” today", "10"),
        ("Day 7", "Practice Book Week 10 check + photo to your therapist", "10")],
  ready=["I can catch most of my slips in a 1-minute talk", "My sound is correct 7–8 times out of 10 in conversation",
         "I use feedback tools less than before"],
  acts=[act(code="10A", title="Catch it and fix it",
    want='You want your sound to be clear <b>without thinking</b>.<br>But in normal talk, you only notice your slips later, or never.',
    why="Why? Noticing your own slips (self-monitoring) is the bridge from practice to real life. Each time you catch and fix a slip, the new habit gets stronger.",
    wrong="IGNORE THE SLIP", right="CATCH AND FIX",
    cap_wrong="The old sound comes out and you keep going without noticing.",
    cap_right="You notice the slip, say the word again correctly, and continue.",
    steps=["Talk for <b>1 minute</b> about your day. Listen to yourself.",
           "When you hear a slip, <b>tick</b> a box on a paper.",
           "Say the word <b>again</b>, correctly, calmly. Then continue.",
           "Count: <b>correct ✓ vs slips ✗</b>. Write the score.",
           "Pick one <b>“sound time”</b> each day (dinner, a call) to use your sound on purpose."],
    feel="Calm and aware. A slip is information, not failure.",
    time="10 minutes<br>daily", rep="1–2 “sound times” a day",
    stop="Checking every word makes you anxious. Only check your 1–2 sounds, for short times.",
    ladder=[("Alone", "1 minute talk"), ("Family", "dinner chat"), ("Friends", "a short call"), ("Outside", "shop or office")],
    mistakes=[("Stopping to correct every word in public", "In public, just note it; practise later"),
              ("Getting angry at slips", "A slip you notice is progress")],
    challenge="Have one 5-minute “sound time” today and count your correct sounds."),
   act(code="10B", title="See and hear yourself",
    want='You want to <b>know</b> your sound is right.<br>But it is hard to judge while you are speaking.',
    why="Why feedback? Seeing your sound (in a mirror or the Sound X-ray) or hearing it on a recording gives you clear information. Studies of visual feedback show faster learning for some people. Use it often at first, then less.",
    wrong="NO FEEDBACK", right="SEE AND HEAR IT",
    cap_wrong="You guess whether the sound was right.",
    cap_right="The mirror, recording or Sound X-ray shows you.",
    steps=["<b>Mirror</b>: check your lips, teeth and tongue tip on your sound.",
           "<b>Record</b> 10 words. Listen back and score them.",
           "Open the <b>Sound X-ray</b> in the Vocalzz Speech Lab. Say your sound; compare with the example.",
           "S should show a <b>high bright band</b>; SH a <b>lower band</b>.",
           "Each day, do the first turn <b>without</b> feedback, then check."],
    feel="Curious, like checking a fitness tracker.",
    time="10 minutes<br>daily", rep="10 words + 5 X-ray tries",
    stop="You can't do anything without the tool. Reduce it slowly with your therapist.",
    ladder=[("Mirror", "every word"), ("Recording", "after each list"), ("X-ray", "first try, then check"), ("None", "check once a day")],
    mistakes=[("Using the tool forever", "Use it less each week"),
              ("Comparing with other people", "Compare with your own past scores")],
    challenge="Say your 5 hardest words with no feedback, then check them with a recording.")]),

 dict(n=11, title="Interviews and fast talk",
  goal="Keep your sounds clear on <b>interview words</b> (your name, numbers, college, company) and when talking <b>fast or on the phone</b>.",
  why="Interviews and phone calls add pressure and speed, so old sounds come back. Practising the exact words you will need, and slowing down a little on key words, keeps you clear when it matters.",
  plan=[("Day 1", "Read 11A. List your interview words. Mark your sounds", "15"),
        ("Day 2", "Say them 5 times each, clearly", "10"),
        ("Day 3", "Numbers practice: six, sixty, three, thirteen, seventy", "10"),
        ("Day 4", "Read 11B. Speed ladder: slow → medium → normal", "15"),
        ("Day 5", "Phone practice: call someone and say your details", "10"),
        ("Day 6", "Mock interview; record it and count your sounds", "20"),
        ("Day 7", "Practice Book Week 11 check + photo to your therapist", "10")],
  ready=["My interview words are clear", "My numbers are clear (six, sixty, three)",
         "I keep 8 out of 10 sounds clear at normal speed"],
  acts=[act(code="11A", title="Your interview words",
    want='You want to sound <b>clear and professional</b> in interviews.<br>But your name, college or numbers have your hardest sounds.',
    why="Why? The words you say most in interviews are the ones people judge you on. Practising <b>your exact words</b> makes them automatic.",
    wrong="UNPRACTISED", right="READY WORDS",
    cap_wrong="Key words come out unclear when you are nervous.",
    cap_right="You have practised your key words so often that they come out clearly.",
    extra='<h2>Your interview word list</h2><table class="info"><tr><td><b>About you</b></td><td>name · city · college · degree · company · job title</td></tr>'
          '<tr><td><b>Numbers</b></td><td>six · sixty · seven · three · thirteen · thirty · percentage · salary</td></tr>'
          '<tr><td><b>Common words</b></td><td>experience · skills · project · responsibility · thank you · this role</td></tr></table>',
    steps=["Write your <b>interview words</b> (use the list). Underline your sounds.",
           "Say each word <b>5 times</b>, clearly and slowly.",
           "Put them in sentences: <b>“I have six years of experience.”</b>",
           "<b>Record</b> your “Tell me about yourself”. Count your sounds.",
           "Do a <b>mock interview</b> with a friend, family member or your therapist."],
    feel="Prepared and confident. These words feel familiar.",
    time="15 minutes<br>daily", rep="Each word 5 times + 1 answer",
    stop="You start to feel very anxious. Shorter practice, more often.",
    ladder=[("Words", "your list"), ("Sentences", "about you"), ("Answer", "Tell me about yourself"), ("Mock", "with a person")],
    mistakes=[("Learning a full script word by word", "Learn key words and the 4 parts"),
              ("Rushing numbers", "Slow down on numbers and names")],
    challenge="Record your introduction today and send it to your therapist."),
   act(code="11B", title="Clear at normal speed and on the phone",
    want='You want to be clear when you <b>talk fast</b> or on the <b>phone</b>.<br>But at speed, the old sounds come back.',
    why="Why? Speed and pressure make the brain go back to old habits. A <b>speed ladder</b> (slow → medium → normal) and slowing down on <b>key words only</b> keep you clear.",
    wrong="TOO FAST", right="CLEAR SPEED",
    cap_wrong="Fast talk: sounds blur and the listener asks you to repeat.",
    cap_right="Normal speed, with a tiny slow-down on key words.",
    steps=["Read a sentence <b>slowly</b> with all sounds clear.",
           "Read it at <b>medium</b> speed. Then <b>normal</b> speed.",
           "On the <b>phone</b>, slow down a little on names and numbers.",
           "<b>Record</b> a 1-minute phone-style talk. Count your sounds.",
           "In a <b>group</b>, use your sound clearly in one comment."],
    feel="Natural speed, with control. Slightly slower than rushing.",
    time="10 minutes<br>daily", rep="5 sentences × 3 speeds",
    stop="Your score drops below 6 at normal speed. Stay at medium for a week.",
    ladder=[("Slow", "reading"), ("Medium", "reading"), ("Normal", "talking"), ("Phone", "a real call")],
    mistakes=[("Speeding up when nervous", "Slow down on key words"),
              ("Spelling out every sound", "Clear, but natural rhythm")],
    challenge="Make one phone call today and say your name and number clearly.")]),

 dict(n=12, title="Keeping your sounds clear",
  goal="Keep your new sounds for the long term with a <b>10-minute routine</b> and a <b>plan for slip days</b>.",
  why="New sounds can slip back under stress, speed or tiredness. A short routine and a clear plan help you keep your progress after the programme.",
  plan=[("Day 1", "Read 12A. Write your 10-minute routine", "10"),
        ("Day 2", "Do the routine; note how it went", "10"),
        ("Day 3", "Read 12B. Write your slip-day plan", "10"),
        ("Day 4", "Fill in the “Before vs after” page in the Practice Book", "15"),
        ("Day 5", "Record 1 minute reading + talking. Compare with Week 1", "15"),
        ("Day 6", "Book your first follow-up call for doubts", "5"),
        ("Day 7", "Practice Book Week 12 check + photo to your therapist", "10")],
  ready=["I have a 10-minute routine I can keep", "I have a slip-day plan",
         "I have compared my Week 1 and Week 12 recordings"],
  acts=[act(code="12A", title="Your 10-minute routine",
    want='You want to <b>keep</b> your new sounds.<br>But after the programme, you might stop practising.',
    why="Why? Short, regular practice keeps the new sound automatic. It is easier to keep a sound than to relearn it.",
    wrong="STOP COMPLETELY", right="10 MINUTES A DAY",
    cap_wrong="You stop all practice. Old sounds slowly come back.",
    cap_right="A short daily routine keeps your sounds clear.",
    steps=["<b>2 min</b>: ear check: listen to your model recording.",
           "<b>2 min</b>: your sounds alone and in syllables.",
           "<b>2 min</b>: word pairs with your sounds.",
           "<b>2 min</b>: read a short paragraph with your sounds.",
           "<b>2 min</b>: record 30 seconds of talk and score it. Tick your Practice Book."],
    feel="Quick and easy, like brushing your teeth.",
    time="10 minutes<br>every day", rep="Daily, for 6 months",
    stop="Slips are increasing for 2 weeks. Contact your therapist.",
    ladder=[("Daily", "full routine"), ("Busy days", "2 minutes of pairs"), ("Before big days", "interview words"), ("Monthly", "1-minute recording check")],
    mistakes=[("Only practising before interviews", "A little every day works better"),
              ("Skipping the recording", "Recording keeps you honest")],
    challenge="Choose a fixed time for your routine and write it in your Practice Book."),
   act(code="12B", title="When sounds slip back",
    want='You want to stay calm when <b>an old sound comes back</b>.<br>But a stressful day or fast talking can bring slips.',
    why="Why have a plan? Slips are normal, especially when tired or rushed. Knowing what to do turns a slip day into a short reminder, not a return to the start.",
    wrong="GIVE UP", right="FOLLOW YOUR PLAN",
    cap_wrong="You think “It's back, I can't do it”, and stop practising.",
    cap_right="You notice, slow down, go back one ladder step, and practise for a few days.",
    steps=["<b>Notice</b>: which sound slipped, and when (tired, fast, nervous)?",
           "<b>Slow down</b> a little in your next conversations.",
           "Go back <b>one ladder step</b> for 3 days (for example, from talk to sentences).",
           "<b>Record</b> and score yourself after 3 days.",
           "Still slipping after <b>2 weeks</b>? Book a follow-up call with your therapist."],
    feel="Calm and in control. You know what to do.",
    time="As needed", rep="3 days of extra practice",
    stop="You feel very low about your speech. Talk to your therapist.",
    ladder=[("Notice", "which sound, when"), ("Slow", "key words"), ("Step back", "one ladder step"), ("Check", "therapist call if needed")],
    mistakes=[("“I've lost it all.”", "One slip day doesn't erase your progress"),
              ("Waiting months before asking", "2 weeks: book a follow-up call")],
    challenge="Write your slip-day plan in your Practice Book today.")]),
]

INFOS = [
 '''<div class="kicker">Week 1 · Understand</div><h1>How speech sounds are made</h1>
<p class="lead">Every sound is made by the <b>lips, teeth and tongue</b> touching or coming close to a place in the mouth, while air (and sometimes voice) flows out.</p>
<h2>Your mouth map</h2><div class="pair2"><div>%%MAP%%</div><div><table class="info"><tr><td><b>1</b> Lips</td><td>p, b, m, w</td></tr>
<tr><td><b>2</b> Teeth</td><td>f, v (teeth on lip) · th (tongue between teeth)</td></tr><tr><td><b>3</b> Ridge</td><td>t, d, n, l, s, z, र</td></tr>
<tr><td><b>4</b> Roof</td><td>sh, ch, j, y</td></tr><tr><td><b>5</b> Soft roof</td><td>k, g</td></tr><tr><td><b>6</b> Tongue tip</td><td>most front sounds</td></tr><tr><td><b>7</b> Back of tongue</td><td>k, g</td></tr></table></div></div>
<h2>Voice on or off?</h2><p class="sm2">Put your hand on your throat. Say “sss” (voice <b>off</b>) then “zzz” (voice <b>on</b>): you feel a buzz. The same pairs: f/v, s/z, th (think)/th (this), p/b, t/d, k/g.</p>
<div class="note">💡 When a sound is unclear in teens and adults, it is often a <b>habit</b> learned in childhood: the tongue or lips go to a slightly wrong place. Habits can be changed with the right practice.</div>''',
 '''<div class="kicker">Week 1 · Understand</div><h1>Unclear sounds or accent?</h1>
<p class="lead">Speech therapy bodies are clear: <b>an accent is not a disorder</b>. Everyone has an accent. This programme is about <b>clarity</b>, so people understand you easily, in the way <b>you</b> want to speak.</p>
<table class="info"><tr><th></th><th>Sound error (misarticulation)</th><th>Accent feature</th></tr>
<tr><td><b>What it is</b></td><td>A sound made in a different way from how speakers of your own language usually make it (for example a lisp on S, or W for R)</td><td>A normal way of saying English sounds that comes from your first language (for example F said like फ, or TH like ट)</td></tr>
<tr><td><b>Is it a problem?</b></td><td>It can make speech harder to understand or draw attention</td><td>No. It is your choice whether to change it, for example for interviews or work</td></tr>
<tr><td><b>In this book</b></td><td>S, Z, SH, R, L, र (Weeks 3–4, 7–8)</td><td>F, V/W, TH (Weeks 5–6), only if you want them</td></tr></table>
<h2>S: right vs lisp</h2>%%SPAIR%%
<p class="sm2">Left: tongue behind the teeth (clear S). Right: tongue between the teeth (lisp).</p>''',
 '''<div class="kicker">Week 1 · Understand</div><h1>Why it happens, and myths vs facts</h1>
<table class="info"><tr><td><b>Learned habits</b></td><td>Most unclear sounds in adults are habits from childhood that were never fully corrected. About 1–2 in 100 young people still have a sound error in their teens.</td></tr>
<tr><td><b>Hearing</b></td><td>If you can't hear a sound well, it is harder to say. A hearing check may be advised.</td></tr>
<tr><td><b>Mouth structure</b></td><td>Teeth gaps, braces or (rarely) a tight tongue-tie can affect some sounds. Your therapist may suggest a dentist or doctor.</td></tr>
<tr><td><b>Other speech conditions</b></td><td>After a stroke, injury or in some medical conditions, speech can become unclear in a different way. This book is <b>not</b> designed for that: please see your therapist.</td></tr></table>
<table class="mf"><tr><th>Myth</th><th>Fact</th></tr>
<tr><td class="myth">✗ Adults can't change how they say sounds.</td><td class="fact">✓ Teens and adults can learn new sounds with regular, focused practice. Some sounds (like R) take longer.</td></tr>
<tr><td class="myth">✗ Tongue exercises (blowing, licking, pushing) fix speech.</td><td class="fact">✓ Research has not shown this. Practising the <b>sounds themselves</b> works better.</td></tr>
<tr><td class="myth">✗ Cutting the tongue-tie always fixes speech.</td><td class="fact">✓ Tongue-tie rarely causes adult speech errors. Only a doctor can decide if it matters.</td></tr>
<tr><td class="myth">✗ An Indian accent is wrong.</td><td class="fact">✓ An accent is not a disorder. Changing it is your choice.</td></tr></table>
<div class="cando"><div class="good"><b>✓ It can help you</b><ul><li>say your target sounds clearly</li><li>be understood the first time</li><li>feel confident in interviews and calls</li></ul></div>
<div class="bad"><b>✗ No one can honestly promise</b><ul><li>a fixed result in a fixed time</li><li>that every sound will change equally fast</li></ul><p>Every person is different. Progress depends a lot on <b>regular practice</b>.</p></div></div>''',
]

U = dict(
 tag="Clear Sounds · English", ptag="Practice Book · Clear Sounds", chips=("Clear Sounds", "English"),
 hb_cover=("Clear Sounds Handbook", "12-week step-by-step practice guide for teens and adults", "Version 1 · research-based · Shared week by week by your therapist"),
 welcome='''<div class="kicker">Start here</div><h1>Welcome</h1>
<p class="lead">This handbook is your step-by-step guide for the next 12 weeks. It explains <b>what to practise</b>, <b>how to do it</b>, <b>how it should feel</b> and <b>for how long</b>, with a picture for every step. You can follow it on your own between sessions.</p>
<h2>How to use this handbook</h2><div class="tiles">
<div class="tile"><div class="ti">🎯</div><b>Only your sounds</b><p>Your therapist will tell you which sound weeks you need. Skip sounds you already say clearly.</p></div>
<div class="tile"><div class="ti">📅</div><b>One week at a time</b><p>Your therapist shares the pages for each week. Don't skip ahead.</p></div>
<div class="tile"><div class="ti">⏱</div><b>10–15 minutes a day</b><p>Many short, correct tries every day work better than one long session.</p></div>
<div class="tile"><div class="ti">👣</div><b>Follow the steps exactly</b><p>Every activity has numbered steps with a picture for each.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Fill in your Practice Book</b><p>Write what you did and how many tries were correct.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo every Sunday</b><p>Photo your Practice Book page and WhatsApp it to your therapist.</p></div></div>
<h2>How every activity works</h2>
<div class="howpg"><div><span class="pg">Page 1 · Understand it</span><ol><li>The problem: what you want to say, and what happens</li><li>Why it happens</li><li>Wrong vs right pictures</li></ol></div>
<div><span class="pg">Page 2 · Do it</span><ol><li>5 numbered steps, each with a picture</li><li>How it should feel · how long · how many times · when to stop</li><li>Practice ladder, common mistakes, a real-life challenge</li></ol></div></div>
<div class="note warn"><b>Please read:</b> This is a general guide for practising speech sounds. It is not a personal treatment plan and does not replace your sessions. An accent is not a disorder: changing it is your choice. Every person is different, and no one can honestly promise a result in a fixed time.</div>''',
 journey='''<div class="kicker">Your plan</div><h1>Your 3-month journey</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">Weeks 1–2</div><b>Hear and feel</b><p>Find your sounds · ear training · mouth map</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">Weeks 3–8</div><b>Your sounds</b><p>S · Z · SH · F · V/W · TH · R · र · L (only the ones you need)</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">Weeks 9–10</div><b>Into speech</b><p>Word pairs · sentences · catch and fix</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">Weeks 11–12</div><b>Real life</b><p>Interviews · phone · keeping it</p></div></div>
<h2>Your programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, 30 minutes each, within 3 months</span></div>
<div><b>12</b><span>weeks of handbook pages, shared week by week</span></div>
<div><b>1</b><span>Practice Book to log your daily practice and progress</span></div>
<div><b>3–4</b><span>follow-up calls for doubts, up to one a month, for 6 months</span></div></div>
<h2>Your daily practice (10–15 minutes)</h2><div class="daily">
<div><span class="dm">2 min</span><b>Ear check</b><p>Listen to the right vs wrong model of your sound</p></div>
<div><span class="dm">10 min</span><b>This week's skill</b><p>Many short, correct tries, following the steps</p></div>
<div><span class="dm">3 min</span><b>Real life</b><p>Do the challenge, then write it in your Practice Book</p></div></div>
<div class="note">💡 <b>Not your sound this week?</b> Use the time for extra practice on your own sounds, as your therapist advises.</div>''',
 approach='''<div class="kicker">Our approach</div><h1>How this programme works, and why</h1>
<p class="lead">This handbook is based on published research and guidance from speech therapy bodies. It combines four parts:</p>
<table class="info"><tr><th>Part</th><th>What it is</th><th>What the research says</th></tr>
<tr><td><b>1. Ear training</b><br><span class="sm">Week 1, then daily</span></td><td>Hearing the right vs wrong sound, in models and in your own speech</td><td>Part of classic articulation therapy; helps you judge your own tries.</td></tr>
<tr><td><b>2. Step-by-step sound practice</b><br><span class="sm">Weeks 2–9</span></td><td>Each sound from alone → syllables → words → sentences → talk, with mirror and pictures</td><td>The standard method in speech therapy guidance. Practising <b>sounds</b> works better than tongue workouts without speech.</td></tr>
<tr><td><b>3. Feedback</b><br><span class="sm">Weeks 3–10</span></td><td>Mirror, recordings and the Sound X-ray, used less over time</td><td>Visual feedback helps some teens and adults learn faster, especially for hard sounds like R.</td></tr>
<tr><td><b>4. Carryover</b><br><span class="sm">Weeks 10–12</span></td><td>Catching and fixing your own slips; real-life words</td><td>Self-monitoring helps new sounds carry over into conversation.</td></tr></table>
<h2>Your two scores (use them every day)</h2>
<div class="scales"><div><b>Correct out of 10</b><div class="sc"><i style="background:#21a366">10</i><i style="background:#8cc56a">8</i><i style="background:#f5c33b">6</i><i style="background:#ef7a3b">4</i><i style="background:#e0464a">2</i></div><p>Say 10 tries. Count how many were correct. Move up the ladder at <b>8 or more</b>.</p></div>
<div><b>Natural: 1 to 9</b><div class="sc">%%SC%%</div><p>1 = sounds completely natural · 9 = very slow or careful</p></div></div>
<h2>Your goals are yours</h2><div class="note">Some people want one sound fixed for interviews. Some want to be understood on the phone. Some want to change a few accent features for work. <b>All of these are good goals.</b> Your therapist will agree your sounds with you.</div>''',
 back='''<div class="kicker">Well done</div><h1>You've completed 12 weeks</h1>
<p class="lead">Whatever your progress looks like, you have learned how your sounds work and how to practise them. Keep going.</p>
<div class="prog"><div><b>✓</b><span>Keep your 10-minute daily routine (12A)</span></div><div><b>✓</b><span>Keep catching and fixing slips (10A)</span></div>
<div><b>✓</b><span>Use your slip-day plan (12B)</span></div><div><b>✓</b><span>Book your follow-up calls for doubts</span></div></div>
<h2>Need help?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (7 days a week) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">This handbook is general guidance for practising speech sounds. It is not a personal treatment plan and does not replace sessions with your therapist. An accent is not a disorder. Every person is different.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. For the use of the person named on the cover only. Please do not copy or share.</p>''',
 pb=dict(
  how='''<div class="kicker">Start here</div><h1>How to use your Practice Book</h1>
<p class="lead">This book is where you write <b>what you practised</b> and <b>how many tries were correct</b>. It helps you see your own progress, and it helps your therapist guide you.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print it</b><p>Print the pages, or write on them in a PDF app.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Every day: Daily log</b><p>2 minutes after practice: date, minutes, activities, how easy (1–5), correct out of 10, natural (1–9).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: Weekly check</b><p>Rate your week, write a win, a real-life try, and your questions.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo</b><p>Photo the 2 pages and WhatsApp them to <b>+91 99106 71188</b>.</p></div>
<div class="tile"><div class="ti">❓</div><b>Questions box</b><p>Write doubts as they come. Ask them in your next session.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Only you and your therapist see this. Be honest. There are no wrong answers.</p></div></div>
<h2>How to rate “How easy was it?”</h2><div class="ease">
<div><b>1</b>Very hard</div><div><b>2</b>Hard</div><div><b>3</b>Okay</div><div><b>4</b>Easy</div><div><b>5</b>Very easy</div></div>
<h2>How to rate how worried you are about your speech in a situation (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">“Correct out of 10” and “Natural (1–9)” are explained on <b>page 5 of your Handbook</b>.</div>''',
  gauge=dict(g_aim="Calm: 2", g_hard="Very worried: 9", g_scale="0 = not worried at all · 10 = the most worried I can imagine"),
  situations=["Saying my name", "Saying numbers / phone number", "Phone calls", "Answering in class / meetings", "Ordering food or shopping",
              "Interviews", "Group discussions", "Presentations", "Talking to new people", "Reading aloud"],
  start='''<div class="kicker">Before Week 1</div><h1>My starting point</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. You'll fill in the same page again in Week 12 and compare.</p>
<h2>How worried am I about my speech here? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Do I avoid it?</th></tr>%%ROWS%%</table>
<h2>My sounds (agreed with my therapist)</h2><table class="pt cnt"><tr><th>Sound</th><th>Words: correct /10</th><th>Sentences: correct /10</th><th>Talking: correct /10</th></tr>
<tr><td>1.</td><td></td><td></td><td></td></tr><tr><td>2.</td><td></td><td></td><td></td></tr><tr><td>3.</td><td></td><td></td><td></td></tr></table>
<h2>My 3 goals for this programme</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">Week 12</div><h1>Before vs after</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. Then compare it with your starting point.</p>
<h2>How worried am I about my speech here? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Do I avoid it?</th></tr>%%ROWS%%</table>
<h2>My sounds now</h2><table class="pt cnt"><tr><th>Sound</th><th>Words: correct /10</th><th>Sentences: correct /10</th><th>Talking: correct /10</th></tr>
<tr><td>1.</td><td></td><td></td><td></td></tr><tr><td>2.</td><td></td><td></td><td></td></tr><tr><td>3.</td><td></td><td></td><td></td></tr></table>
<h2>What changed for me (in my own words)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="R · A · G", must=("First name", "Surname", "City", "College / company", "Job role", "Phone number"),
  hide=("Avoiding words with my sound", "Speaking very fast", "Speaking very softly", "Letting others speak for me", "Texting instead of calling",
        "Spelling my name instead of saying it", "Not asking questions", "Covering my mouth", "Other: __________"),
  lists='''<div class="kicker">Weeks 1, 9, 11</div><h1>My lists</h1>
<h2>My hard words (Weeks 1 and 9)</h2><table class="pt"><tr><th>#</th><th>Word</th><th>My sound in it</th><th>Colour now</th></tr>%%ROWS%%</table>
<h2>My must-say words (Week 11)</h2><table class="pt"><tr><th>Word</th><th>Mine</th><th>My sound in it</th></tr>%%MUST%%</table>
<h2>Things I do to hide my sounds: tick yours</h2><div class="ticks">%%HIDE%%</div>''',
  ladder='''<div class="kicker">Weeks 9–11</div><h1>My sound ladder</h1>
<p class="lead">Write 8 speaking situations, from <b>easiest (1, bottom)</b> to <b>hardest (8, top)</b>. Use your new sounds in each step at least 3 times. Move up when you get <b>8 out of 10</b> correct.</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Worry before (0–10)</th><th>Try 1 /10</th><th>Try 2 /10</th><th>Try 3 /10</th></tr>%%ROWS%%</table>
<div class="note">Example: 1 Read words alone · 2 Read sentences alone · 3 Pointing game with family · 4 Dinner chat · 5 Order at a counter · 6 Phone call · 7 Speak in a group · 8 Mock interview</div>''',
  logcols=("Day", "Date", "Minutes", "How easy? (circle)", "Correct /10", "Natural 1–9", "Real-life try today"),
  q="Questions for my therapist",
  check='''<div class="kicker">%%K%%</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>How clear were my sounds this week?</td><td>%%S1%%</td></tr>
<tr><td>How worried was I about my speech?</td><td>%%S2%%</td></tr>
<tr><td>How many days did I practise?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>One real situation I tried</h2><table class="pt sit"><tr><td>What I did</td><td></td></tr><tr><td>How my sounds were</td><td></td></tr><tr><td>Next time I'll…</td><td></td></tr></table>
<h2>My win this week (big or small)</h2><div class="lines"><div></div></div>
<h2>Therapist's notes</h2><div class="tbox"></div>
<div class="photo">📷 Take a photo of this page and the daily log, and WhatsApp it to <b>+91 99106 71188</b></div>''',
  special={
   1: '<h2>This week: my sounds</h2><p class="sm">My 1–3 sounds: ______ ______ ______ · Ear training score (Day 5): ____ /10 · Confirmed by therapist? ☐ Yes ☐ Not yet</p>',
   2: '<h2>This week: mouth map</h2><p class="sm">I can feel the ridge: ☐ Yes ☐ Not yet · Light touch on t, n, l, k: ☐ Not yet ☐ Sometimes ☐ Yes</p>',
   3: '<h2>This week: S</h2><table class="pt cnt"><tr><th></th><th>Start</th><th>Middle</th><th>End</th><th>Blends</th></tr><tr><td>Correct /10</td><td></td><td></td><td></td><td></td></tr></table>',
   4: '<h2>This week: Z and SH</h2><p class="sm">“zero” (not “jero”): ____ /10 · sip/ship pairs: ____ /10 · स/श pairs: ____ /10</p>',
   5: '<h2>This week: F, V, W</h2><p class="sm">F words (no pop): ____ /10 · fan/pan pairs: ____ /10 · vest/west pairs: ____ /10</p>',
   6: '<h2>This week: TH</h2><p class="sm">think-words: ____ /10 · three/tree pairs: ____ /10 · this/that words: ____ /10</p>',
   7: '<h2>This week: R and र</h2><p class="sm">English R words: ____ /10 · red/wed pairs: ____ /10 · Hindi र words: ____ /10 · Recording sent to therapist? ☐ Yes ☐ No</p>',
   8: '<h2>This week: L, R vs L</h2><p class="sm">L at start: ____ /10 · L at end: ____ /10 · right/light pairs: ____ /20</p>',
   9: '<h2>This week: pairs and sentences</h2><p class="sm">Pointing game: ____ /10 · Marked sentences: ____ /10 · Paragraph (unmarked): ____ /10</p>',
   10: '<h2>This week: conversation</h2><p class="sm">“Sound times” done: ____ · Slips caught and fixed: ____ · 2-minute chat: ____ /10 correct</p>',
   11: '<h2>This week: interviews and speed</h2><p class="sm">Interview words clear: ____ /10 · Numbers clear: ____ /10 · Normal speed: ____ /10 · Mock interviews done: ____</p>',
   12: '<h2>This week: routine</h2><p class="sm">Days I did my 10-minute routine: ____ / 7 · Slip-day plan written? ☐ Yes ☐ Not yet · First follow-up call booked? ☐ Yes ☐ Not yet</p>'},
  end='''<div class="kicker">After Week 12</div><h1>My plan for the next 6 months</h1>
<h2>My 10-minute daily routine</h2><table class="pt sit"><tr><td>Time of day</td><td></td></tr><tr><td>2 min: ear check</td><td></td></tr>
<tr><td>2 min: my sounds alone and in syllables</td><td></td></tr><tr><td>2 min: word pairs</td><td></td></tr><tr><td>2 min: reading</td><td></td></tr><tr><td>2 min: record and score 30 seconds of talk</td><td></td></tr></table>
<h2>My slip-day plan</h2><table class="pt sit"><tr><td>Signs my sounds are slipping</td><td></td></tr><tr><td>What I'll do for 3 days</td><td></td></tr><tr><td>When I'll call my therapist</td><td></td></tr></table>
<h2>My follow-up calls (3–4 in 6 months, doubts only)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>My questions</th><th>What I'll try next</th></tr>%%ROWS%%</table>'''),
)
