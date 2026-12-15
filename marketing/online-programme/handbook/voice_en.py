"""Voice Handbook + Practice Book, English edition, version 1 (15 Dec 2026).
Text only; pictures are in voice_pics.py. General guidance, not personal therapy.
Dr. Tanu must check before any client gets it. Honest wording: no cure promises.
"""


def act(**k):
    return k


WEEKS = [
 dict(n=1, title="Understanding your voice", info=True,
  goal="Learn how your voice works, notice <b>your own</b> voice pattern, and make sure a <b>doctor (ENT)</b> has checked your throat.",
  why="Voice exercises are safe and useful only when we know what is happening inside your throat. This week you <b>learn, listen and get checked</b>. Exercises start next week.",
  plan=[("Day 1", "Read the pages on how the voice works and the types of voice problems", "15"),
        ("Day 2", "Record 1 minute of reading and 1 minute of talking. Listen once", "10"),
        ("Day 3", "Fill in your voice self-check in the Practice Book (start page)", "10"),
        ("Day 4", "Read 1B. Book an ENT check if you have not had one", "10"),
        ("Day 5", "Notice when your voice feels worst: time of day, place, people", "10"),
        ("Day 6", "Try the Voice meters in the Speech Lab once. Note your usual pitch", "10"),
        ("Day 7", "Practice Book Week 1 check + photo to your therapist", "10")],
  ready=["I know the 3 parts of the voice: breath, voice box, mouth", "I have my 1-minute recordings and my self-check",
         "I have had an ENT check, or I have booked one"],
  acts=[act(code="1A", title="Be a voice detective",
    want='You want a <b>clear, steady voice</b> in interviews and calls.<br>But you don\'t yet know <b>when and how</b> your voice goes wrong.',
    why="Why notice first? When you know your pattern (too high, too soft, hoarse, tired), you and your therapist can pick the right exercises.",
    wrong="IGNORE AND PUSH", right="LISTEN AND NOTICE",
    cap_wrong="You force the voice out and hope it works. You learn nothing about it.",
    cap_right="You listen calmly, like a coach, and write down what you hear and feel.",
    extra='<h2>What to listen for</h2><table class="info"><tr><th>Listen for</th><th>What it may sound like</th></tr>'
          '<tr><td><b>Pitch</b></td><td>Higher or lower than you want; jumps up or cracks</td></tr>'
          '<tr><td><b>Quality</b></td><td>Hoarse, rough, breathy, strained or squeezed</td></tr>'
          '<tr><td><b>Loudness</b></td><td>Too soft to be heard, or louder than needed</td></tr>'
          '<tr><td><b>Stamina</b></td><td>Fine in the morning, tired or sore by evening</td></tr>'
          '<tr><td><b>Feel</b></td><td>Tight neck, lump feeling, need to clear the throat</td></tr></table>',
    steps=["Record <b>1 minute</b> of yourself reading a news article aloud.",
           "Record <b>1 minute</b> of yourself talking about your day.",
           "Listen once. Tick what you hear: <b>pitch, quality, loudness, stamina</b>.",
           "Notice where you feel <b>effort</b>: neck, jaw, throat, chest.",
           "Write your <b>3 hardest speaking situations</b> in the Practice Book."],
    feel="Hearing your own voice can feel strange. That is normal. Just describe it, don't judge it.",
    time="10 minutes<br>once a day", rep="1 short recording<br>every day",
    stop="You have pain, or your voice disappears. Rest and tell your therapist.",
    ladder=[("Alone", "listen to a recording"), ("Alone", "notice while reading"), ("Family", "notice in one chat"), ("Outside", "notice in one real talk")],
    mistakes=[("“My voice is terrible.”", "Describe it: “Rough and tired by evening.”"),
              ("Starting exercises from videos", "Wait for your ENT check and next week's steps")],
    challenge="Notice your voice in one real conversation today. Write one word for how it sounded."),
   act(code="1B", title="Check with an ENT doctor first",
    want='You want to start voice exercises <b>right away</b>.<br>But a hoarse or changed voice can sometimes have a <b>medical cause</b> that exercises cannot fix.',
    why="Why see a doctor? An ENT (ear, nose and throat) doctor can look at your vocal folds with a small camera. Guidelines say a voice that stays hoarse for about <b>4 weeks</b> should be checked, and sooner if there are warning signs.",
    wrong="GUESS AND WAIT", right="GET CHECKED",
    cap_wrong="You guess the reason, try random remedies, and wait for months.",
    cap_right="An ENT doctor checks your vocal folds. Then therapy is planned safely.",
    extra='<h2>See a doctor soon if you have any of these</h2><div class="note warn">• Hoarseness for <b>4 weeks or more</b> &nbsp;• Pain when speaking or swallowing &nbsp;• Coughing up blood &nbsp;• Trouble breathing or noisy breathing &nbsp;• A lump in the neck &nbsp;• Smoking with a changed voice &nbsp;• Voice lost after surgery or injury</div>'
          '<p class="sm2">If any of these happen, see a doctor <b>before</b> doing the exercises in this book. Your therapist can suggest an ENT doctor.</p>',
    steps=["Count how long your voice has been like this. <b>4 weeks or more</b>? You need a check.",
           "Look at the <b>warning signs</b> list. Any of them? See a doctor soon.",
           "Book an <b>ENT check</b> (a small camera look at the vocal folds is common).",
           "Write what the doctor said in your <b>Practice Book</b>.",
           "Share the report with your therapist. Start Week 2 when they say it is safe."],
    feel="It is normal to feel worried before a check. Most voice problems can be helped.",
    time="One visit", rep="Once, then as the doctor advises",
    stop="Never start exercises if the doctor tells you to rest or wait.",
    ladder=[("Notice", "how long the problem has lasted"), ("Check", "the warning signs"), ("Book", "an ENT visit"), ("Share", "the report with your therapist")],
    mistakes=[("“It's just a cold, it will go.”", "A cold settles in 2–3 weeks. Longer needs a check."),
              ("Taking random medicines for the voice", "Ask a doctor before taking anything")],
    challenge="Write the date of your ENT check (or the date you will book it) in your Practice Book.")]),

 dict(n=2, title="Voice care: the basics",
  goal="Give your vocal folds the best conditions: <b>enough water</b>, <b>steam</b> when dry, and fewer habits that strain the voice.",
  why="Vocal folds work best when they are moist and not overused. Research shows voice-care advice works best <b>together with</b> voice exercises, so treat this week as the base for everything that follows.",
  plan=[("Day 1", "Read 2A. Start a water bottle habit", "10"),
        ("Day 2", "Steam 10 minutes. Count your glasses of water", "15"),
        ("Day 3", "Read 2B. Tick your strain habits in the Practice Book", "10"),
        ("Day 4", "Swap throat-clearing for a sip and swallow, all day", "10"),
        ("Day 5", "Take 3 voice breaks of 5 minutes on a long talking day", "10"),
        ("Day 6", "No shouting over noise today: move closer instead", "10"),
        ("Day 7", "Practice Book Week 2 check + photo to your therapist", "10")],
  ready=["I drink water regularly through the day", "I know my 2–3 main strain habits",
         "I swap throat-clearing for a sip and swallow"],
  acts=[act(code="2A", title="Water and steam for your vocal folds",
    want='You want your voice to feel <b>smooth</b>, not dry and scratchy.<br>But you drink little water and talk a lot in dry, dusty or AC rooms.',
    why="Why? Vocal folds vibrate hundreds of times a second. A thin layer of moisture helps them move easily. Dry folds need more effort.",
    wrong="DRY FOLDS", right="WELL WATERED",
    cap_wrong="Little water, long talking, dry air. The voice gets rough and tired.",
    cap_right="Sips of water through the day and steam when dry. Less effort to speak.",
    steps=["Keep a <b>water bottle</b> near you. Take small sips through the day.",
           "On dry days, breathe <b>steam</b> from a bowl of warm (not boiling) water, mouth and nose.",
           "Steam for about <b>10 minutes</b>, once or twice a day when your voice feels dry.",
           "Before and during long talks, take a <b>sip every 15–20 minutes</b>.",
           "Write your water and steam in your <b>Practice Book</b>."],
    feel="Your throat feels less scratchy. Speaking feels a little easier.",
    time="Through the day<br>+ 10 min steam", rep="Small sips often",
    stop="Steam feels too hot or you have a medical condition that limits fluids. Ask your doctor.",
    ladder=[("Home", "bottle on your desk"), ("College / office", "sip between classes or calls"), ("Long day", "steam in the evening"), ("Big day", "sips before and during the talk")],
    mistakes=[("Very hot steam close to the face", "Warm steam, at a safe distance"),
              ("Lots of tea or coffee instead of water", "Count water separately")],
    challenge="Fill your bottle in the morning and finish it by evening."),
   act(code="2B", title="Voice-saving habits",
    want='You want your voice to <b>last all day</b>.<br>But by evening it is tired, rough or gone.',
    why="Why? Shouting, whispering hard, constant throat-clearing and long talks without breaks all make the vocal folds hit hard or rub too much.",
    wrong="STRAIN HABITS", right="VOICE-SAVING HABITS",
    cap_wrong="Shouting over noise, hard throat-clearing, talking for hours without a break.",
    cap_right="Moving closer instead of shouting, a sip instead of clearing, short voice breaks.",
    extra='<h2>Swap the habit</h2><table class="info"><tr><th>Instead of…</th><th>Try…</th></tr>'
          '<tr><td>Clearing your throat hard</td><td>A sip of water and a swallow, or a gentle hum</td></tr>'
          '<tr><td>Shouting across a room or over noise</td><td>Walk closer, wave, use a mic or a whistle</td></tr>'
          '<tr><td>Hard whispering when hoarse</td><td>Soft, easy voice, or rest the voice</td></tr>'
          '<tr><td>Talking for hours non-stop</td><td>5-minute quiet breaks every hour</td></tr>'
          '<tr><td>Talking a lot with a cold</td><td>Less talking for a few days</td></tr></table>',
    steps=["Each time you want to clear your throat: <b>sip and swallow</b> instead.",
           "Speak at a <b>comfortable</b> loudness. Move closer instead of shouting.",
           "On long talking days, take a <b>5-minute quiet break</b> every hour.",
           "If you speak to groups, ask about a <b>microphone</b>.",
           "Tick your habits in the <b>Practice Book</b>. Work on one at a time."],
    feel="Your voice feels less tired at the end of the day.",
    time="All day<br>(habits)", rep="Every time you notice",
    stop="Your voice is still hoarse after 2 weeks of good habits. Tell your therapist.",
    ladder=[("Home", "no shouting between rooms"), ("Friends", "move closer instead of shouting"), ("College / office", "voice breaks"), ("Events", "use a mic for groups")],
    mistakes=[("Whispering hard to “save” the voice", "Use a soft, easy voice instead"),
              ("Changing every habit at once", "Pick one habit per week")],
    challenge="Count how many times you clear your throat today. Swap each one for a sip.")]),

 dict(n=3, title="Relaxed body, calm breath",
  goal="Speak from a <b>relaxed body</b> (neck, jaw, shoulders) with <b>calm, low breathing</b> that supports the voice.",
  why="A tight neck and jaw squeeze the voice box, and short, high breaths make the voice run out. You don't need big breaths: just a relaxed body and an easy, steady breath.",
  plan=[("Day 1", "Read 3A. Posture check and neck release, 3 minutes", "10"),
        ("Day 2", "Jaw and shoulder release before speaking practice", "10"),
        ("Day 3", "Read 3B. Low breathing, lying down, 5 minutes", "10"),
        ("Day 4", "Low breathing sitting, then counting 1–5 on one breath", "15"),
        ("Day 5", "Counting 1–10 on one easy breath, no squeeze at the end", "15"),
        ("Day 6", "Release + breath before one real call", "10"),
        ("Day 7", "Practice Book Week 3 check + photo to your therapist", "10")],
  ready=["I can relax my neck, jaw and shoulders in 1 minute", "I can count 1–10 on one easy breath",
         "I stop and breathe before my voice runs out"],
  acts=[act(code="3A", title="Relax the neck, jaw and shoulders",
    want='You want your voice to come out <b>easily</b>.<br>But your neck feels tight, your jaw is clenched, and your shoulders are up.',
    why="Why? The voice box sits in the neck. When the muscles around it are tight, the voice gets squeezed, higher or strained.",
    wrong="TIGHT AND SLUMPED", right="TALL AND LOOSE",
    cap_wrong="Head pushed forward, shoulders up, jaw tight. The voice is squeezed.",
    cap_right="Head balanced, shoulders down, jaw loose. The voice comes out freely.",
    steps=["Sit or stand <b>tall</b>: feet flat, head balanced on top, chin level.",
           "Gently roll your <b>shoulders</b> back and down, 5 times. Turn your head slowly side to side.",
           "Let your <b>jaw</b> hang loose. Do a lazy, open-mouthed <b>yawn</b> and a soft sigh.",
           "Hum a soft <b>“mmm”</b>. Feel the buzz on your lips, not a squeeze in your throat.",
           "Do this <b>3-minute release</b> before every practice and before important calls."],
    feel="Loose, light and easy. Like after a good stretch.",
    time="3 minutes<br>2–3 times a day", rep="5 of each movement",
    stop="Any movement hurts your neck. Make it smaller or skip it.",
    ladder=[("Lying", "release on your back"), ("Sitting", "release at your desk"), ("Standing", "release before talking"), ("Real life", "release before a call")],
    mistakes=[("Forcing the head far back", "Small, slow, comfortable movements"),
              ("Holding the chin up high", "Keep the chin level")],
    challenge="Do the 3-minute release before one important conversation today."),
   act(code="3B", title="Calm, low breathing for voice",
    want='You want to finish a sentence <b>without running out of air</b>.<br>But you take quick, high breaths and squeeze out the last words.',
    why="Why? Breathing high in the chest makes the neck and shoulders work. A calm, low breath gives a steady flow of air for the voice. A <b>normal</b> breath is enough; big gulps add tension.",
    wrong="HIGH, TIGHT BREATH", right="CALM, LOW BREATH",
    cap_wrong="Shoulders lift, the chest heaves. The voice runs out and gets squeezed.",
    cap_right="The belly and lower ribs move gently. The shoulders stay still.",
    steps=["Place one hand on your <b>belly</b>. Breathe in through your nose. Feel the belly move out a little.",
           "Breathe out slowly through soft lips, like blowing on soup. The belly moves back in.",
           "On the next breath out, hum <b>“mmm”</b> softly until it ends naturally.",
           "Breathe in, then count <b>1 to 5</b> on one easy breath.",
           "Build to <b>1 to 10</b>. Stop and breathe again <b>before</b> you feel squeezed."],
    feel="Calm and steady. The shoulders stay still. No gasping.",
    time="5 minutes<br>twice a day", rep="5 slow breaths<br>+ 5 counting turns",
    stop="You feel dizzy. Breathe normally and rest.",
    ladder=[("Lying", "hand on belly"), ("Sitting", "counting 1–5"), ("Standing", "counting 1–10"), ("Talking", "short phrases, breath between them")],
    mistakes=[("Taking a huge breath before speaking", "A normal breath is enough"),
              ("Speaking until the air runs out", "Pause and breathe earlier")],
    challenge="In one conversation today, take a small pause for breath between your sentences.")]),

 dict(n=4, title="Straw and humming exercises",
  goal="Use <b>straw phonation</b> and <b>humming / lip trills</b> to make the voice easy, balanced and less effortful.",
  why="Voicing through a narrow straw or closed lips is called a <b>semi-occluded vocal tract</b> exercise. Studies show it reduces strain on the vocal folds during the exercise and helps many people find an easier voice. It is gentle and safe for most people.",
  plan=[("Day 1", "Read 4A. Straw hum on one note, 5 × 5 seconds", "10"),
        ("Day 2", "Straw glides up and down (siren), 5 times", "10"),
        ("Day 3", "Straw in water: gentle bubbles while humming", "10"),
        ("Day 4", "Read 4B. Lip trills and humming, 5 minutes", "10"),
        ("Day 5", "Hum then open: “mmm-ma, mmm-me, mmm-my”", "10"),
        ("Day 6", "Straw warm-up before a long talking day", "10"),
        ("Day 7", "Practice Book Week 4 check + photo to your therapist", "10")],
  ready=["I can hum through a straw without throat effort", "I can do a smooth straw glide up and down",
         "I feel my voice is easier after the warm-up"],
  acts=[act(code="4A", title="Straw phonation",
    want='You want your voice to work <b>without pushing</b>.<br>But it feels squeezed and tired when you speak.',
    why="Why does the straw help? The narrow straw creates gentle back-pressure in the mouth. This helps the vocal folds vibrate with <b>less impact</b> and less effort.",
    wrong="PUSHED VOICE", right="STRAW VOICE",
    cap_wrong="The voice is pushed from the throat. The voice box rises and tightens.",
    cap_right="You hum through a straw. The buzz is easy and the throat stays loose.",
    steps=["Take a normal drinking <b>straw</b>. Seal your lips gently around it.",
           "Hum <b>“ooo”</b> through the straw on a comfortable note, 5 seconds. Air flows out of the straw.",
           "Do a slow <b>siren</b>: glide from low to high and back down, smoothly.",
           "Advanced: put the straw <b>2–5 cm into a glass of water</b> and hum with gentle bubbles.",
           "Take the straw away and say <b>“ooo-one, ooo-two”</b> with the same easy feeling."],
    feel="A light buzz in the lips and face. No push or squeeze in the throat. Cheeks may puff a little.",
    time="5 minutes<br>2–3 times a day", rep="5 hums + 5 glides",
    stop="Dizziness, pain, or the voice gets rougher. Stop and tell your therapist.",
    ladder=[("Hum", "one comfortable note"), ("Glide", "low → high → low"), ("Water", "gentle bubbles"), ("Words", "straw, then the same easy words")],
    mistakes=[("Blowing hard, big bubbles", "Gentle flow, small steady bubbles"),
              ("Gripping the straw with tight lips", "Soft lips, just sealed")],
    challenge="Do a 2-minute straw warm-up before your first call or class today."),
   act(code="4B", title="Lip trills and humming",
    want='You want a <b>warm, easy</b> voice.<br>But it feels stuck in the throat.',
    why="Why? Lip trills (“brrr”, like a motorbike) and humming keep the lips partly closed, like the straw. The voice gets an easy buzz without throat effort.",
    wrong="THROAT VOICE", right="EASY BUZZ",
    cap_wrong="The sound is made with a tight throat. It feels heavy and tiring.",
    cap_right="The lips buzz freely. The sound feels light and moves forward.",
    steps=["Close your lips loosely and hum <b>“mmm”</b> on a comfortable note.",
           "Do a <b>lip trill</b>: blow through loose lips (“brrr”) and add voice. Press your cheeks lightly with fingers if it's hard.",
           "Glide the trill or hum <b>up and down</b> slowly, like a gentle siren.",
           "Hum, then open into a vowel: <b>“mmm-ma, mmm-me, mmm-my”</b>.",
           "Do <b>5 minutes</b>, then speak a few sentences with the same easy feeling."],
    feel="Tickly lips, buzz in the face. The throat feels quiet.",
    time="5 minutes<br>twice a day", rep="10 hums + 5 trills + 5 glides",
    stop="You feel lightheaded or the throat hurts. Rest.",
    ladder=[("Hum", "mmm on one note"), ("Trill", "brrr with voice"), ("Glide", "up and down"), ("Open", "mmm-ma, mmm-my")],
    mistakes=[("Squeezing the lips together", "Lips loose and relaxed"),
              ("Humming too loud", "Soft and comfortable")],
    challenge="Hum gently for 1 minute before speaking in a meeting or class.")]),

 dict(n=5, title="Find the forward buzz",
  goal="Find a <b>resonant voice</b>: a clear, easy voice that you feel as a <b>buzz on the lips and front of the face</b>, not as effort in the throat.",
  why="Resonant voice therapy is a common voice therapy method. The idea is simple: the most efficient voice feels easy in the throat and buzzy at the front. You will build it from humming into real words.",
  plan=[("Day 1", "Read 5A. “Mm-hmm” (yes) to find the buzz, 10 times", "10"),
        ("Day 2", "Hum to vowel: “mmm-ah” with the buzz kept forward", "10"),
        ("Day 3", "Record yourself: buzz vs throat voice. Hear the difference", "15"),
        ("Day 4", "Read 5B. M-words and phrases with the buzz", "15"),
        ("Day 5", "Short sentences with many M and N sounds", "15"),
        ("Day 6", "Use the buzz to say “Good morning” to 3 people", "10"),
        ("Day 7", "Practice Book Week 5 check + photo to your therapist", "10")],
  ready=["I can feel the buzz on my lips on “mm-hmm”", "I can say M-phrases with the buzz",
         "I hear a difference between buzz voice and throat voice"],
  acts=[act(code="5A", title="Find your buzz",
    want='You want a voice that is <b>clear but easy</b>.<br>But when you try to be clear, you squeeze from the throat.',
    why="Why? A voice that buzzes at the front of the face uses the mouth like a speaker box, so the vocal folds don't need to work hard.",
    wrong="SQUEEZED", right="FORWARD BUZZ",
    cap_wrong="Effort is felt in the throat. The sound is tight or rough.",
    cap_right="The buzz is felt on the lips and nose. The throat feels easy.",
    steps=["Hum softly with closed lips. Touch your lips: feel the <b>buzz</b>.",
           "Say <b>“mm-hmm”</b> like you agree with someone (“yes”). Easy and relaxed.",
           "Make the hum a little louder, keeping the buzz in the lips, <b>not</b> the throat.",
           "Open the hum into a vowel: <b>“mmm-ah”</b>. Keep the buzz going.",
           "<b>Record</b> “mmm-ah” 5 times. Keep the ones that feel easiest."],
    feel="Buzzing or tingling on the lips and nose. The throat feels open and quiet.",
    time="5–10 minutes<br>twice a day", rep="10 “mm-hmm”<br>+ 10 “mmm-ah”",
    stop="The buzz is felt as tightness in the throat. Go softer, or go back to the straw.",
    ladder=[("Hum", "mmm"), ("Agree", "mm-hmm"), ("Open", "mmm-ah, mmm-ee"), ("Count", "mmm-one, mmm-two")],
    mistakes=[("Pushing for a big buzz", "A small, easy buzz is enough"),
              ("Closing the lips tight", "Lips just touching")],
    challenge="Answer one question today with a warm “mm-hmm” before you speak."),
   act(code="5B", title="Buzz into words and phrases",
    want='You want the <b>easy buzz in real speech</b>.<br>But it disappears as soon as you start talking normally.',
    why="Why? New voice habits need step-by-step practice: hum, then words, then phrases, then talk. M and N sounds help keep the buzz.",
    wrong="BACK TO THE THROAT", right="BUZZ IN WORDS",
    cap_wrong="You speak fast and the old squeezed voice comes back.",
    cap_right="You start with an M word and carry the buzz into the sentence.",
    steps=["Hum, then say an M-word: <b>“mmm-many, mmm-money, mmm-morning”</b>.",
           "Now without the long hum: <b>many · money · morning · Monday · moon</b>.",
           "Phrases: <b>“My mom”, “Many men”, “More money”, “Name and number”</b>.",
           "Sentences: <b>“My name is Mohan.” “Meet me on Monday.”</b>",
           "Say <b>“Good morning, my name is …”</b> to a family member with the buzz."],
    feel="The same easy buzz as humming, now inside words.",
    time="10 minutes<br>daily", rep="10 words + 10 phrases + 5 sentences",
    stop="Your voice gets tired. Take a break and sip water.",
    ladder=[("Words", "M and N words"), ("Phrases", "2–3 word phrases"), ("Sentences", "short sentences"), ("Talk", "1 minute about your day")],
    mistakes=[("Speeding up and losing the buzz", "Slow down on the first word"),
              ("Only practising humming", "Move up the ladder each day")],
    challenge="Say “Good morning” with the buzz to 3 people today.")]),

 dict(n=6, title="Find your natural pitch",
  goal="Find a <b>comfortable, natural pitch</b> for your body, and let the voice box <b>settle down</b> instead of being held high.",
  why="Some people, often young men, keep a <b>high voice after the teenage years</b> (called <b>puberphonia</b>). Others hold the voice box high from tension. Published case series report that voice therapy helps many people find a lower, natural pitch, often within a few sessions. Your therapist will guide this week closely.",
  plan=[("Day 1", "Read 6A. Find your natural note from “uh-huh” and “hmm”", "10"),
        ("Day 2", "Hold the natural note: “hmm-one, hmm-two”", "10"),
        ("Day 3", "Read 6B. Yawn-sigh and feel the voice box settle", "10"),
        ("Day 4", "Light fingertip check on the neck while humming", "10"),
        ("Day 5", "Record: old pitch vs new pitch. Send to your therapist", "15"),
        ("Day 6", "Use the new pitch with one family member", "10"),
        ("Day 7", "Practice Book Week 6 check + photo to your therapist", "10")],
  ready=["I can find my natural note on “uh-huh”", "I can say 1–5 in my natural pitch",
         "My therapist has heard my new pitch"],
  acts=[act(code="6A", title="Find your natural pitch",
    want='You want a voice that <b>matches you</b>: not too high, not forced low.<br>But your speaking voice sits higher than is natural for you.',
    why="Why? Your natural pitch often shows up in <b>automatic sounds</b>: a relaxed “uh-huh”, a low “hmm”, or a gentle cough. We use these as the starting note.",
    wrong="HELD HIGH", right="NATURAL NOTE",
    cap_wrong="The voice is held high and thin. It may crack or jump.",
    cap_right="The voice sits in a lower, steady, comfortable band.",
    extra='<div class="note">💡 <b>Your goal is your own comfortable voice</b>, agreed with your therapist. Never force a very deep voice: that strains the folds. If you want a voice change for any other reason (for example gender-related), ask your therapist about a plan made for you.</div>',
    steps=["Say a relaxed <b>“uh-huh”</b> (yes). Notice its note: it is usually lower than your speaking voice.",
           "Say a low, lazy <b>“hmm…”</b>, like thinking. Hold it for 3 seconds.",
           "Use the <b>Voice meters</b> in the Speech Lab: see where this note sits.",
           "Join it to a word: <b>“hmm-one, hmm-two, hmm-three”</b>, on the same note.",
           "<b>Record</b> it and WhatsApp it to your therapist for feedback."],
    feel="Deeper, fuller, easy. It may feel strange or “not me” at first. That is common.",
    time="5–10 minutes<br>2–3 times a day", rep="10 “uh-huh”<br>+ 10 “hmm-one”",
    stop="Pain, coughing a lot, or pressing the voice down hard. Stop and ask your therapist.",
    ladder=[("Sounds", "uh-huh · hmm"), ("Counting", "hmm-one … hmm-five"), ("Words", "one-syllable words"), ("Phrases", "short phrases")],
    mistakes=[("Pushing the chin down to sound deep", "Head level, easy sound"),
              ("Forcing a very deep voice", "Comfortable is the goal, not deepest")],
    challenge="Say “hmm-yes” in your natural pitch every time you agree with someone at home today."),
   act(code="6B", title="Let the voice box settle",
    want='You want the new pitch to feel <b>easy</b>.<br>But your voice box stays pulled <b>up</b> in your neck, so the pitch jumps back up.',
    why="Why? When the voice box is held high and tight, the pitch rises. A <b>yawn-sigh</b> lets it settle lower naturally. Your therapist may also use gentle hand techniques in session; at home use only a very light fingertip check.",
    wrong="HIGH AND TIGHT", right="LOW AND LOOSE",
    cap_wrong="The voice box is pulled up. The neck is tight. The pitch is high.",
    cap_right="The voice box settles lower. The neck is loose. The pitch is comfortable.",
    steps=["Start a slow <b>yawn</b> with your mouth open. Feel the throat widen.",
           "Rest your fingertips <b>very lightly</b> on the front of your neck. Swallow once: feel the voice box rise, then fall.",
           "Yawn again and let out a soft, falling <b>sigh</b>: “haaah”. Feel it stay low.",
           "From the sigh, slide into <b>“hmm-ah”</b> on your natural note.",
           "If the voice box jumps up, <b>stop, yawn, and start again</b>. No pushing."],
    feel="Open and roomy, like the start of a yawn. The voice feels lower without effort.",
    time="5 minutes<br>twice a day", rep="5 yawn-sighs<br>+ 5 “hmm-ah”",
    stop="Never press on your neck. Stop if anything hurts or you feel dizzy.",
    ladder=[("Yawn", "open and relaxed"), ("Sigh", "falling “haaah”"), ("Hum", "hmm-ah, natural note"), ("Words", "hmm-one, hmm-yes")],
    mistakes=[("Pressing the neck with fingers", "Only a feather-light touch to notice"),
              ("Holding the yawn tightly", "Let it be lazy and loose")],
    challenge="Before you answer the phone today, do one quiet yawn-sigh.")]),

 dict(n=7, title="Make the new pitch steady",
  goal="Keep your natural pitch <b>steady</b> in counting, words and short phrases, and check it with the <b>Voice meters</b>.",
  why="A new pitch needs many short, correct repetitions to become automatic. Feedback (a meter or a recording) helps you hear and see when you slip back up.",
  plan=[("Day 1", "Read 7A. Counting 1–10 in the natural pitch", "10"),
        ("Day 2", "Days of the week and months in the natural pitch", "10"),
        ("Day 3", "Read 7B. Voice meters: keep the line in your target zone", "15"),
        ("Day 4", "Short phrases with the meter, then without", "15"),
        ("Day 5", "Read a paragraph. Mark where the pitch jumped up", "15"),
        ("Day 6", "Use the new pitch with 2 people", "10"),
        ("Day 7", "Practice Book Week 7 check + photo to your therapist", "10")],
  ready=["I can count to 20 in my natural pitch", "I can keep the meter line in my target zone for a phrase",
         "I have used the new pitch with at least 2 people"],
  acts=[act(code="7A", title="Natural pitch in counting and words",
    want='You want to <b>speak</b> in your natural pitch, not only hum in it.<br>But on real words, the old high voice comes back.',
    why="Why? Automatic speech (counting, days, months) is easy to control, so it is the best bridge from humming to talking.",
    wrong="SLIPS BACK UP", right="STAYS STEADY",
    cap_wrong="The first word is low, then the voice jumps back to the old high pitch.",
    cap_right="The pitch stays in the same comfortable band through the whole list.",
    steps=["Start with <b>“hmm-one”</b> on your natural note.",
           "Count <b>1 to 10</b>, keeping every number on that same easy note.",
           "Say the <b>days of the week</b>: Monday, Tuesday… Keep it steady.",
           "Phrases: <b>“My name is …”, “I am from …”, “Thank you”</b>.",
           "<b>Record</b> and listen: mark any word where the pitch jumped."],
    feel="Steady and grounded. Each word starts from the same comfortable place.",
    time="10 minutes<br>twice a day", rep="Count to 20<br>+ 10 phrases",
    stop="The voice feels pushed down or tired. Rest and go back to humming.",
    ladder=[("Counting", "1–10, 1–20"), ("Lists", "days, months"), ("Phrases", "name, city, thanks"), ("Reading", "a short paragraph")],
    mistakes=[("Rushing through the list", "Slow, one number at a time"),
              ("Only practising alone", "Use it with family this week")],
    challenge="Say your name and city in your natural pitch to one new person today."),
   act(code="7B", title="Pitch target practice",
    want='You want to <b>know</b> if you are in your natural pitch.<br>But it is hard to hear your own pitch while you speak.',
    why="Why use a meter? Seeing your pitch on a screen gives instant feedback. Research on visual feedback shows it helps people learn new speech patterns. Use it as a guide, then slowly do more without it.",
    wrong="GUESSING", right="SEE YOUR PITCH",
    cap_wrong="You can't tell if the pitch has gone up again.",
    cap_right="The meter line stays inside your green target zone.",
    steps=["Open the <b>Voice meters</b> on the Vocalzz Speech Lab page. Allow the microphone.",
           "Set the target to the zone your <b>therapist agreed</b> with you.",
           "Hum <b>“hmm”</b> and keep the line inside the green zone for 5 seconds.",
           "Count <b>1 to 10</b> while watching the line. Then count again without looking.",
           "Write your <b>average pitch</b> in the Practice Book each day."],
    feel="Like a game: calm focus. No straining to hit a number.",
    time="10 minutes<br>daily", rep="5 hums + 3 counting turns",
    stop="You start pushing the voice down to “win”. Go back to an easy hum.",
    ladder=[("Hum", "in the zone"), ("Count", "watching"), ("Count", "not watching, then check"), ("Phrases", "check after")],
    mistakes=[("Watching the meter all the time", "Look less and less each day"),
              ("Chasing the lowest number", "Stay in your agreed zone")],
    challenge="Do 3 counting turns without looking at the meter. Check the average afterwards.")]),

 dict(n=8, title="Easy starts and a stronger voice",
  goal="Start words <b>gently</b> (no hard click), and be <b>louder when needed without shouting</b>.",
  why="Hard starts on vowel words make the vocal folds hit hard. Shouting from the throat strains them. A gentle start and a strong but easy voice protect the folds and sound more confident.",
  plan=[("Day 1", "Read 8A. Easy start on vowels: aaa, eee, ooo", "10"),
        ("Day 2", "Easy start on 10 vowel words", "10"),
        ("Day 3", "Easy start in phrases: “I am…”, “Every day…”", "10"),
        ("Day 4", "Read 8B. Buzz + breath, speaking to someone 1 step away", "15"),
        ("Day 5", "2 steps, then 3 steps away, same easy feeling", "15"),
        ("Day 6", "Speak up once in a group, using the forward buzz", "10"),
        ("Day 7", "Practice Book Week 8 check + photo to your therapist", "10")],
  ready=["I can start “apple” softly with no click", "I can be heard across a room without throat strain",
         "I spoke up once in a group"],
  acts=[act(code="8A", title="Easy start for vowel words",
    want='You want to say <b>“I am ready”</b> smoothly.<br>But it starts with a hard click or push in the throat.',
    why="Why? On vowel words, the vocal folds can slam together before the sound starts. A little air first lets them meet gently.",
    wrong="HARD START", right="EASY START",
    cap_wrong="The folds slam shut, then burst open. A click or push at the start.",
    cap_right="A little air flows first. The folds meet gently and the voice starts softly.",
    steps=["Breathe in <b>normally</b>.",
           "Let a little air out first, like a quiet <b>“h”</b>.",
           "Let the voice come in <b>softly</b>, quiet at first.",
           "Let the word grow: <b>“hhh-apple”</b>.",
           "Use less and less “h” until it is just a <b>soft start</b>: “apple”."],
    feel="Like a soft sigh at the start. No click or push.",
    time="5 minutes<br>3 times a day", rep="10 words, slowly",
    stop="Your throat hurts or you get hoarse. Stop and rest.",
    ladder=[("Vowels", "aaa · eee · ooo"), ("Words", "apple · I · eat · open · every"), ("Phrases", "I am fine · Every day · Any time"), ("Sentences", "I applied in April.")],
    mistakes=[("Too much air (breathy)", "Only a tiny bit of air"),
              ("Soft start, then a push", "Keep the whole word easy")],
    challenge="Use an easy start every time you begin a sentence with “I…” today."),
   act(code="8B", title="Louder without shouting",
    want='You want to be <b>heard</b> in a room or a group.<br>But when you try to be louder, you shout from the throat and it hurts.',
    why="Why? Loudness should come from <b>steady breath and the forward buzz</b>, not from squeezing the throat. Then the voice carries without strain.",
    wrong="THROAT SHOUT", right="STRONG AND EASY",
    cap_wrong="The neck tightens, the voice gets harsh. It tires quickly.",
    cap_right="Calm breath plus forward buzz. The voice carries further with less effort.",
    steps=["Take a calm, low breath. Relax neck and shoulders (Week 3).",
           "Find the forward buzz on <b>“mmm-one”</b> (Week 5).",
           "Say <b>“one, two, three”</b> to someone <b>1 step</b> away.",
           "Same words to someone <b>2 steps</b> away: more breath and buzz, not more throat.",
           "Then <b>3 steps</b> or across the room. Stop if the throat tightens."],
    feel="Bigger and fuller, but the throat still feels easy.",
    time="10 minutes<br>daily", rep="5 phrases at each distance",
    stop="Your voice gets rough or your throat hurts. Go back one step.",
    ladder=[("1 step", "normal talk"), ("2 steps", "a bit stronger"), ("Room", "across a room"), ("Group", "speaking to 5+ people")],
    mistakes=[("Raising the pitch to be louder", "Keep your natural pitch"),
              ("Pushing out all your air", "Steady breath, short phrases")],
    challenge="Ask one question in a class, meeting or group today, loud enough for everyone to hear.")]),

 dict(n=9, title="Expression and presence",
  goal="Make your voice <b>interesting and confident</b>: natural rise and fall (melody), stress on key words, and calm pauses.",
  why="A flat or rushed voice can sound bored or nervous even when you are not. Small changes in melody, stress and pace make you sound confident and easy to follow, which matters in interviews and presentations.",
  plan=[("Day 1", "Read 9A. Say one sentence 3 ways: bored, happy, sure", "10"),
        ("Day 2", "Stress practice: the same sentence, different key words", "10"),
        ("Day 3", "Read a news paragraph with melody. Record it", "15"),
        ("Day 4", "Read 9B. Phrases and pauses: mark a paragraph", "15"),
        ("Day 5", "Speak for 1 minute with pauses. Record it", "15"),
        ("Day 6", "Use melody and pauses in one real conversation", "10"),
        ("Day 7", "Practice Book Week 9 check + photo to your therapist", "10")],
  ready=["My recording has a natural rise and fall", "I can stress the key word in a sentence",
         "I pause between ideas without rushing"],
  acts=[act(code="9A", title="Melody: no more flat voice",
    want='You want to sound <b>interested and confident</b>.<br>But your voice stays on one note (monotone).',
    why="Why? Natural speech goes up and down. Stressing key words (a little higher, longer and stronger) tells the listener what matters.",
    wrong="FLAT", right="NATURAL MELODY",
    cap_wrong="Every word on the same note. It sounds bored or nervous.",
    cap_right="The voice rises and falls. Key words stand out.",
    steps=["Say <b>“Really?”</b> three ways: bored, surprised, excited. Hear the melody change.",
           "Say <b>“I LED the project”</b>, then <b>“I led the PROJECT”</b>. Stress changes the meaning.",
           "In your interview answer, underline <b>2–3 key words</b> (skills, results, numbers).",
           "<b>Record</b> it. Do the key words stand out?",
           "Say it to a family member as if telling good news."],
    feel="Lively but natural. Not acting, just interested.",
    time="10 minutes<br>daily", rep="5 sentences, 3 ways each",
    stop="The voice goes very high on stressed words. Keep stress within your natural range.",
    ladder=[("Words", "Really? · Great! · Yes."), ("Sentences", "stress one key word"), ("Reading", "news with melody"), ("Talk", "your interview answer")],
    mistakes=[("Stressing every word", "Only 2–3 key words per sentence"),
              ("Going up at the end of every sentence", "Let statements fall at the end")],
    challenge="Tell someone one good thing about your day using clear melody and stress."),
   act(code="9B", title="Pace and pauses",
    want='You want to sound <b>calm and in control</b>.<br>But you rush, run out of breath and your voice gets squeezed.',
    why="Why? Speaking in short phrases with pauses gives you time to breathe, keeps the voice easy and makes you sound more confident.",
    wrong="RUSHED", right="CALM PHRASES",
    cap_wrong="Fast speech, no pauses. You run out of air.",
    cap_right="Short phrases with small pauses. You breathe and the listener follows.",
    steps=["Split a sentence into <b>phrases</b> of 3–5 words: “I am Rahul / from Noida / a final-year student.”",
           "At each pause, take a small, easy <b>breath</b>.",
           "Keep a <b>comfortable speed</b>: about the speed of a calm news reader.",
           "<b>Record</b> 1 minute about yourself with pauses. Listen back.",
           "Use pauses in your interview answer. A 1-second pause sounds confident."],
    feel="Calm and unhurried. Pauses feel normal, not awkward.",
    time="10 minutes<br>daily", rep="1 paragraph + 1 minute talk",
    stop="Pauses make you more anxious. Start with reading before talking.",
    ladder=[("Reading", "marked phrases"), ("Reading", "unmarked text"), ("Talking", "1 minute alone"), ("Real life", "one conversation")],
    mistakes=[("Pausing in the middle of a phrase", "Pause between ideas"),
              ("Filling pauses with “umm”", "A silent pause is fine")],
    challenge="In one conversation today, pause for a breath after each idea.")]),

 dict(n=10, title="Phone and online calls",
  goal="Use your easy, natural voice on <b>phone calls and video calls</b>, where you can't rely on face and gestures.",
  why="On calls, your voice carries all the meaning. Many people go back to a high, squeezed or soft voice when nervous on the phone. Practising calls step by step makes the new voice automatic there too.",
  plan=[("Day 1", "Read 10A. Hum + practise your phone opening line", "10"),
        ("Day 2", "Call a family member using the new voice", "10"),
        ("Day 3", "Call a shop or helpline with a simple question", "10"),
        ("Day 4", "Read 10B. Set up your mic and room for video calls", "15"),
        ("Day 5", "Record a 1-minute video call practice", "15"),
        ("Day 6", "Join a real online call and speak at least once", "10"),
        ("Day 7", "Practice Book Week 10 check + photo to your therapist", "10")],
  ready=["My phone opening line is easy and in my natural pitch", "I made 3 practice calls",
         "My mic and room are set up for video calls"],
  acts=[act(code="10A", title="Your phone voice",
    want='You want to sound <b>confident on the phone</b>.<br>But when you pick up, your voice jumps high or goes weak.',
    why="Why? Nerves raise tension and pitch. A short warm-up and a practised opening line keep your voice in its easy, natural place.",
    wrong="NERVOUS VOICE", right="CALM PHONE VOICE",
    cap_wrong="A high, quick “Hello?” that sounds unsure.",
    cap_right="A warm, natural “Hello, Rahul here” in your own pitch.",
    steps=["Before the call: <b>30 seconds</b> of humming or straw.",
           "Practise your opening: <b>“Hello, this is Rahul.”</b> Natural pitch, easy start.",
           "Hold the phone a little away from your mouth. Speak at a <b>normal</b> loudness.",
           "Keep a calm pace with pauses. Smile slightly: it warms the voice.",
           "After the call, write how your voice felt in the <b>Practice Book</b>."],
    feel="Warm and steady. You sound like yourself.",
    time="5 minutes<br>+ calls", rep="1–3 calls a day",
    stop="The voice gets very tired after calls. Take breaks between calls.",
    ladder=[("Voice note", "to a friend"), ("Family", "a short call"), ("Shop", "a simple question"), ("Office", "a work or college call")],
    mistakes=[("Picking up without a warm-up", "Hum for 30 seconds first"),
              ("Speaking loudly into the phone", "Normal loudness is enough")],
    challenge="Make one call today that you would normally avoid, using your opening line."),
   act(code="10B", title="Video calls and microphones",
    want='You want to sound <b>clear on video calls</b>.<br>But you push your voice to be heard by the laptop, and it gets tired.',
    why="Why? Laptop mics are often far away and rooms are echoey, so people speak louder and tighter. A headset, a quiet room and a sip of water make a big difference.",
    wrong="PUSHING TO BE HEARD", right="LET THE MIC WORK",
    cap_wrong="Leaning in and speaking loudly to a far-away laptop mic.",
    cap_right="A headset or earphone mic close to the mouth. Normal voice.",
    steps=["Use <b>earphones with a mic</b> or a headset, close to your mouth.",
           "Do a test: speak at <b>normal loudness</b> and ask “Can you hear me well?”",
           "Keep <b>water</b> nearby. Sip during long calls.",
           "Hum for 30 seconds before joining. Use your <b>forward buzz</b>.",
           "<b>Record</b> a 1-minute test call. Listen to the loudness and pitch."],
    feel="Relaxed. You speak like you would to someone across a table.",
    time="10 minutes<br>setup + practice", rep="Every video call",
    stop="Your voice is rough after long calls. Add breaks and tell your therapist.",
    ladder=[("Test", "record yourself"), ("Friend", "a short video call"), ("Class", "speak once"), ("Interview", "an online mock interview")],
    mistakes=[("Turning your own volume very low", "Hear yourself comfortably"),
              ("Long calls with no water", "Sip every 15–20 minutes")],
    challenge="Before your next video call, test your mic and speak once at normal loudness.")]),

 dict(n=11, title="Interviews and long talks",
  goal="Use your natural, easy voice in <b>interviews</b>, and keep it going through <b>long talks</b> (presentations, teaching, meetings).",
  why="Interviews bring nerves, and long talks bring tiredness. Both push the voice back to old habits. Planned answers, warm-ups and voice-saving tricks keep the new voice steady.",
  plan=[("Day 1", "Read 11A. Write your “Tell me about yourself” (4 parts)", "15"),
        ("Day 2", "Say it with the buzz, natural pitch and pauses. Record it", "15"),
        ("Day 3", "Practise 3 common questions the same way", "15"),
        ("Day 4", "Read 11B. Plan a 5-minute talk with voice breaks", "15"),
        ("Day 5", "Give the 5-minute talk to a family member", "15"),
        ("Day 6", "Mock interview with a friend or online", "20"),
        ("Day 7", "Practice Book Week 11 check + photo to your therapist", "10")],
  ready=["My “Tell me about yourself” is ready and recorded", "I did one mock interview",
         "I can talk for 5 minutes without voice strain"],
  acts=[act(code="11A", title="Your interview voice",
    want='You want to <b>impress in interviews</b>.<br>But nerves make your voice high, soft or shaky.',
    why="Why? Under stress, the body tightens and the voice rises. A warm-up, a planned first answer and calm pauses help your natural voice come through.",
    wrong="NERVOUS VOICE", right="CONFIDENT VOICE",
    cap_wrong="High, quick and soft. The good content gets lost.",
    cap_right="Natural pitch, steady pace, key words stressed.",
    extra='<h2>“Tell me about yourself” in 4 parts</h2><table class="info"><tr><td><b>1. Now</b></td><td>“I am a final-year B.Com student at …”</td></tr>'
          '<tr><td><b>2. Past</b></td><td>“During my internship at …, I …”</td></tr><tr><td><b>3. Strength</b></td><td>“I am good at …, for example …”</td></tr>'
          '<tr><td><b>4. Why this job</b></td><td>“I’d like to join … because …”</td></tr></table>',
    steps=["Warm up for <b>2 minutes</b>: straw or humming, then “hmm-one, hmm-two”.",
           "Start in your <b>natural pitch</b> with an easy start: “I am …”.",
           "Speak in <b>phrases with pauses</b>. Stress 2–3 key words.",
           "<b>Record</b> your answer. Check pitch, pace and loudness.",
           "Do a <b>mock interview</b> with a friend, family member or your therapist."],
    feel="Calm, grounded and clear. Some nerves are normal.",
    time="15 minutes<br>daily", rep="1 answer × 3 times",
    stop="Your voice is hoarse after practice. Shorter sessions with breaks.",
    ladder=[("Alone", "read the answer"), ("Alone", "say it from memory"), ("Family", "mock interview"), ("Real", "a real interview")],
    mistakes=[("Learning the answer word by word", "Learn the 4 parts, speak naturally"),
              ("No warm-up on the day", "2 minutes of humming before you go in")],
    challenge="Record your “Tell me about yourself” today and send it to your therapist."),
   act(code="11B", title="Long talks without tiring",
    want='You want your voice to <b>last through a long talk</b>.<br>But after 20 minutes it gets tired, rough or weak.',
    why="Why? Long talking is like a long run: you need a warm-up, a steady pace, water and short rests. Teachers and trainers use these same tricks.",
    wrong="NON-STOP TALKING", right="PLANNED TALK",
    cap_wrong="Talking loudly for an hour with no water and no breaks.",
    cap_right="Warm-up, mic if possible, water, and short voice breaks.",
    steps=["Keep <b>water</b> with you. Sip often.",
           "Use a <b>mic</b> for groups of 20 or more, if possible.",
           "Plan a <b>voice break</b> every 20 minutes: a video, a group activity, or questions.",
           "Use your <b>forward buzz</b> and natural pitch. Don't push loudness.",
           "Practise a <b>5-minute talk</b>, then 10 minutes, with breaks."],
    feel="Steady. Some tiredness at the end is normal, but no pain.",
    time="10–20 minutes<br>practice", rep="1 talk, 3 times a week",
    stop="Pain, or a hoarse voice the next morning. Rest and tell your therapist.",
    ladder=[("5 min", "to family"), ("10 min", "to family"), ("Class / team", "short talk"), ("Long talk", "with breaks and water")],
    mistakes=[("Talking over a noisy group", "Wait for quiet, or use a signal"),
              ("Skipping breaks when busy", "Plan breaks into the talk")],
    challenge="Plan one voice break into your next long class, meeting or talk.")]),

 dict(n=12, title="Keeping your voice healthy",
  goal="Keep your new voice for the long term with a <b>10-minute daily routine</b> and a <b>plan for bad voice days</b>.",
  why="Voice habits can slip back under stress, illness or heavy voice use. A short daily routine and a clear plan for setbacks help you keep your progress after the programme.",
  plan=[("Day 1", "Read 12A. Write your 10-minute routine", "10"),
        ("Day 2", "Do the routine. Note how your voice feels", "10"),
        ("Day 3", "Read 12B. Write your setback plan", "10"),
        ("Day 4", "Fill in the “Before vs after” page in the Practice Book", "15"),
        ("Day 5", "Record 1 minute reading + talking. Compare with Week 1", "15"),
        ("Day 6", "Book your first follow-up call for doubts", "5"),
        ("Day 7", "Practice Book Week 12 check + photo to your therapist", "10")],
  ready=["I have a 10-minute routine I can keep", "I have a setback plan",
         "I have compared my Week 1 and Week 12 recordings"],
  acts=[act(code="12A", title="Your 10-minute voice routine",
    want='You want to <b>keep</b> your new voice.<br>But after the programme, you might stop practising.',
    why="Why? A short, regular routine keeps the muscles and habits in practice. It is easier to keep a voice healthy than to fix it again later.",
    wrong="STOP COMPLETELY", right="10 MINUTES A DAY",
    cap_wrong="You stop all practice. Old habits slowly come back.",
    cap_right="A short daily routine keeps your voice easy and steady.",
    steps=["<b>2 min</b>: straw phonation or lip trills (Week 4).",
           "<b>2 min</b>: humming into “mmm-ah” and M-words (Week 5).",
           "<b>2 min</b>: natural pitch counting, with a meter check sometimes (Weeks 6–7).",
           "<b>2 min</b>: easy starts and stronger voice phrases (Week 8).",
           "<b>2 min</b>: read aloud with melody and pauses. Tick it in your Practice Book."],
    feel="Like brushing your teeth: short and automatic.",
    time="10 minutes<br>every day", rep="Daily, for 6 months",
    stop="Your voice gets hoarse for more than 2 weeks. Contact your therapist.",
    ladder=[("Daily", "full routine"), ("Busy days", "2 minutes of straw"), ("Before big days", "extra warm-up"), ("Monthly", "self-check with a recording")],
    mistakes=[("Only practising before interviews", "A little every day works better"),
              ("Changing the routine often", "Keep the same simple routine")],
    challenge="Choose a fixed time of day for your routine and write it in your Practice Book."),
   act(code="12B", title="When your voice has a bad day",
    want='You want to stay <b>calm when your voice goes wrong</b>.<br>But a cold, a long day or stress can bring the old voice back.',
    why="Why have a plan? Setbacks are normal. Knowing what to do turns a bad day into a short break, not a return to the start.",
    wrong="PANIC AND PUSH", right="FOLLOW YOUR PLAN",
    cap_wrong="You push the voice harder to fix it, and it gets worse.",
    cap_right="You rest, hydrate, warm up gently, and get checked if it lasts.",
    steps=["<b>Notice</b> the signs: hoarse, tired, pitch higher, throat tight.",
           "<b>Rest</b> the voice: talk less for 1–2 days. Don't whisper hard.",
           "Drink <b>water</b> and use <b>steam</b>. Do 2-minute straw warm-ups only.",
           "If it is not better in <b>2 weeks</b>, message your therapist.",
           "If you have warning signs (page 1B) or hoarseness for <b>4 weeks</b>, see an <b>ENT doctor</b>."],
    feel="Calm and in control. You know what to do.",
    time="As needed", rep="Every bad voice day",
    stop="Pain, blood, breathing trouble or a neck lump: see a doctor straight away.",
    ladder=[("Notice", "the signs"), ("Rest", "1–2 days"), ("Gentle", "straw only"), ("Check", "therapist or ENT")],
    mistakes=[("Pushing through a bad voice day", "Rest and go gentle"),
              ("Waiting months before asking", "2 weeks: therapist. 4 weeks: ENT")],
    challenge="Write your setback plan in your Practice Book today.")]),
]

INFOS = [
 '''<div class="kicker">Week 1 · Understand</div><h1>How your voice works</h1>
<p class="lead">Your voice is made by three parts working together, like a musical instrument:</p>
<table class="info"><tr><th>Part</th><th>What it does</th><th>Like…</th></tr>
<tr><td><b>1. Breath</b> (lungs)</td><td>Gives the air that powers the voice</td><td>The power</td></tr>
<tr><td><b>2. Voice box</b> (larynx, with two <b>vocal folds</b>)</td><td>The folds vibrate (open and close very fast) to make sound. Faster vibration = higher pitch</td><td>The strings</td></tr>
<tr><td><b>3. Throat, mouth and nose</b></td><td>Shape and boost the sound into clear words</td><td>The speaker box</td></tr></table>
<h2>Your vocal folds, seen from above</h2>%%FOLDS3%%
<p class="sm2">1. Breathing: folds open. 2. Easy voice: folds close gently and vibrate. 3. Hard start or strain: folds slam together.</p>
<div class="note">💡 Your vocal folds are small (about 1.5–2 cm). They vibrate about <b>100–250 times a second</b> when you speak. They need moisture, rest and easy use, like any hard-working part of the body.</div>''',
 '''<div class="kicker">Week 1 · Understand</div><h1>Common voice problems</h1>
<table class="info"><tr><th>Problem</th><th>What you may notice</th><th>What often helps</th></tr>
<tr><td><b>High voice after the teenage years</b> (puberphonia)</td><td>Mostly young men: the speaking voice stays high or cracks, even though the voice box has grown</td><td>Voice therapy to find the natural lower pitch. Case series report good results for most people</td></tr>
<tr><td><b>Strained or tired voice</b> (functional / muscle-tension dysphonia)</td><td>Hoarse, rough or squeezed voice; tired by evening; tight neck</td><td>Voice therapy (direct exercises + voice care). A Cochrane review found it helps, though studies are small</td></tr>
<tr><td><b>Weak or soft voice</b></td><td>People ask you to repeat; you run out of breath</td><td>Breath support, forward buzz, loudness practice</td></tr>
<tr><td><b>Flat or rushed voice</b></td><td>Monotone, fast, sounds nervous</td><td>Melody, stress and pause practice</td></tr>
<tr><td><b>Growths or medical causes</b> (nodules, polyps, infections, reflux and others)</td><td>Hoarseness that lasts, pain, change after illness or surgery</td><td><b>ENT check first.</b> Treatment depends on the cause; therapy is often part of it</td></tr></table>
<h2>Voice box: held high vs settled</h2>%%THROATS%%
<p class="sm2">Left: voice box pulled up and tight, higher pitch. Right: voice box settled and relaxed, natural pitch.</p>''',
 '''<div class="kicker">Week 1 · Understand</div><h1>Myths and facts</h1>
<table class="mf"><tr><th>Myth</th><th>Fact</th></tr>
<tr><td class="myth">✗ A high or weak voice is just how you are; nothing can change it.</td><td class="fact">✓ Many voice patterns are learned habits. Voice therapy helps many people find an easier, natural voice.</td></tr>
<tr><td class="myth">✗ Whispering rests the voice.</td><td class="fact">✓ Hard whispering can strain the voice. Soft, easy voice or quiet rest is better.</td></tr>
<tr><td class="myth">✗ Hot drinks, honey or medicine will fix a hoarse voice.</td><td class="fact">✓ Warm drinks may feel soothing, but water, voice care and therapy matter more. A lasting hoarse voice needs an ENT check.</td></tr>
<tr><td class="myth">✗ To be louder, you must shout.</td><td class="fact">✓ A strong voice comes from steady breath and good resonance, not from squeezing the throat.</td></tr>
<tr><td class="myth">✗ A deeper voice is always better.</td><td class="fact">✓ The goal is your <b>natural, comfortable</b> pitch. Forcing a very deep voice causes strain.</td></tr></table>
<h2>What this programme can and can't do</h2><div class="cando">
<div class="good"><b>✓ It can help you</b><ul><li>speak with less strain and tiredness</li><li>find a comfortable, natural pitch</li><li>be heard without shouting</li><li>sound more confident in calls and interviews</li><li>look after your voice for the long term</li></ul></div>
<div class="bad"><b>✗ No one can honestly promise</b><ul><li>a fixed result in a fixed time</li><li>that exercises replace medical treatment</li><li>that your voice will never change again</li></ul><p>Every person is different. Progress depends a lot on <b>regular practice</b> and a doctor's check where needed.</p></div></div>''',
]

U = dict(
 tag="Voice · English", ptag="Practice Book · Voice", chips=("Voice", "English"),
 hb_cover=("Voice Handbook", "12-week step-by-step practice guide for teens and adults", "Version 1 · research-based · Shared week by week by your therapist"),
 welcome='''<div class="kicker">Start here</div><h1>Welcome</h1>
<p class="lead">This handbook is your step-by-step guide for the next 12 weeks. It explains <b>what to practise</b>, <b>how to do it</b>, <b>how it should feel</b> and <b>for how long</b>, with a picture for every step. You can follow it on your own between sessions.</p>
<h2>How to use this handbook</h2><div class="tiles">
<div class="tile"><div class="ti">🩺</div><b>ENT check first</b><p>Make sure a doctor has checked your throat (Week 1, activity 1B).</p></div>
<div class="tile"><div class="ti">📅</div><b>One week at a time</b><p>Your therapist shares the pages for each week. Don't skip ahead.</p></div>
<div class="tile"><div class="ti">⏱</div><b>10–20 minutes a day</b><p>Short, daily practice works better than long practice once a week.</p></div>
<div class="tile"><div class="ti">👣</div><b>Follow the steps exactly</b><p>Every activity has numbered steps with a picture for each.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Fill in your Practice Book</b><p>Write what you did each day and how your voice felt.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo every Sunday</b><p>Photo your Practice Book page and WhatsApp it to your therapist.</p></div></div>
<h2>How every activity works</h2>
<div class="howpg"><div><span class="pg">Page 1 · Understand it</span><ol><li>The problem: what you want, and what happens</li><li>Why it happens</li><li>Wrong vs right pictures</li></ol></div>
<div><span class="pg">Page 2 · Do it</span><ol><li>5 numbered steps, each with a picture</li><li>How it should feel · how long · how many times · when to stop</li><li>Practice ladder, common mistakes, a real-life challenge</li></ol></div></div>
<div class="note warn"><b>Please read:</b> This is a general guide for voice practice. It is not a personal treatment plan and does not replace your sessions or a doctor's advice. Every person is different, and no one can honestly promise a cure. <b>Stop any exercise that causes pain, dizziness or a hoarse voice</b>, and tell your therapist.</div>''',
 journey='''<div class="kicker">Your plan</div><h1>Your 3-month journey</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">Weeks 1–2</div><b>Understand and care</b><p>How the voice works · ENT check · voice care</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">Weeks 3–5</div><b>Easy voice</b><p>Relaxed body · calm breath · straw · forward buzz</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">Weeks 6–9</div><b>Your best voice</b><p>Natural pitch · easy starts · stronger voice · melody</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">Weeks 10–12</div><b>Real life</b><p>Calls · interviews · long talks · keeping it</p></div></div>
<h2>Your programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, 30 minutes each, within 3 months</span></div>
<div><b>12</b><span>weeks of handbook pages, shared week by week</span></div>
<div><b>1</b><span>Practice Book to log your daily practice and progress</span></div>
<div><b>3–4</b><span>follow-up calls for doubts, up to one a month, for 6 months</span></div></div>
<h2>Your daily practice (10–20 minutes)</h2><div class="daily">
<div><span class="dm">3 min</span><b>Warm-up</b><p>Relax, breathe, then straw or humming (from Week 4)</p></div>
<div><span class="dm">10 min</span><b>This week's skill</b><p>Follow the steps on this week's activity pages</p></div>
<div><span class="dm">5 min</span><b>Real life</b><p>Do the real-life challenge, then write it in your Practice Book</p></div></div>
<div class="note">💡 <b>Missed a day?</b> No problem. Just continue the next day. Steady practice matters more than perfect practice.</div>''',
 approach='''<div class="kicker">Our approach</div><h1>How this programme works, and why</h1>
<p class="lead">This handbook is based on published research and guidance from voice and ENT bodies. It combines four parts:</p>
<table class="info"><tr><th>Part</th><th>What it is</th><th>What the research says</th></tr>
<tr><td><b>1. Check and care</b><br><span class="sm">Weeks 1–2</span></td><td>ENT check, water, steam, fewer strain habits</td><td>Guidelines advise a doctor's check for lasting hoarseness. Voice-care advice works <b>best together with</b> exercises.</td></tr>
<tr><td><b>2. Easy-voice exercises</b><br><span class="sm">Weeks 3–5, 8</span></td><td>Relaxed body, straw and humming, forward buzz (resonant voice), easy starts</td><td>Reviews show straw-type exercises reduce strain on the folds; combined voice therapy helps functional voice problems (small studies).</td></tr>
<tr><td><b>3. Natural pitch</b><br><span class="sm">Weeks 6–7</span></td><td>Finding and keeping a comfortable pitch, with feedback from a meter</td><td>Case series of voice therapy for puberphonia report that most people reach a lower, natural pitch.</td></tr>
<tr><td><b>4. Real life</b><br><span class="sm">Weeks 9–12</span></td><td>Melody, calls, interviews, long talks, keeping it</td><td>New voice habits need practice in real situations to become automatic.</td></tr></table>
<h2>Your two rating scales (use them every day)</h2>
<div class="scales"><div><b>Effort: 1 to 9</b><div class="sc">%%SC%%</div><p>1 = no effort at all · 9 = great strain or tightness</p></div>
<div><b>On target: 1 to 9</b><div class="sc">%%SC%%</div><p>1 = exactly the voice I'm aiming for · 9 = far from it</p></div></div>
<p class="sm2">Rate yourself after practice and after real-life speaking. Your therapist will help you match your ratings to theirs.</p>
<h2>Your goals are yours</h2><div class="note">Some people want a lower, natural pitch. Some want a voice that lasts all day. Some want to be heard in a group. <b>All of these are good goals.</b> Your therapist will agree your target with you.</div>''',
 back='''<div class="kicker">Well done</div><h1>You've completed 12 weeks</h1>
<p class="lead">Whatever your progress looks like, you have learned real tools to use and protect your voice. Keep going.</p>
<div class="prog"><div><b>✓</b><span>Keep your 10-minute daily routine (12A)</span></div><div><b>✓</b><span>Keep your voice-care habits (Week 2)</span></div>
<div><b>✓</b><span>Use your setback plan on bad voice days (12B)</span></div><div><b>✓</b><span>Book your follow-up calls for doubts</span></div></div>
<h2>Need help?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (7 days a week) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">This handbook is general guidance for voice practice. It is not a personal treatment plan and does not replace sessions with your therapist or a doctor's advice. Hoarseness for 4 weeks or more, pain, blood, breathing trouble or a neck lump need a doctor's check.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. For the use of the person named on the cover only. Please do not copy or share.</p>''',
 pb=dict(
  how='''<div class="kicker">Start here</div><h1>How to use your Practice Book</h1>
<p class="lead">This book is where you write <b>what you practised</b> and <b>how your voice felt</b>. It helps you see your own progress, and it helps your therapist guide you.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print it</b><p>Print the pages, or write on them in a PDF app.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Every day: Daily log</b><p>2 minutes after practice: date, minutes, activities, how easy (1–5), your two ratings (1–9).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: Weekly check</b><p>Rate your week, write a win, a real-life try, and your questions.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo</b><p>Photo the 2 pages and WhatsApp them to <b>+91 99106 71188</b>.</p></div>
<div class="tile"><div class="ti">❓</div><b>Questions box</b><p>Write doubts as they come. Ask them in your next session.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Only you and your therapist see this. Be honest. There are no wrong answers.</p></div></div>
<h2>How to rate “How easy was it?”</h2><div class="ease">
<div><b>1</b>Very hard</div><div><b>2</b>Hard</div><div><b>3</b>Okay</div><div><b>4</b>Easy</div><div><b>5</b>Very easy</div></div>
<h2>How to rate how hard a situation is for your voice (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">Effort (1–9) and on-target (1–9) ratings are explained on <b>page 5 of your Handbook</b>.</div>''',
  gauge=dict(g_aim="Easy: 2", g_hard="Very hard: 9", g_scale="0 = my voice is completely easy here · 10 = my voice is at its worst here"),
  situations=["Saying my name", "Phone calls", "Video calls", "Answering in class / meetings", "Talking in a noisy place",
              "Interviews", "Group discussions", "Presentations / long talks", "Meeting new people", "End of a long day"],
  start='''<div class="kicker">Before Week 1</div><h1>My starting point</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. You'll fill in the same page again in Week 12 and compare.</p>
<h2>How hard is it for my voice here? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Do I avoid it?</th></tr>%%ROWS%%</table>
<h2>My voice now</h2><p class="sm2">Effort (1–9): ____ &nbsp; On target (1–9): ____ &nbsp; Average pitch on the Voice meter (if used): ______ Hz</p>
<p class="sm2">☐ Hoarse &nbsp;☐ Tired by evening &nbsp;☐ Too high &nbsp;☐ Too soft &nbsp;☐ Cracks &nbsp;☐ Throat clearing &nbsp;☐ Pain · ENT check: ☐ Done (date ______) ☐ Booked ☐ Not yet</p>
<h2>My 3 goals for this programme</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">Week 12</div><h1>Before vs after</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. Then compare it with your starting point.</p>
<h2>How hard is it for my voice here? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>0–10</th><th>Do I avoid it?</th></tr>%%ROWS%%</table>
<h2>My voice now</h2><p class="sm2">Effort (1–9): ____ &nbsp; On target (1–9): ____ &nbsp; Average pitch on the Voice meter (if used): ______ Hz</p>
<p class="sm2">☐ Hoarse &nbsp;☐ Tired by evening &nbsp;☐ Too high &nbsp;☐ Too soft &nbsp;☐ Cracks &nbsp;☐ Throat clearing &nbsp;☐ Pain</p>
<h2>What changed for me (in my own words)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="R · A · G", must=("My name", "My city", "College / company", "Job role", "“Hello, this is …”", "“Thank you”"),
  hide=("Clearing my throat often", "Shouting over noise", "Hard whispering", "Talking for hours without breaks", "Too little water",
        "Lots of tea / coffee", "Talking a lot with a cold", "Holding my breath while speaking", "Other: __________"),
  lists='''<div class="kicker">Weeks 2, 5, 7</div><h1>My lists</h1>
<h2>My strain habits (Week 2): tick yours</h2><div class="ticks">%%HIDE%%</div>
<h2>My practice words and phrases (Weeks 5–7)</h2><table class="pt"><tr><th>#</th><th>Word or phrase</th><th>Tool</th><th>Colour now</th></tr>%%ROWS%%</table>
<h2>My must-say phrases in my natural voice</h2><table class="pt"><tr><th>Phrase</th><th>Mine</th><th>Easy? ☐</th></tr>%%MUST%%</table>''',
  ladder='''<div class="kicker">Weeks 7–11</div><h1>My voice ladder</h1>
<p class="lead">Write 8 speaking situations, from <b>easiest (1, bottom)</b> to <b>hardest (8, top)</b>. Use your new voice in each step at least 3 times. Move up when it feels easy (4 or less).</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Hard before (0–10)</th><th>Try 1</th><th>Try 2</th><th>Try 3</th></tr>%%ROWS%%</table>
<div class="note">Example: 1 Count aloud alone · 2 Talk to family · 3 Voice note to a friend · 4 Order at a counter · 5 Call a shop · 6 Speak in class / team · 7 Video call · 8 Mock interview</div>''',
  logcols=("Day", "Date", "Minutes", "How easy? (circle)", "Effort 1–9", "Target 1–9", "Real-life try today"),
  q="Questions for my therapist",
  check='''<div class="kicker">%%K%%</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>How much effort did my voice need this week?</td><td>%%S1%%</td></tr>
<tr><td>How tired was my voice by evening?</td><td>%%S2%%</td></tr>
<tr><td>How many days did I practise?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>One real situation I tried</h2><table class="pt sit"><tr><td>What I did</td><td></td></tr><tr><td>How my voice was</td><td></td></tr><tr><td>Next time I'll…</td><td></td></tr></table>
<h2>My win this week (big or small)</h2><div class="lines"><div></div></div>
<h2>Therapist's notes</h2><div class="tbox"></div>
<div class="photo">📷 Take a photo of this page and the daily log, and WhatsApp it to <b>+91 99106 71188</b></div>''',
  special={
   1: '<h2>This week: my voice check</h2><p class="sm">What I hear: ☐ Pitch ☐ Quality ☐ Loudness ☐ Stamina · Where I feel effort: ☐ Neck ☐ Jaw ☐ Throat ☐ Chest · ENT check: ☐ Done ☐ Booked</p>',
   2: '<h2>This week: voice care</h2><p class="sm">Glasses of water a day: ____ · Steam days: ____ · Throat-clears swapped for a sip: ☐ Rarely ☐ Sometimes ☐ Often · Habit I worked on: ______________</p>',
   3: '<h2>This week: body and breath</h2><p class="sm">Release done before practice: ____ / 7 days · Longest easy count on one breath: 1 to ____</p>',
   4: '<h2>This week: straw and humming</h2><p class="sm">Straw hum easy? ☐ Not yet ☐ Sometimes ☐ Yes · Glide smooth? ☐ Not yet ☐ Sometimes ☐ Yes · Voice easier after warm-up? ☐ No ☐ A little ☐ Yes</p>',
   5: '<h2>This week: forward buzz</h2><p class="sm">I feel the buzz on: ☐ Lips ☐ Nose ☐ Not yet · M-phrases with buzz: ☐ Not yet ☐ Sometimes ☐ Yes</p>',
   6: '<h2>This week: natural pitch</h2><p class="sm">Old pitch: ______ Hz · Natural note (“hmm”): ______ Hz · Therapist heard my new pitch? ☐ Yes ☐ Not yet</p>',
   7: '<h2>This week: steady pitch</h2><p class="sm">Average pitch on the meter: Day 3 ______ Hz · Day 5 ______ Hz · People I used the new voice with: ____</p>',
   8: '<h2>This week: easy starts and loudness</h2><p class="sm">Easy start without a click: ☐ Not yet ☐ Sometimes ☐ Yes · Farthest distance with an easy voice: ☐ 1 step ☐ 2 steps ☐ Room ☐ Group</p>',
   9: '<h2>This week: expression</h2><p class="sm">Recording has melody? ☐ Not yet ☐ Mostly ☐ Yes · Pauses between ideas: ☐ Not yet ☐ Sometimes ☐ Often</p>',
   10: '<h2>This week: calls</h2><p class="sm">Phone calls made: ____ · Video calls where I spoke: ____ · Mic / headset set up? ☐ Yes ☐ Not yet</p>',
   11: '<h2>This week: interviews and talks</h2><p class="sm">“Tell me about yourself” recorded? ☐ Yes ☐ No · Mock interviews done: ____ · Longest talk without strain: ____ minutes</p>',
   12: '<h2>This week: routine</h2><p class="sm">Days I did my 10-minute routine: ____ / 7 · Setback plan written? ☐ Yes ☐ Not yet · First follow-up call booked? ☐ Yes ☐ Not yet</p>'},
  end='''<div class="kicker">After Week 12</div><h1>My plan for the next 6 months</h1>
<h2>My 10-minute daily routine</h2><table class="pt sit"><tr><td>Time of day</td><td></td></tr><tr><td>2 min: straw or lip trills</td><td></td></tr>
<tr><td>2 min: humming and M-words</td><td></td></tr><tr><td>2 min: natural pitch counting</td><td></td></tr><tr><td>2 min: easy starts + stronger voice</td><td></td></tr><tr><td>2 min: reading with melody and pauses</td><td></td></tr></table>
<h2>My setback plan</h2><table class="pt sit"><tr><td>Signs of a bad voice day</td><td></td></tr><tr><td>What I'll do for 2 days</td><td></td></tr><tr><td>When I'll call my therapist / ENT</td><td></td></tr></table>
<h2>My follow-up calls (3–4 in 6 months, doubts only)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>My questions</th><th>What I'll try next</th></tr>%%ROWS%%</table>'''),
)
