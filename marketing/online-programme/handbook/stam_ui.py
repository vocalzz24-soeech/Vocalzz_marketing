"""Book text that is not part of the weekly activities, in English (en), Hindi (hi) and Hinglish (hl).
%%NAME%% marks are filled in by build_stam.py. Dr. Tanu must check before any client gets it;
a fluent Hindi reader on the team should proofread the Hindi.
"""
UI = {}

# ======================================================================== ENGLISH
UI["en"] = dict(
 licence="Licensed to: ____________________ · Do not share", disc="General practice guide, not a replacement for therapy",
 tag="Stammering · English", ptag="Practice Book · Stammering", week="Week %%n%%", chips=("Stammering", "English"), name="Name:",
 draft="DRAFT · TO BE CHECKED BY THE THERAPIST BEFORE USE",
 hb_cover=("Stammering Handbook", "12-week step-by-step practice guide for teens and adults", "Version 2 · research-updated · Shared week by week by your therapist"),
 toc_k="Contents", toc_h="What's inside", pg="p.", min="min",
 wk_of="Week %%n%% of 12", goal="This week's goal", practise="This week you will practise", plan="Your 7-day plan", plan_c=("Day", "What to do", "Time"),
 ready="You're ready for next week when…",
 intro_note="✏️ Every day, write what you did in your <b>Practice Book, Week %%n%%</b>. On Day 7, take a photo and WhatsApp it to your therapist.",
 act_k="Week %%n%% · Activity %%c%%", look="Look at the pictures", do="Do it: step by step",
 facts=("How it should feel", "How long", "How many times", "Stop if"), ladder="Practice ladder: easy → hard", mistakes="Common mistakes",
 chal="Real-life challenge", logit="✏️ Log it in your Practice Book, Week %%n%%",
 welcome='''<div class="kicker">Start here</div><h1>Welcome</h1>
<p class="lead">This handbook is your step-by-step guide for the next 12 weeks. It explains <b>what to practise</b>, <b>how to do it</b>, <b>how it should feel</b> and <b>for how long</b>, with a picture for every step. You can follow it on your own between sessions.</p>
<h2>How to use this handbook</h2><div class="tiles">
<div class="tile"><div class="ti">📅</div><b>One week at a time</b><p>Your therapist shares the pages for each week. Don't skip ahead.</p></div>
<div class="tile"><div class="ti">⏱</div><b>15–20 minutes a day</b><p>Short, daily practice works better than long practice once a week.</p></div>
<div class="tile"><div class="ti">👣</div><b>Follow the steps exactly</b><p>Every activity has numbered steps with a picture for each.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Fill in your Practice Book</b><p>Write what you did each day and how easy it felt.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo every Sunday</b><p>Photo your Practice Book page and WhatsApp it to your therapist.</p></div>
<div class="tile"><div class="ti">❓</div><b>Bring your questions</b><p>Write doubts in the Practice Book and ask in your next session.</p></div></div>
<h2>How every activity works</h2>
<div class="howpg"><div><span class="pg">Page 1 · Understand it</span><ol><li>The problem: what you want to say, and what happens</li><li>Why it happens</li><li>Wrong vs right pictures</li></ol></div>
<div><span class="pg">Page 2 · Do it</span><ol><li>5 numbered steps, each with a picture</li><li>How it should feel · how long · how many times · when to stop</li><li>Practice ladder, common mistakes, a real-life challenge</li></ol></div></div>
<div class="note warn"><b>Please read:</b> This is a general guide for people who stammer. It is not a personal treatment plan and does not replace your sessions. Every person is different, and no one can honestly promise a cure. The aim is to help you speak with <b>less effort, less fear and more confidence</b>. Stop any exercise that causes pain or a hoarse voice, and tell your therapist.</div>''',
 journey='''<div class="kicker">Your plan</div><h1>Your 3-month journey</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">Week 1</div><b>Understand</b><p>Notice your own stammer, calmly</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">Weeks 2–5</div><b>Smooth speech</b><p>Gentle start · light touch · natural speed · your hard words</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">Weeks 6–8</div><b>Face the fear</b><p>Blocks · avoidance · thoughts and feelings</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">Weeks 9–12</div><b>Real life</b><p>Phone · interviews · groups · keeping progress</p></div></div>
<h2>Your programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, 30 minutes each, within 3 months</span></div>
<div><b>12</b><span>weeks of handbook pages, shared week by week</span></div>
<div><b>1</b><span>Practice Book to log your daily practice and progress</span></div>
<div><b>3–4</b><span>follow-up calls for doubts, up to one a month, for 6 months</span></div></div>
<h2>Your daily practice (15–20 minutes)</h2><div class="daily">
<div><span class="dm">5 min</span><b>Warm-up</b><p>Smooth speech at practice speed on a few sentences (from Week 2 onwards)</p></div>
<div><span class="dm">10 min</span><b>This week's skill</b><p>Follow the steps on this week's activity pages</p></div>
<div><span class="dm">5 min</span><b>Real life</b><p>Do the real-life challenge, then write it in your Practice Book</p></div></div>
<div class="note">💡 <b>Missed a day?</b> No problem. Just continue the next day. Steady practice matters more than perfect practice.</div>''',
 approach='''<div class="kicker">Our approach</div><h1>How this programme works, and why</h1>
<p class="lead">This handbook is based on published research and guidance from speech therapy bodies. It combines three parts:</p>
<table class="info"><tr><th>Part</th><th>What it is</th><th>What the research says</th></tr>
<tr><td><b>1. Smooth speech</b><br><span class="sm">Weeks 2–5, then used in every week</span></td><td>A slower, smoother way of speaking (gentle starts, light touches, linked words), made natural step by step</td><td><b>Strongest evidence</b> for adults. Reviews report about half as much stammering on average, and it works online too. Results differ from person to person.</td></tr>
<tr><td><b>2. Tools for blocks</b><br><span class="sm">Week 6</span></td><td>What to do during and after a block (ease out, pause and redo)</td><td>Helps some people feel more in control. <b>Weaker evidence</b>, so your therapist decides if it suits you.</td></tr>
<tr><td><b>3. Less fear, less avoiding</b><br><span class="sm">Weeks 7–11</span></td><td>Facing feared words and situations step by step, stammering on purpose, thought work</td><td><b>Smaller studies</b> show less fear and distress. Thought work (CBT) helps worry, and works best alongside smooth speech.</td></tr></table>
<h2>Your two rating scales (use them every day)</h2>
<div class="scales"><div><b>Stammering: 1 to 9</b><div class="sc">%%SC%%</div><p>1 = no stammering · 9 = extremely severe stammering</p></div>
<div><b>Naturalness: 1 to 9</b><div class="sc">%%SC%%</div><p>1 = sounds completely natural · 9 = very unnatural</p></div></div>
<p class="sm2">These scales are similar to the ones used in the <b>Camperdown Program</b>, a well-studied adult programme. Rate yourself after practice and after real-life situations. Your therapist will help you match your ratings to theirs.</p>
<h2>Your goals are yours</h2><div class="note">Some people want to speak more smoothly. Some want to feel less fear. Some want to say everything they want to say, even if they stammer. <b>All of these are good goals.</b> Stammering is not a weakness, and you don't have to “sound perfect” to be a good speaker.</div>''',
 info1='''<div class="kicker">Week 1 · Understand</div><h1>What is stammering?</h1>
<p class="lead">Stammering (also called <b>stuttering</b>, or <b>haklana</b>) is when the flow of speech gets interrupted. You know exactly what you want to say, but the words don't come out smoothly. There are 3 main kinds:</p>
%%TYPES%%
<h2>Other things you may notice</h2><div class="ticks"><span>• Eye blinking or closing</span><span>• Head or jaw jerks</span><span>• Tapping a foot or hand</span><span>• Fillers: “umm”, “actually”</span><span>• Switching to another word</span><span>• Looking away</span><span>• Running out of breath</span><span>• Going red or feeling hot</span></div>
<h2>Good to know</h2><ul class="facts2">
<li>About <b>1 in 100 adults</b> stammer. You are far from alone. Some hide it so well that others never notice (this is called <b>covert</b> or interiorised stammering).</li>
<li>It often <b>changes day to day</b>: worse when stressed, tired or rushed; easier when relaxed.</li>
<li>Many people who stammer are fluent when <b>singing</b>, reading together with someone, or talking to a pet.</li>
<li>It is <b>nobody's fault</b>: not yours, and not your parents'.</li></ul>''',
 info2='''<div class="kicker">Week 1 · Understand</div><h1>The iceberg, and why it happens</h1>
<p class="lead">Stammering is like an iceberg. People see only a small part. The bigger part is <b>under the water</b>: what you feel, think and do to hide it. This programme works on <b>both parts</b>.</p>
<div class="ice">%%ICE%%</div>
<h2>Why does it happen?</h2><table class="info">
<tr><td><b>The brain's wiring</b></td><td>Brain scans show small differences in the connections between speech areas, mostly on the left side of the brain. This affects the timing of speech movements. It is <b>not</b> about intelligence.</td></tr>
<tr><td><b>Genes play a big part</b></td><td>It often runs in families. Twin studies suggest genes explain roughly half or more of the risk, and scientists have found some of the genes involved.</td></tr>
<tr><td><b>It usually starts in childhood</b></td><td>Most often between ages 2 and 5 (on average, before age 3). Most children grow out of it; for some it continues into adult life.</td></tr>
<tr><td><b>Stress makes it worse, but doesn't cause it</b></td><td>Nerves, hurry and pressure can make it worse on the day. They are not the root cause.</td></tr>
<tr><td><b>Habits build up over time</b></td><td>Pushing, hiding and avoiding are learned over years. These can be changed with practice.</td></tr></table>''',
 info3='''<div class="kicker">Week 1 · Understand</div><h1>Myths and facts</h1>
<table class="mf"><tr><th>Myth</th><th>Fact</th></tr>
<tr><td class="myth">✗ People stammer because they are nervous.</td><td class="fact">✓ Nerves can make it worse, but they are not the cause.</td></tr>
<tr><td class="myth">✗ Stammering means you are not smart.</td><td class="fact">✓ Stammering has nothing to do with intelligence.</td></tr>
<tr><td class="myth">✗ It's caused by bad parenting or a shock.</td><td class="fact">✓ It is not caused by parents. It is linked to how the brain times speech.</td></tr>
<tr><td class="myth">✗ You need to learn to breathe properly / take a deep breath.</td><td class="fact">✓ Breathing is not the cause. Calm breathing may help some people relax, but it does not remove a stammer.</td></tr>
<tr><td class="myth">✗ You can't do jobs that need talking.</td><td class="fact">✓ People who stammer work as doctors, teachers, engineers, managers and more.</td></tr>
<tr><td class="myth">✗ There's a medicine or quick cure.</td><td class="fact">✓ No medicine or quick fix is proven. Speech therapy, including online therapy, helps many adults.</td></tr></table>
<h2>What this programme can and can't do</h2><div class="cando">
<div class="good"><b>✓ It can help you</b><ul><li>speak with less effort and tension</li><li>get out of blocks faster</li><li>feel less fear before speaking</li><li>stop avoiding words and situations</li><li>feel more confident in calls and interviews</li></ul></div>
<div class="bad"><b>✗ No one can honestly promise</b><ul><li>a complete cure</li><li>that you will never stammer again</li><li>results in a fixed time</li></ul><p>Every person is different. Progress depends a lot on <b>regular practice</b>.</p></div></div>''',
 refs='''<div class="kicker">Sources</div><h1>Research behind this handbook</h1>
<p class="lead sm2">This handbook is general guidance based on the sources below. It does not replace your therapist's advice for you.</p><ol class="refs">%%REFS%%</ol>''',
 back='''<div class="kicker">Well done</div><h1>You've completed 12 weeks</h1>
<p class="lead">Whatever your progress looks like, you have learned real tools and faced real situations. That takes courage.</p>
<div class="prog"><div><b>✓</b><span>Keep your 10-minute daily routine (12A)</span></div><div><b>✓</b><span>Keep facing situations. Don't start avoiding again</span></div>
<div><b>✓</b><span>Use your setback plan on bad days (12B)</span></div><div><b>✓</b><span>Book your follow-up calls for doubts</span></div></div>
<h2>Need help?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (7 days a week) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">This handbook is general guidance for people who stammer. It is not a personal treatment plan and does not replace sessions with your therapist. Every person is different. If you feel very low or anxious, please talk to your therapist or a mental health professional.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. For the use of the person named on the cover only. Please do not copy or share.</p>''',
 pb=dict(
  cover=("Practice Book", "Your daily log and progress record · 12 weeks", "Print it, fill it in daily, and WhatsApp a photo to your therapist every week"),
  how='''<div class="kicker">Start here</div><h1>How to use your Practice Book</h1>
<p class="lead">This book is where you write <b>what you practised</b> and <b>how it went</b>. It helps you see your own progress, and it helps your therapist guide you.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print it</b><p>Print the pages, or write on them in a PDF app.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Every day: Daily log</b><p>2 minutes after practice: date, minutes, activities, how easy (1–5), your two ratings (1–9).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: Weekly check</b><p>Rate your week, write a win, a real-life try, and your questions.</p></div>
<div class="tile"><div class="ti">📷</div><b>Send a photo</b><p>Photo the 2 pages and WhatsApp them to <b>+91 99106 71188</b>.</p></div>
<div class="tile"><div class="ti">❓</div><b>Questions box</b><p>Write doubts as they come. Ask them in your next session.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Only you and your therapist see this. Be honest. There are no wrong answers.</p></div></div>
<h2>How to rate “How easy was it?”</h2><div class="ease">
<div><b>1</b>Very hard</div><div><b>2</b>Hard</div><div><b>3</b>Okay</div><div><b>4</b>Easy</div><div><b>5</b>Very easy</div></div>
<h2>How to rate fear or difficulty (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">Stammering (1–9) and naturalness (1–9) ratings are explained on <b>page 5 of your Handbook</b>.</div>''',
  gauge=dict(g_aim="Calm: 2", g_hard="Very scared: 9", g_scale="0 = no fear at all · 10 = the most fear I can imagine"),
  situations=["Saying my name", "Phone calls", "Answering in class / meetings", "Ordering food or shopping", "Talking to strangers",
              "Interviews", "Group discussions", "Presentations", "Talking to seniors / boss", "Reading aloud"],
  yn="Yes · Sometimes · No",
  start='''<div class="kicker">Before Week 1</div><h1>My starting point</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. You'll fill in the same page again in Week 12 and compare.</p>
<h2>How much do I fear these situations? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>Fear 0–10</th><th>Do I avoid it?</th></tr>%%ROWS%%</table>
<h2>My ratings now (1–9, see Handbook page 5)</h2><p class="sm2">Stammering: ____ &nbsp;&nbsp; Naturalness: ____ &nbsp;&nbsp; How satisfied am I with my speech? (1 = very, 9 = not at all): ____</p>
<h2>1-minute recording (reading + talking)</h2>
<table class="pt cnt"><tr><th></th><th>Repeats</th><th>Stretches</th><th>Blocks</th><th>Total</th></tr>
<tr><td>Reading 1 min</td><td></td><td></td><td></td><td></td></tr><tr><td>Talking 1 min</td><td></td><td></td><td></td><td></td></tr></table>
<h2>My 3 goals for this programme</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">Week 12</div><h1>Before vs after</h1>
<p class="lead">Date: ____________ &nbsp; Fill this in honestly. Then compare it with your starting point.</p>
<h2>How much do I fear these situations? (circle 0–10)</h2>
<table class="pt"><tr><th>Situation</th><th>Fear 0–10</th><th>Do I avoid it?</th></tr>%%ROWS%%</table>
<h2>My ratings now (1–9, see Handbook page 5)</h2><p class="sm2">Stammering: ____ &nbsp;&nbsp; Naturalness: ____ &nbsp;&nbsp; How satisfied am I with my speech? (1 = very, 9 = not at all): ____</p>
<h2>1-minute recording (reading + talking)</h2>
<table class="pt cnt"><tr><th></th><th>Repeats</th><th>Stretches</th><th>Blocks</th><th>Total</th></tr>
<tr><td>Reading 1 min</td><td></td><td></td><td></td><td></td></tr><tr><td>Talking 1 min</td><td></td><td></td><td></td><td></td></tr></table>
<h2>What changed for me (in my own words)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="R · A · G", must=("First name", "Surname", "City", "College / company", "Job role", "Phone number"),
  hide=("Switching words", "Fillers: umm, actually, like", "Pretending to forget", "Letting others speak for me", "Texting instead of calling",
        "Not asking questions", "Ordering food I don't want", "Avoiding eye contact", "Other: __________"),
  lists='''<div class="kicker">Weeks 1, 5, 7</div><h1>My lists</h1>
<h2>My sound map: hard words (Week 5)</h2><table class="pt"><tr><th>#</th><th>Word</th><th>Tool</th><th>Colour now</th></tr>%%ROWS%%</table>
<h2>My must-say words (Week 5)</h2><table class="pt"><tr><th>Word</th><th>Mine</th><th>Tool for the first sound</th></tr>%%MUST%%</table>
<h2>My hiding habits (Week 7): tick yours</h2><div class="ticks">%%HIDE%%</div>''',
  ladder='''<div class="kicker">Weeks 7–11</div><h1>My fear ladder</h1>
<p class="lead">Write 8 speaking situations, from <b>easiest (1, bottom)</b> to <b>hardest (8, top)</b>. Do each step at least 3 times. Move up when your fear is 4 or less.</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Fear before (0–10)</th><th>Try 1</th><th>Try 2</th><th>Try 3</th></tr>%%ROWS%%</table>
<div class="note">Example: 1 Say my name to a friend · 2 Order at a counter · 3 Ask a stranger the way · 4 Ask a question in class · 5 Call a shop · 6 Speak in a group · 7 Introduce myself to a group · 8 Mock interview</div>''',
  day="Day %%d%%", log_h="Daily log", acts="Activities:",
  logcols=("Day", "Date", "Minutes", "How easy? (circle)", "Stammer 1–9", "Natural 1–9", "Real-life try today"),
  warm="Warm-up done?", q="Questions for my therapist",
  check='''<div class="kicker">%%K%%</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>How hard did speaking feel this week?</td><td>%%S1%%</td></tr>
<tr><td>How much fear did I feel before speaking?</td><td>%%S2%%</td></tr>
<tr><td>How many days did I practise?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>One real situation I tried</h2><table class="pt sit"><tr><td>What I did</td><td></td></tr><tr><td>What happened</td><td></td></tr><tr><td>Next time I'll…</td><td></td></tr></table>
<h2>My win this week (big or small)</h2><div class="lines"><div></div></div>
<h2>Therapist's notes</h2><div class="tbox"></div>
<div class="photo">📷 Take a photo of this page and the daily log, and WhatsApp it to <b>+91 99106 71188</b></div>''',
  special={
   1: '<h2>This week: my recording counts</h2><table class="pt cnt"><tr><th></th><th>Repeats</th><th>Stretches</th><th>Blocks</th></tr><tr><td>Day 2 (reading)</td><td></td><td></td><td></td></tr><tr><td>Day 3 (talking)</td><td></td><td></td><td></td></tr></table><p class="sm">Where do I get tight? ☐ Lips ☐ Tongue tip ☐ Back of tongue ☐ Throat ☐ Chest</p>',
   2: '<h2>This week: smooth speech check</h2><p class="sm">Can I read a paragraph in slow smooth speech? ☐ Not yet ☐ Sometimes ☐ Yes · Can I start “apple” softly, with no click? ☐ Not yet ☐ Sometimes ☐ Yes</p>',
   3: '<h2>This week: light touch (0 = no touch, 10 = very hard)</h2><table class="pt cnt"><tr><th></th><th>P / B</th><th>T / D</th><th>K / G</th></tr><tr><td>My usual press</td><td></td><td></td><td></td></tr><tr><td>Now, with practice</td><td></td><td></td><td></td></tr></table>',
   4: '<h2>This week: my speed</h2><p class="sm">Speed step I reached: ☐ 1 ☐ 2 ☐ 3 · Pauses in real chats: ☐ Not yet ☐ Sometimes ☐ Often</p>',
   5: '<h2>This week: sound map</h2><p class="sm">Words on my map: ____ · Red ____ · Amber ____ · Green ____ · Said my name to a real person? ☐ Yes ☐ Not yet</p>',
   6: '<h2>This week: blocks</h2><p class="sm">Times I eased out of a block: ____ · Times I used pause-and-redo: ____ · Times I pushed harder: ____</p>',
   7: '<h2>This week: facing fear</h2><p class="sm">Easy stammers on purpose: ____ · Fear ladder step reached: ____ / 8 · Times I caught myself switching a word: ____</p>',
   8: '<h2>This week: thought check</h2><table class="pt sit"><tr><td>Worried thought</td><td></td></tr><tr><td>Belief before (0–10)</td><td></td></tr><tr><td>Balanced thought</td><td></td></tr><tr><td>Belief after (0–10)</td><td></td></tr></table>',
   9: '<h2>This week: calls</h2><p class="sm">Calls made: ____ · Calls answered with my name: ____ · Voice notes sent: ____ · Hardest call I made: ______________</p>',
   10: '<h2>This week: interviews</h2><p class="sm">“Tell me about yourself” smooth? ☐ Not yet ☐ Mostly ☐ Yes · Mock interviews done: ____ · Recorded and sent to therapist? ☐ Yes ☐ No</p>',
   11: '<h2>This week: groups</h2><p class="sm">Times I spoke in a group: ____ · Entry lines I used: ______________ · 2-minute talk given to: ____ people</p>',
   12: '<h2>This week: routine</h2><p class="sm">Days I did my 10-minute routine: ____ / 7 · Setback plan written? ☐ Yes ☐ Not yet · First follow-up call booked? ☐ Yes ☐ Not yet</p>'},
  call="Call %%i%%",
  end='''<div class="kicker">After Week 12</div><h1>My plan for the next 6 months</h1>
<h2>My 10-minute daily routine</h2><table class="pt sit"><tr><td>Time of day</td><td></td></tr><tr><td>2 min: smooth speech at practice speed</td><td></td></tr>
<tr><td>3 min: light touch words</td><td></td></tr><tr><td>3 min: reading with pauses</td><td></td></tr><tr><td>2 min: today's challenge</td><td></td></tr></table>
<h2>My setback plan</h2><table class="pt sit"><tr><td>Signs I'm having a setback</td><td></td></tr><tr><td>What I'll do for 3 days</td><td></td></tr><tr><td>Who I'll tell</td><td></td></tr></table>
<h2>My follow-up calls (3–4 in 6 months, doubts only)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>My questions</th><th>What I'll try next</th></tr>%%ROWS%%</table>'''),
)

# ======================================================================== HINDI (Devanagari)
UI["hi"] = dict(
 licence="किसके लिए: ____________________ · शेयर न करें", disc="सामान्य अभ्यास गाइड, थेरेपी का विकल्प नहीं",
 tag="हकलाहट · हिंदी", ptag="प्रैक्टिस बुक · हकलाहट", week="हफ़्ता %%n%%", chips=("हकलाहट", "हिंदी"), name="नाम:",
 draft="ड्राफ़्ट · इस्तेमाल से पहले थेरेपिस्ट जाँच करेंगे",
 hb_cover=("हकलाहट हैंडबुक", "किशोरों और वयस्कों के लिए 12 हफ़्ते की स्टेप-बाय-स्टेप अभ्यास गाइड", "वर्ज़न 2 · रिसर्च के आधार पर अपडेट · थेरेपिस्ट हर हफ़्ते पेज भेजेंगे"),
 toc_k="विषय-सूची", toc_h="इसमें क्या है", pg="पेज", min="मिनट",
 wk_of="हफ़्ता %%n%% (12 में से)", goal="इस हफ़्ते का लक्ष्य", practise="इस हफ़्ते आप ये अभ्यास करेंगे", plan="आपका 7 दिन का प्लान", plan_c=("दिन", "क्या करना है", "समय"),
 ready="अगले हफ़्ते के लिए आप तैयार हैं जब…",
 intro_note="✏️ रोज़ जो किया, वह <b>प्रैक्टिस बुक, हफ़्ता %%n%%</b> में लिखें। 7वें दिन फ़ोटो लेकर थेरेपिस्ट को WhatsApp करें।",
 act_k="हफ़्ता %%n%% · अभ्यास %%c%%", look="तस्वीरें देखें", do="ऐसे करें: एक-एक स्टेप",
 facts=("कैसा महसूस होना चाहिए", "कितनी देर", "कितनी बार", "रुक जाएँ अगर"), ladder="अभ्यास की सीढ़ी: आसान → कठिन", mistakes="आम गलतियाँ",
 chal="असली ज़िंदगी का चैलेंज", logit="✏️ प्रैक्टिस बुक, हफ़्ता %%n%% में लिखें",
 welcome='''<div class="kicker">यहाँ से शुरू करें</div><h1>स्वागत है</h1>
<p class="lead">यह हैंडबुक अगले 12 हफ़्तों के लिए आपकी स्टेप-बाय-स्टेप गाइड है। इसमें बताया गया है कि <b>क्या अभ्यास करना है</b>, <b>कैसे करना है</b>, <b>कैसा महसूस होना चाहिए</b> और <b>कितनी देर</b> करना है, और हर स्टेप के साथ एक तस्वीर है। सेशन के बीच आप इसे खुद फ़ॉलो कर सकते हैं।</p>
<h2>इस हैंडबुक का इस्तेमाल कैसे करें</h2><div class="tiles">
<div class="tile"><div class="ti">📅</div><b>एक बार में एक हफ़्ता</b><p>थेरेपिस्ट हर हफ़्ते के पेज भेजेंगे। आगे के पेज पहले न करें।</p></div>
<div class="tile"><div class="ti">⏱</div><b>रोज़ 15–20 मिनट</b><p>रोज़ थोड़ा अभ्यास, हफ़्ते में एक बार लंबे अभ्यास से बेहतर है।</p></div>
<div class="tile"><div class="ti">👣</div><b>स्टेप ठीक वैसे ही करें</b><p>हर अभ्यास में नंबर वाले स्टेप हैं, हर स्टेप के साथ तस्वीर।</p></div>
<div class="tile"><div class="ti">✏️</div><b>प्रैक्टिस बुक भरें</b><p>रोज़ क्या किया और कितना आसान लगा, लिखें।</p></div>
<div class="tile"><div class="ti">📷</div><b>हर रविवार फ़ोटो भेजें</b><p>प्रैक्टिस बुक के पेज की फ़ोटो थेरेपिस्ट को WhatsApp करें।</p></div>
<div class="tile"><div class="ti">❓</div><b>अपने सवाल लाएँ</b><p>शंकाएँ प्रैक्टिस बुक में लिखें और अगले सेशन में पूछें।</p></div></div>
<h2>हर अभ्यास कैसे बना है</h2>
<div class="howpg"><div><span class="pg">पेज 1 · समझें</span><ol><li>समस्या: आप क्या बोलना चाहते हैं, और क्या होता है</li><li>ऐसा क्यों होता है</li><li>गलत और सही की तस्वीरें</li></ol></div>
<div><span class="pg">पेज 2 · करें</span><ol><li>5 नंबर वाले स्टेप, हर एक के साथ तस्वीर</li><li>कैसा महसूस हो · कितनी देर · कितनी बार · कब रुकें</li><li>अभ्यास की सीढ़ी, आम गलतियाँ, असली ज़िंदगी का चैलेंज</li></ol></div></div>
<div class="note warn"><b>ज़रूर पढ़ें:</b> यह हकलाने वाले लोगों के लिए एक सामान्य गाइड है। यह आपका निजी इलाज प्लान नहीं है और सेशन की जगह नहीं ले सकती। हर व्यक्ति अलग है, और कोई भी ईमानदारी से पूरी तरह ठीक होने का वादा नहीं कर सकता। लक्ष्य है कि आप <b>कम ज़ोर, कम डर और ज़्यादा आत्मविश्वास</b> के साथ बोल सकें। जिस अभ्यास से दर्द हो या आवाज़ बैठ जाए, उसे रोकें और थेरेपिस्ट को बताएँ।</div>''',
 journey='''<div class="kicker">आपका प्लान</div><h1>आपका 3 महीने का सफ़र</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">हफ़्ता 1</div><b>समझना</b><p>अपनी हकलाहट को शांति से पहचानना</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">हफ़्ते 2–5</div><b>स्मूथ स्पीच</b><p>हल्की शुरुआत · हल्का स्पर्श · नैचुरल स्पीड · कठिन शब्द</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">हफ़्ते 6–8</div><b>डर का सामना</b><p>अटकना · बचना · सोच और भावनाएँ</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">हफ़्ते 9–12</div><b>असली ज़िंदगी</b><p>फ़ोन · इंटरव्यू · ग्रुप · प्रगति बनाए रखना</p></div></div>
<h2>आपका प्रोग्राम</h2><div class="prog">
<div><b>15</b><span>वन-टू-वन ऑनलाइन सेशन, हर एक 30 मिनट, 3 महीनों में</span></div>
<div><b>12</b><span>हफ़्तों के हैंडबुक पेज, हर हफ़्ते भेजे जाएँगे</span></div>
<div><b>1</b><span>प्रैक्टिस बुक, रोज़ का अभ्यास और प्रगति लिखने के लिए</span></div>
<div><b>3–4</b><span>फ़ॉलो-अप कॉल शंकाओं के लिए, महीने में ज़्यादा से ज़्यादा एक, 6 महीनों तक</span></div></div>
<h2>आपका रोज़ का अभ्यास (15–20 मिनट)</h2><div class="daily">
<div><span class="dm">5 मिनट</span><b>वॉर्म-अप</b><p>कुछ वाक्य प्रैक्टिस स्पीड पर स्मूथ स्पीच में (हफ़्ता 2 से)</p></div>
<div><span class="dm">10 मिनट</span><b>इस हफ़्ते की स्किल</b><p>इस हफ़्ते के अभ्यास वाले पेज के स्टेप फ़ॉलो करें</p></div>
<div><span class="dm">5 मिनट</span><b>असली ज़िंदगी</b><p>चैलेंज करें, फिर प्रैक्टिस बुक में लिखें</p></div></div>
<div class="note">💡 <b>एक दिन छूट गया?</b> कोई बात नहीं। अगले दिन फिर से शुरू करें। लगातार अभ्यास, परफ़ेक्ट अभ्यास से ज़्यादा ज़रूरी है।</div>''',
 approach='''<div class="kicker">हमारा तरीका</div><h1>यह प्रोग्राम कैसे काम करता है, और क्यों</h1>
<p class="lead">यह हैंडबुक प्रकाशित रिसर्च और स्पीच थेरेपी संस्थाओं की गाइडेंस पर आधारित है। इसमें तीन हिस्से हैं:</p>
<table class="info"><tr><th>हिस्सा</th><th>यह क्या है</th><th>रिसर्च क्या कहती है</th></tr>
<tr><td><b>1. स्मूथ स्पीच</b><br><span class="sm">हफ़्ते 2–5, फिर हर हफ़्ते</span></td><td>धीमा, स्मूथ बोलने का तरीका (हल्की शुरुआत, हल्का स्पर्श, जुड़े हुए शब्द), जिसे धीरे-धीरे नैचुरल बनाया जाता है</td><td>वयस्कों के लिए <b>सबसे मज़बूत सबूत</b>। रिव्यू के अनुसार औसतन हकलाहट लगभग आधी हुई, और यह ऑनलाइन भी काम करता है। नतीजे हर व्यक्ति में अलग होते हैं।</td></tr>
<tr><td><b>2. अटकने के लिए टूल</b><br><span class="sm">हफ़्ता 6</span></td><td>अटकने के दौरान और बाद में क्या करें (धीरे से निकलना, रुककर दोबारा बोलना)</td><td>कुछ लोगों को ज़्यादा कंट्रोल महसूस होता है। <b>सबूत कम</b> हैं, इसलिए थेरेपिस्ट तय करेंगे कि यह आपके लिए ठीक है या नहीं।</td></tr>
<tr><td><b>3. कम डर, कम बचना</b><br><span class="sm">हफ़्ते 7–11</span></td><td>डर वाले शब्दों और हालात का धीरे-धीरे सामना, जानबूझकर हकलाना, सोच पर काम</td><td><b>छोटी स्टडी</b> में डर और परेशानी कम दिखी। सोच पर काम (CBT) चिंता में मदद करता है, और स्मूथ स्पीच के साथ सबसे अच्छा काम करता है।</td></tr></table>
<h2>आपके दो रेटिंग स्केल (रोज़ इस्तेमाल करें)</h2>
<div class="scales"><div><b>हकलाहट: 1 से 9</b><div class="sc">%%SC%%</div><p>1 = बिल्कुल हकलाहट नहीं · 9 = बहुत ज़्यादा हकलाहट</p></div>
<div><b>नैचुरल लगना: 1 से 9</b><div class="sc">%%SC%%</div><p>1 = पूरी तरह नैचुरल · 9 = बिल्कुल नैचुरल नहीं</p></div></div>
<p class="sm2">ये स्केल <b>कैंपरडाउन प्रोग्राम</b> (वयस्कों का एक जाँचा-परखा प्रोग्राम) के स्केल जैसे हैं। अभ्यास के बाद और असली हालात के बाद खुद को रेट करें। थेरेपिस्ट आपकी रेटिंग को अपनी रेटिंग से मिलाने में मदद करेंगे।</p>
<h2>आपके लक्ष्य आपके अपने हैं</h2><div class="note">कुछ लोग ज़्यादा स्मूथ बोलना चाहते हैं। कुछ कम डर चाहते हैं। कुछ चाहते हैं कि जो कहना है वह पूरा कहें, चाहे हकलाएँ भी। <b>ये सभी अच्छे लक्ष्य हैं।</b> हकलाना कमज़ोरी नहीं है, और अच्छा बोलने के लिए “परफ़ेक्ट” बोलना ज़रूरी नहीं।</div>''',
 info1='''<div class="kicker">हफ़्ता 1 · समझें</div><h1>हकलाहट क्या है?</h1>
<p class="lead">हकलाहट (अंग्रेज़ी में <b>stammering</b> या <b>stuttering</b>) तब होती है जब बोलने का बहाव रुक जाता है। आपको ठीक पता होता है कि क्या कहना है, पर शब्द आसानी से नहीं निकलते। इसके 3 मुख्य प्रकार हैं:</p>
%%TYPES%%
<h2>और क्या दिख सकता है</h2><div class="ticks"><span>• आँखें झपकाना या बंद करना</span><span>• सिर या जबड़े का झटका</span><span>• पैर या हाथ थपथपाना</span><span>• “अं…”, “मतलब” जैसे भराव शब्द</span><span>• दूसरा शब्द बोल देना</span><span>• नज़र हटा लेना</span><span>• साँस खत्म हो जाना</span><span>• चेहरा लाल होना या गर्मी लगना</span></div>
<h2>जानने लायक बातें</h2><ul class="facts2">
<li>लगभग <b>100 में से 1 वयस्क</b> हकलाता है। आप अकेले नहीं हैं। कुछ लोग इसे इतना छिपा लेते हैं कि किसी को पता नहीं चलता (इसे <b>छिपी हुई</b> या covert हकलाहट कहते हैं)।</li>
<li>यह अक्सर <b>दिन-ब-दिन बदलती</b> है: तनाव, थकान या जल्दी में ज़्यादा; आराम में कम।</li>
<li>कई लोग <b>गाते समय</b>, किसी के साथ मिलकर पढ़ते समय, या पालतू जानवर से बात करते समय नहीं हकलाते।</li>
<li>यह <b>किसी की गलती नहीं</b> है: न आपकी, न आपके माता-पिता की।</li></ul>''',
 info2='''<div class="kicker">हफ़्ता 1 · समझें</div><h1>आइसबर्ग, और यह क्यों होता है</h1>
<p class="lead">हकलाहट एक आइसबर्ग (बर्फ़ के पहाड़) जैसी है। लोग सिर्फ़ छोटा हिस्सा देखते हैं। बड़ा हिस्सा <b>पानी के नीचे</b> होता है: जो आप महसूस करते हैं, सोचते हैं, और छिपाने के लिए करते हैं। यह प्रोग्राम <b>दोनों हिस्सों</b> पर काम करता है।</p>
<div class="ice">%%ICE%%</div>
<h2>यह क्यों होता है?</h2><table class="info">
<tr><td><b>दिमाग की वायरिंग</b></td><td>ब्रेन स्कैन में बोलने वाले हिस्सों के बीच के कनेक्शन में छोटे अंतर दिखते हैं, ज़्यादातर दिमाग के बाएँ हिस्से में। इससे बोलने की हरकतों की टाइमिंग पर असर पड़ता है। इसका बुद्धि से <b>कोई</b> लेना-देना नहीं।</td></tr>
<tr><td><b>जीन का बड़ा हाथ</b></td><td>यह अक्सर परिवार में चलती है। जुड़वाँ बच्चों की स्टडी के अनुसार लगभग आधा या उससे ज़्यादा जोखिम जीन से आता है, और वैज्ञानिकों ने कुछ जीन पहचाने भी हैं।</td></tr>
<tr><td><b>आमतौर पर बचपन में शुरू होती है</b></td><td>ज़्यादातर 2 से 5 साल की उम्र में (औसतन 3 साल से पहले)। ज़्यादातर बच्चों में यह अपने आप चली जाती है; कुछ में बड़े होने तक रहती है।</td></tr>
<tr><td><b>तनाव इसे बढ़ाता है, पर कारण नहीं है</b></td><td>घबराहट, जल्दी और दबाव उस दिन इसे बढ़ा सकते हैं। ये असली कारण नहीं हैं।</td></tr>
<tr><td><b>आदतें समय के साथ बनती हैं</b></td><td>ज़ोर लगाना, छिपाना और बचना सालों में सीखा जाता है। अभ्यास से इन्हें बदला जा सकता है।</td></tr></table>''',
 info3='''<div class="kicker">हफ़्ता 1 · समझें</div><h1>मिथक और सच</h1>
<table class="mf"><tr><th>मिथक (गलत धारणा)</th><th>सच</th></tr>
<tr><td class="myth">✗ लोग घबराहट की वजह से हकलाते हैं।</td><td class="fact">✓ घबराहट इसे बढ़ा सकती है, पर कारण नहीं है।</td></tr>
<tr><td class="myth">✗ हकलाने का मतलब है कि व्यक्ति होशियार नहीं।</td><td class="fact">✓ हकलाहट का बुद्धि से कोई लेना-देना नहीं।</td></tr>
<tr><td class="myth">✗ यह गलत परवरिश या किसी सदमे से होती है।</td><td class="fact">✓ यह माता-पिता की वजह से नहीं होती। यह दिमाग की बोलने की टाइमिंग से जुड़ी है।</td></tr>
<tr><td class="myth">✗ सही से साँस लेना सीखो / गहरी साँस लो।</td><td class="fact">✓ साँस कारण नहीं है। शांत साँस से कुछ लोगों को आराम मिल सकता है, पर इससे हकलाहट दूर नहीं होती।</td></tr>
<tr><td class="myth">✗ हकलाने वाले बोलने वाली नौकरी नहीं कर सकते।</td><td class="fact">✓ हकलाने वाले लोग डॉक्टर, टीचर, इंजीनियर, मैनेजर और बहुत कुछ हैं।</td></tr>
<tr><td class="myth">✗ इसकी कोई दवा या जल्दी वाला इलाज है।</td><td class="fact">✓ कोई दवा या जल्दी का उपाय साबित नहीं है। स्पीच थेरेपी, ऑनलाइन थेरेपी भी, कई वयस्कों की मदद करती है।</td></tr></table>
<h2>यह प्रोग्राम क्या कर सकता है और क्या नहीं</h2><div class="cando">
<div class="good"><b>✓ यह मदद कर सकता है</b><ul><li>कम ज़ोर और तनाव से बोलने में</li><li>अटकने से जल्दी निकलने में</li><li>बोलने से पहले कम डर में</li><li>शब्दों और हालात से बचना बंद करने में</li><li>कॉल और इंटरव्यू में ज़्यादा आत्मविश्वास में</li></ul></div>
<div class="bad"><b>✗ कोई ईमानदारी से वादा नहीं कर सकता</b><ul><li>पूरी तरह ठीक होने का</li><li>कि आप फिर कभी नहीं हकलाएँगे</li><li>तय समय में नतीजों का</li></ul><p>हर व्यक्ति अलग है। प्रगति बहुत हद तक <b>नियमित अभ्यास</b> पर निर्भर है।</p></div></div>''',
 refs='''<div class="kicker">स्रोत</div><h1>इस हैंडबुक के पीछे की रिसर्च</h1>
<p class="lead sm2">यह हैंडबुक नीचे दिए स्रोतों पर आधारित सामान्य गाइड है। यह आपके लिए थेरेपिस्ट की सलाह की जगह नहीं लेती। (स्रोत अंग्रेज़ी में हैं।)</p><ol class="refs">%%REFS%%</ol>''',
 back='''<div class="kicker">बहुत बढ़िया</div><h1>आपने 12 हफ़्ते पूरे कर लिए</h1>
<p class="lead">आपकी प्रगति जैसी भी हो, आपने असली टूल सीखे और असली हालात का सामना किया। इसके लिए हिम्मत चाहिए।</p>
<div class="prog"><div><b>✓</b><span>10 मिनट का रोज़ का रूटीन जारी रखें (12A)</span></div><div><b>✓</b><span>हालात का सामना करते रहें। फिर से बचना शुरू न करें</span></div>
<div><b>✓</b><span>बुरे दिनों में अपना सेटबैक प्लान अपनाएँ (12B)</span></div><div><b>✓</b><span>शंकाओं के लिए फ़ॉलो-अप कॉल बुक करें</span></div></div>
<h2>मदद चाहिए?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (हफ़्ते के 7 दिन) · ईमेल contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">यह हैंडबुक हकलाने वाले लोगों के लिए सामान्य गाइड है। यह निजी इलाज प्लान नहीं है और थेरेपिस्ट के सेशन की जगह नहीं लेती। हर व्यक्ति अलग है। अगर आप बहुत उदास या चिंतित महसूस करें, तो कृपया अपने थेरेपिस्ट या किसी मानसिक स्वास्थ्य विशेषज्ञ से बात करें।</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, सेक्टर 137, नोएडा। सिर्फ़ कवर पर लिखे व्यक्ति के इस्तेमाल के लिए। कृपया कॉपी या शेयर न करें।</p>''',
 pb=dict(
  cover=("प्रैक्टिस बुक", "आपका रोज़ का लॉग और प्रगति रिकॉर्ड · 12 हफ़्ते", "प्रिंट करें, रोज़ भरें, और हर हफ़्ते फ़ोटो थेरेपिस्ट को WhatsApp करें"),
  how='''<div class="kicker">यहाँ से शुरू करें</div><h1>प्रैक्टिस बुक कैसे इस्तेमाल करें</h1>
<p class="lead">इस किताब में आप लिखते हैं कि <b>क्या अभ्यास किया</b> और <b>कैसा रहा</b>। इससे आपको अपनी प्रगति दिखती है, और थेरेपिस्ट को आपको गाइड करने में मदद मिलती है।</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>प्रिंट करें</b><p>पेज प्रिंट करें, या किसी PDF ऐप में लिखें।</p></div>
<div class="tile"><div class="ti">✏️</div><b>रोज़: डेली लॉग</b><p>अभ्यास के बाद 2 मिनट: तारीख, मिनट, अभ्यास, कितना आसान (1–5), दोनों रेटिंग (1–9)।</p></div>
<div class="tile"><div class="ti">📋</div><b>7वाँ दिन: हफ़्ते की जाँच</b><p>हफ़्ते को रेट करें, एक जीत, एक असली कोशिश और अपने सवाल लिखें।</p></div>
<div class="tile"><div class="ti">📷</div><b>फ़ोटो भेजें</b><p>2 पेज की फ़ोटो <b>+91 99106 71188</b> पर WhatsApp करें।</p></div>
<div class="tile"><div class="ti">❓</div><b>सवालों का बॉक्स</b><p>शंका आते ही लिखें। अगले सेशन में पूछें।</p></div>
<div class="tile"><div class="ti">🔒</div><b>निजी</b><p>इसे सिर्फ़ आप और थेरेपिस्ट देखेंगे। ईमानदारी से लिखें। कोई जवाब गलत नहीं।</p></div></div>
<h2>“कितना आसान था?” कैसे रेट करें</h2><div class="ease">
<div><b>1</b>बहुत कठिन</div><div><b>2</b>कठिन</div><div><b>3</b>ठीक-ठाक</div><div><b>4</b>आसान</div><div><b>5</b>बहुत आसान</div></div>
<h2>डर या कठिनाई कैसे रेट करें (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">हकलाहट (1–9) और नैचुरल लगना (1–9) की रेटिंग <b>हैंडबुक के पेज 5</b> पर समझाई गई है।</div>''',
  gauge=dict(g_aim="शांत: 2", g_hard="बहुत डर: 9", g_scale="0 = बिल्कुल डर नहीं · 10 = सबसे ज़्यादा डर जो सोच सकते हैं"),
  situations=["अपना नाम बोलना", "फ़ोन कॉल", "क्लास / मीटिंग में जवाब देना", "खाना ऑर्डर करना या शॉपिंग", "अनजान लोगों से बात",
              "इंटरव्यू", "ग्रुप डिस्कशन", "प्रेज़ेंटेशन", "सीनियर / बॉस से बात", "ज़ोर से पढ़ना"],
  yn="हाँ · कभी-कभी · नहीं",
  start='''<div class="kicker">हफ़्ता 1 से पहले</div><h1>मेरी शुरुआत</h1>
<p class="lead">तारीख: ____________ &nbsp; ईमानदारी से भरें। हफ़्ता 12 में यही पेज फिर भरेंगे और तुलना करेंगे।</p>
<h2>इन हालात से मुझे कितना डर लगता है? (0–10 पर गोला लगाएँ)</h2>
<table class="pt"><tr><th>हालात</th><th>डर 0–10</th><th>क्या मैं इससे बचता/बचती हूँ?</th></tr>%%ROWS%%</table>
<h2>अभी मेरी रेटिंग (1–9, हैंडबुक पेज 5 देखें)</h2><p class="sm2">हकलाहट: ____ &nbsp;&nbsp; नैचुरल लगना: ____ &nbsp;&nbsp; मैं अपनी बोली से कितना संतुष्ट हूँ? (1 = बहुत, 9 = बिल्कुल नहीं): ____</p>
<h2>1 मिनट की रिकॉर्डिंग (पढ़ना + बोलना)</h2>
<table class="pt cnt"><tr><th></th><th>दोहराना</th><th>खिंचना</th><th>अटकना</th><th>कुल</th></tr>
<tr><td>पढ़ना 1 मिनट</td><td></td><td></td><td></td><td></td></tr><tr><td>बोलना 1 मिनट</td><td></td><td></td><td></td><td></td></tr></table>
<h2>इस प्रोग्राम के लिए मेरे 3 लक्ष्य</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">हफ़्ता 12</div><h1>पहले और बाद</h1>
<p class="lead">तारीख: ____________ &nbsp; ईमानदारी से भरें। फिर अपनी शुरुआत वाले पेज से तुलना करें।</p>
<h2>इन हालात से मुझे कितना डर लगता है? (0–10 पर गोला लगाएँ)</h2>
<table class="pt"><tr><th>हालात</th><th>डर 0–10</th><th>क्या मैं इससे बचता/बचती हूँ?</th></tr>%%ROWS%%</table>
<h2>अभी मेरी रेटिंग (1–9, हैंडबुक पेज 5 देखें)</h2><p class="sm2">हकलाहट: ____ &nbsp;&nbsp; नैचुरल लगना: ____ &nbsp;&nbsp; मैं अपनी बोली से कितना संतुष्ट हूँ? (1 = बहुत, 9 = बिल्कुल नहीं): ____</p>
<h2>1 मिनट की रिकॉर्डिंग (पढ़ना + बोलना)</h2>
<table class="pt cnt"><tr><th></th><th>दोहराना</th><th>खिंचना</th><th>अटकना</th><th>कुल</th></tr>
<tr><td>पढ़ना 1 मिनट</td><td></td><td></td><td></td><td></td></tr><tr><td>बोलना 1 मिनट</td><td></td><td></td><td></td><td></td></tr></table>
<h2>मुझमें क्या बदला (अपने शब्दों में)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="लाल · पीला · हरा", must=("पहला नाम", "सरनेम", "शहर", "कॉलेज / कंपनी", "नौकरी का पद", "फ़ोन नंबर"),
  hide=("शब्द बदलना", "भराव शब्द: अं, मतलब, वो", "भूलने का नाटक करना", "दूसरों से बुलवाना", "कॉल की जगह मैसेज करना",
        "सवाल न पूछना", "जो नहीं चाहिए वो ऑर्डर करना", "नज़र न मिलाना", "और: __________"),
  lists='''<div class="kicker">हफ़्ते 1, 5, 7</div><h1>मेरी लिस्ट</h1>
<h2>मेरा साउंड मैप: कठिन शब्द (हफ़्ता 5)</h2><table class="pt"><tr><th>#</th><th>शब्द</th><th>टूल</th><th>अभी का रंग</th></tr>%%ROWS%%</table>
<h2>मेरे ज़रूरी शब्द (हफ़्ता 5)</h2><table class="pt"><tr><th>शब्द</th><th>मेरा</th><th>पहली आवाज़ का टूल</th></tr>%%MUST%%</table>
<h2>मेरी छिपाने की आदतें (हफ़्ता 7): अपनी पर टिक करें</h2><div class="ticks">%%HIDE%%</div>''',
  ladder='''<div class="kicker">हफ़्ते 7–11</div><h1>मेरी डर की सीढ़ी</h1>
<p class="lead">बोलने के 8 हालात लिखें, <b>सबसे आसान (1, नीचे)</b> से <b>सबसे कठिन (8, ऊपर)</b> तक। हर स्टेप कम से कम 3 बार करें। जब डर 4 या कम हो, तब ऊपर जाएँ।</p>
<table class="pt lad"><tr><th>स्टेप</th><th>हालात</th><th>पहले डर (0–10)</th><th>कोशिश 1</th><th>कोशिश 2</th><th>कोशिश 3</th></tr>%%ROWS%%</table>
<div class="note">उदाहरण: 1 दोस्त को अपना नाम बताना · 2 काउंटर पर ऑर्डर करना · 3 अनजान से रास्ता पूछना · 4 क्लास में सवाल पूछना · 5 दुकान पर कॉल करना · 6 ग्रुप में बोलना · 7 ग्रुप में अपना परिचय देना · 8 मॉक इंटरव्यू</div>''',
  day="दिन %%d%%", log_h="डेली लॉग", acts="अभ्यास:",
  logcols=("दिन", "तारीख", "मिनट", "कितना आसान? (गोला)", "हकलाहट 1–9", "नैचुरल 1–9", "आज की असली कोशिश"),
  warm="वॉर्म-अप किया?", q="थेरेपिस्ट के लिए मेरे सवाल",
  check='''<div class="kicker">%%K%%</div><h1>हफ़्ते की जाँच</h1>
<table class="pt wk"><tr><td>इस हफ़्ते बोलना कितना कठिन लगा?</td><td>%%S1%%</td></tr>
<tr><td>बोलने से पहले कितना डर लगा?</td><td>%%S2%%</td></tr>
<tr><td>कितने दिन अभ्यास किया?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>एक असली हालात जो मैंने आज़माया</h2><table class="pt sit"><tr><td>मैंने क्या किया</td><td></td></tr><tr><td>क्या हुआ</td><td></td></tr><tr><td>अगली बार मैं…</td><td></td></tr></table>
<h2>इस हफ़्ते की मेरी जीत (बड़ी या छोटी)</h2><div class="lines"><div></div></div>
<h2>थेरेपिस्ट के नोट्स</h2><div class="tbox"></div>
<div class="photo">📷 इस पेज और डेली लॉग की फ़ोटो लें, और <b>+91 99106 71188</b> पर WhatsApp करें</div>''',
  special={
   1: '<h2>इस हफ़्ते: मेरी रिकॉर्डिंग की गिनती</h2><table class="pt cnt"><tr><th></th><th>दोहराना</th><th>खिंचना</th><th>अटकना</th></tr><tr><td>दिन 2 (पढ़ना)</td><td></td><td></td><td></td></tr><tr><td>दिन 3 (बोलना)</td><td></td><td></td><td></td></tr></table><p class="sm">मुझे कसाव कहाँ लगता है? ☐ होंठ ☐ जीभ की नोक ☐ जीभ का पिछला हिस्सा ☐ गला ☐ छाती</p>',
   2: '<h2>इस हफ़्ते: स्मूथ स्पीच की जाँच</h2><p class="sm">क्या मैं एक पैराग्राफ़ धीमी स्मूथ स्पीच में पढ़ सकता/सकती हूँ? ☐ अभी नहीं ☐ कभी-कभी ☐ हाँ · क्या “आम” बिना झटके के हल्के से शुरू होता है? ☐ अभी नहीं ☐ कभी-कभी ☐ हाँ</p>',
   3: '<h2>इस हफ़्ते: हल्का स्पर्श (0 = बिल्कुल नहीं, 10 = बहुत ज़ोर)</h2><table class="pt cnt"><tr><th></th><th>प / ब</th><th>त / द</th><th>क / ग</th></tr><tr><td>मेरा आम दबाव</td><td></td><td></td><td></td></tr><tr><td>अब, अभ्यास के बाद</td><td></td><td></td><td></td></tr></table>',
   4: '<h2>इस हफ़्ते: मेरी स्पीड</h2><p class="sm">कौन सा स्पीड स्टेप पहुँचा: ☐ 1 ☐ 2 ☐ 3 · असली बातचीत में ठहराव: ☐ अभी नहीं ☐ कभी-कभी ☐ अक्सर</p>',
   5: '<h2>इस हफ़्ते: साउंड मैप</h2><p class="sm">मैप पर शब्द: ____ · लाल ____ · पीले ____ · हरे ____ · किसी असली व्यक्ति को नाम बताया? ☐ हाँ ☐ अभी नहीं</p>',
   6: '<h2>इस हफ़्ते: अटकना</h2><p class="sm">कितनी बार धीरे से निकला: ____ · कितनी बार रुककर दोबारा बोला: ____ · कितनी बार ज़्यादा ज़ोर लगाया: ____</p>',
   7: '<h2>इस हफ़्ते: डर का सामना</h2><p class="sm">जानबूझकर आसान हकलाहट: ____ · डर की सीढ़ी का स्टेप: ____ / 8 · कितनी बार शब्द बदलते हुए खुद को पकड़ा: ____</p>',
   8: '<h2>इस हफ़्ते: सोच की जाँच</h2><table class="pt sit"><tr><td>चिंता वाली सोच</td><td></td></tr><tr><td>पहले कितना यकीन (0–10)</td><td></td></tr><tr><td>संतुलित सोच</td><td></td></tr><tr><td>बाद में कितना यकीन (0–10)</td><td></td></tr></table>',
   9: '<h2>इस हफ़्ते: कॉल</h2><p class="sm">कितनी कॉल कीं: ____ · कितनी कॉल अपने नाम से उठाईं: ____ · कितने वॉइस नोट भेजे: ____ · सबसे कठिन कॉल: ______________</p>',
   10: '<h2>इस हफ़्ते: इंटरव्यू</h2><p class="sm">“अपने बारे में बताइए” स्मूथ? ☐ अभी नहीं ☐ ज़्यादातर ☐ हाँ · कितने मॉक इंटरव्यू: ____ · रिकॉर्ड करके थेरेपिस्ट को भेजा? ☐ हाँ ☐ नहीं</p>',
   11: '<h2>इस हफ़्ते: ग्रुप</h2><p class="sm">ग्रुप में कितनी बार बोला: ____ · कौन सी शुरुआती लाइन इस्तेमाल की: ______________ · 2 मिनट की बात कितने लोगों के सामने: ____</p>',
   12: '<h2>इस हफ़्ते: रूटीन</h2><p class="sm">10 मिनट का रूटीन कितने दिन: ____ / 7 · सेटबैक प्लान लिखा? ☐ हाँ ☐ अभी नहीं · पहली फ़ॉलो-अप कॉल बुक की? ☐ हाँ ☐ अभी नहीं</p>'},
  call="कॉल %%i%%",
  end='''<div class="kicker">हफ़्ता 12 के बाद</div><h1>अगले 6 महीनों का मेरा प्लान</h1>
<h2>मेरा 10 मिनट का रोज़ का रूटीन</h2><table class="pt sit"><tr><td>दिन का समय</td><td></td></tr><tr><td>2 मिनट: प्रैक्टिस स्पीड पर स्मूथ स्पीच</td><td></td></tr>
<tr><td>3 मिनट: हल्के स्पर्श वाले शब्द</td><td></td></tr><tr><td>3 मिनट: ठहराव के साथ पढ़ना</td><td></td></tr><tr><td>2 मिनट: आज का चैलेंज</td><td></td></tr></table>
<h2>मेरा सेटबैक प्लान</h2><table class="pt sit"><tr><td>सेटबैक के संकेत</td><td></td></tr><tr><td>3 दिन मैं क्या करूँगा/करूँगी</td><td></td></tr><tr><td>किसे बताऊँगा/बताऊँगी</td><td></td></tr></table>
<h2>मेरी फ़ॉलो-अप कॉल (6 महीनों में 3–4, सिर्फ़ शंकाएँ)</h2>
<table class="pt"><tr><th></th><th>तारीख</th><th>मेरे सवाल</th><th>आगे क्या आज़माऊँगा/आज़माऊँगी</th></tr>%%ROWS%%</table>'''),
)

# ======================================================================== HINGLISH (Roman)
UI["hl"] = dict(
 licence="Kiske liye: ____________________ · Share na karein", disc="General practice guide, therapy ka replacement nahi",
 tag="Stammering · Hinglish", ptag="Practice Book · Stammering", week="Week %%n%%", chips=("Stammering", "Hinglish"), name="Naam:",
 draft="DRAFT · use se pehle therapist check karenge",
 hb_cover=("Stammering Handbook", "Teens aur adults ke liye 12 week ka step-by-step practice guide", "Version 2 · research ke basis par update · therapist har week pages bhejenge"),
 toc_k="Contents", toc_h="Is book mein kya hai", pg="Page", min="min",
 wk_of="Week %%n%% (12 mein se)", goal="Is week ka goal", practise="Is week aap yeh practice karoge", plan="Aapka 7 din ka plan", plan_c=("Din", "Kya karna hai", "Time"),
 ready="Aap next week ke liye ready ho jab…",
 intro_note="✏️ Roz jo kiya, woh <b>Practice Book, Week %%n%%</b> mein likho. Day 7 par photo lekar therapist ko WhatsApp karo.",
 act_k="Week %%n%% · Activity %%c%%", look="Pictures dekho", do="Aise karo: step by step",
 facts=("Kaisa feel hona chahiye", "Kitni der", "Kitni baar", "Ruk jao agar"), ladder="Practice ladder: easy → hard", mistakes="Common galtiyaan",
 chal="Real life challenge", logit="✏️ Practice Book, Week %%n%% mein likho",
 welcome='''<div class="kicker">Yahan se shuru karo</div><h1>Welcome</h1>
<p class="lead">Yeh handbook agle 12 weeks ke liye aapka step-by-step guide hai. Isme bataya gaya hai ki <b>kya practice karna hai</b>, <b>kaise karna hai</b>, <b>kaisa feel hona chahiye</b> aur <b>kitni der</b> karna hai, aur har step ke saath ek picture hai. Sessions ke beech aap ise khud follow kar sakte ho.</p>
<h2>Is handbook ko kaise use karein</h2><div class="tiles">
<div class="tile"><div class="ti">📅</div><b>Ek time par ek week</b><p>Therapist har week ke pages bhejenge. Aage ke pages pehle mat karo.</p></div>
<div class="tile"><div class="ti">⏱</div><b>Roz 15–20 minute</b><p>Roz thoda practice, week mein ek baar lambe practice se better hai.</p></div>
<div class="tile"><div class="ti">👣</div><b>Steps bilkul waise hi karo</b><p>Har activity mein numbered steps hain, har step ke saath picture.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Practice Book bharo</b><p>Roz kya kiya aur kitna easy laga, likho.</p></div>
<div class="tile"><div class="ti">📷</div><b>Har Sunday photo bhejo</b><p>Practice Book page ki photo therapist ko WhatsApp karo.</p></div>
<div class="tile"><div class="ti">❓</div><b>Apne sawaal laao</b><p>Doubts Practice Book mein likho aur next session mein poocho.</p></div></div>
<h2>Har activity kaise bani hai</h2>
<div class="howpg"><div><span class="pg">Page 1 · Samjho</span><ol><li>Problem: aap kya bolna chahte ho, aur kya hota hai</li><li>Aisa kyun hota hai</li><li>Galat aur sahi ki pictures</li></ol></div>
<div><span class="pg">Page 2 · Karo</span><ol><li>5 numbered steps, har ek ke saath picture</li><li>Kaisa feel ho · kitni der · kitni baar · kab rukna</li><li>Practice ladder, common galtiyaan, real life challenge</li></ol></div></div>
<div class="note warn"><b>Zaroor padho:</b> Yeh stammer karne wale logon ke liye ek general guide hai. Yeh aapka personal treatment plan nahi hai aur sessions ki jagah nahi le sakti. Har insaan alag hai, aur koi bhi honestly poori tarah theek hone ka promise nahi kar sakta. Goal hai ki aap <b>kam zor, kam darr aur zyada confidence</b> ke saath bol sako. Jis activity se dard ho ya awaaz baith jaaye, use roko aur therapist ko batao.</div>''',
 journey='''<div class="kicker">Aapka plan</div><h1>Aapka 3 mahine ka safar</h1>
<div class="phases"><div class="phase" style="border-color:#7cb8ea"><div class="pw" style="background:#7cb8ea">Week 1</div><b>Samajhna</b><p>Apni stammering ko calmly notice karna</p></div>
<div class="phase" style="border-color:#2f8fdc"><div class="pw" style="background:#2f8fdc">Weeks 2–5</div><b>Smooth speech</b><p>Easy start · light touch · natural speed · mushkil words</p></div>
<div class="phase" style="border-color:#16609f"><div class="pw" style="background:#16609f">Weeks 6–8</div><b>Darr ka saamna</b><p>Blocks · avoid karna · soch aur feelings</p></div>
<div class="phase" style="border-color:#21a366"><div class="pw" style="background:#21a366">Weeks 9–12</div><b>Real life</b><p>Phone · interview · group · progress banaye rakhna</p></div></div>
<h2>Aapka programme</h2><div class="prog">
<div><b>15</b><span>one-to-one online sessions, har ek 30 minute, 3 mahine mein</span></div>
<div><b>12</b><span>weeks ke handbook pages, har week bheje jaayenge</span></div>
<div><b>1</b><span>Practice Book, roz ka practice aur progress likhne ke liye</span></div>
<div><b>3–4</b><span>follow-up calls doubts ke liye, mahine mein max ek, 6 mahine tak</span></div></div>
<h2>Aapka daily practice (15–20 minute)</h2><div class="daily">
<div><span class="dm">5 min</span><b>Warm-up</b><p>Kuch sentences practice speed par smooth speech mein (Week 2 se)</p></div>
<div><span class="dm">10 min</span><b>Is week ki skill</b><p>Is week ke activity page ke steps follow karo</p></div>
<div><span class="dm">5 min</span><b>Real life</b><p>Challenge karo, phir Practice Book mein likho</p></div></div>
<div class="note">💡 <b>Ek din miss ho gaya?</b> Koi baat nahi. Agle din phir shuru karo. Regular practice, perfect practice se zyada important hai.</div>''',
 approach='''<div class="kicker">Hamara tareeka</div><h1>Yeh programme kaise kaam karta hai, aur kyun</h1>
<p class="lead">Yeh handbook published research aur speech therapy organisations ki guidance par based hai. Isme teen parts hain:</p>
<table class="info"><tr><th>Part</th><th>Yeh kya hai</th><th>Research kya kehti hai</th></tr>
<tr><td><b>1. Smooth speech</b><br><span class="sm">Weeks 2–5, phir har week</span></td><td>Dheema, smooth bolne ka tareeka (easy start, light touch, jude hue words), jise dheere-dheere natural banaya jaata hai</td><td>Adults ke liye <b>sabse strong evidence</b>. Reviews ke hisaab se average stammering lagbhag aadhi hui, aur yeh online bhi kaam karta hai. Results har insaan mein alag hote hain.</td></tr>
<tr><td><b>2. Block ke liye tools</b><br><span class="sm">Week 6</span></td><td>Block ke dauraan aur baad mein kya karein (dheere nikalna, ruk kar dobara bolna)</td><td>Kuch logon ko zyada control feel hota hai. <b>Evidence kam</b> hai, isliye therapist decide karenge ki yeh aapke liye theek hai ya nahi.</td></tr>
<tr><td><b>3. Kam darr, kam avoid</b><br><span class="sm">Weeks 7–11</span></td><td>Darr wale words aur situations ka dheere-dheere saamna, jaan-boojhkar stammer karna, soch par kaam</td><td><b>Chhoti studies</b> mein darr aur pareshani kam dikhi. Soch par kaam (CBT) anxiety mein help karta hai, aur smooth speech ke saath best kaam karta hai.</td></tr></table>
<h2>Aapke do rating scales (roz use karo)</h2>
<div class="scales"><div><b>Stammering: 1 se 9</b><div class="sc">%%SC%%</div><p>1 = bilkul stammering nahi · 9 = bahut zyada stammering</p></div>
<div><b>Natural lagna: 1 se 9</b><div class="sc">%%SC%%</div><p>1 = poora natural · 9 = bilkul natural nahi</p></div></div>
<p class="sm2">Yeh scales <b>Camperdown Program</b> (adults ka ek tested programme) ke scales jaise hain. Practice ke baad aur real situations ke baad khud ko rate karo. Therapist aapki rating ko apni rating se match karne mein help karenge.</p>
<h2>Aapke goals aapke apne hain</h2><div class="note">Kuch log zyada smooth bolna chahte hain. Kuch kam darr chahte hain. Kuch chahte hain ki jo kehna hai woh poora kahein, chahe stammer ho. <b>Yeh sab achhe goals hain.</b> Stammering kamzori nahi hai, aur achha bolne ke liye “perfect” bolna zaroori nahi.</div>''',
 info1='''<div class="kicker">Week 1 · Samjho</div><h1>Stammering kya hai?</h1>
<p class="lead">Stammering (haklana, ya <b>stuttering</b>) tab hoti hai jab bolne ka flow ruk jaata hai. Aapko exactly pata hota hai kya kehna hai, par words aasaani se nahi nikalte. Iske 3 main types hain:</p>
%%TYPES%%
<h2>Aur kya dikh sakta hai</h2><div class="ticks"><span>• Aankhein jhapkana ya band karna</span><span>• Sir ya jaw ka jhatka</span><span>• Pair ya haath thapthapana</span><span>• “Umm…”, “matlab” jaise filler words</span><span>• Doosra word bol dena</span><span>• Nazar hata lena</span><span>• Saans khatam ho jaana</span><span>• Chehra laal hona ya garmi lagna</span></div>
<h2>Jaanne layak baatein</h2><ul class="facts2">
<li>Lagbhag <b>100 mein se 1 adult</b> stammer karta hai. Aap akele nahi ho. Kuch log ise itna chhupa lete hain ki kisi ko pata nahi chalta (ise <b>chhupi hui</b> ya covert stammering kehte hain).</li>
<li>Yeh aksar <b>din-ba-din badalti</b> hai: stress, thakaan ya jaldi mein zyada; relax hone par kam.</li>
<li>Kai log <b>gaate samay</b>, kisi ke saath milkar padhte samay, ya pet se baat karte samay stammer nahi karte.</li>
<li>Yeh <b>kisi ki galti nahi</b> hai: na aapki, na aapke parents ki.</li></ul>''',
 info2='''<div class="kicker">Week 1 · Samjho</div><h1>Iceberg, aur yeh kyun hota hai</h1>
<p class="lead">Stammering ek iceberg (barf ke pahaad) jaisi hai. Log sirf chhota hissa dekhte hain. Bada hissa <b>paani ke neeche</b> hota hai: jo aap feel karte ho, sochte ho, aur chhupane ke liye karte ho. Yeh programme <b>dono hisson</b> par kaam karta hai.</p>
<div class="ice">%%ICE%%</div>
<h2>Yeh kyun hota hai?</h2><table class="info">
<tr><td><b>Dimaag ki wiring</b></td><td>Brain scans mein bolne wale hisson ke beech connections mein chhote differences dikhte hain, zyadatar dimaag ke left side mein. Isse bolne ki movements ki timing par asar padta hai. Iska intelligence se <b>koi</b> lena-dena nahi.</td></tr>
<tr><td><b>Genes ka bada haath</b></td><td>Yeh aksar family mein chalti hai. Twins ki studies ke hisaab se lagbhag aadha ya usse zyada risk genes se aata hai, aur scientists ne kuch genes pehchaane bhi hain.</td></tr>
<tr><td><b>Usually bachpan mein shuru hoti hai</b></td><td>Zyadatar 2 se 5 saal ki umar mein (average 3 saal se pehle). Zyadatar bachchon mein yeh apne aap chali jaati hai; kuch mein bade hone tak rehti hai.</td></tr>
<tr><td><b>Stress ise badhata hai, par cause nahi hai</b></td><td>Ghabrahat, jaldi aur pressure us din ise badha sakte hain. Yeh asli cause nahi hain.</td></tr>
<tr><td><b>Aadatein time ke saath banti hain</b></td><td>Zor lagana, chhupana aur avoid karna saalon mein seekha jaata hai. Practice se inhe badla ja sakta hai.</td></tr></table>''',
 info3='''<div class="kicker">Week 1 · Samjho</div><h1>Myths aur sach</h1>
<table class="mf"><tr><th>Myth (galat dhaarna)</th><th>Sach</th></tr>
<tr><td class="myth">✗ Log ghabrahat ki wajah se stammer karte hain.</td><td class="fact">✓ Ghabrahat ise badha sakti hai, par cause nahi hai.</td></tr>
<tr><td class="myth">✗ Stammer karne ka matlab hai insaan smart nahi.</td><td class="fact">✓ Stammering ka intelligence se koi lena-dena nahi.</td></tr>
<tr><td class="myth">✗ Yeh galat parvarish ya kisi shock se hoti hai.</td><td class="fact">✓ Yeh parents ki wajah se nahi hoti. Yeh dimaag ki speech timing se judi hai.</td></tr>
<tr><td class="myth">✗ Sahi se saans lena seekho / gehri saans lo.</td><td class="fact">✓ Saans cause nahi hai. Calm saans se kuch logon ko aaram mil sakta hai, par isse stammering door nahi hoti.</td></tr>
<tr><td class="myth">✗ Stammer karne wale speaking wali job nahi kar sakte.</td><td class="fact">✓ Stammer karne wale log doctor, teacher, engineer, manager aur bahut kuch hain.</td></tr>
<tr><td class="myth">✗ Iski koi dawa ya quick fix hai.</td><td class="fact">✓ Koi dawa ya quick fix proven nahi hai. Speech therapy, online therapy bhi, kai adults ki help karti hai.</td></tr></table>
<h2>Yeh programme kya kar sakta hai aur kya nahi</h2><div class="cando">
<div class="good"><b>✓ Yeh help kar sakta hai</b><ul><li>Kam zor aur tension se bolne mein</li><li>Blocks se jaldi nikalne mein</li><li>Bolne se pehle kam darr mein</li><li>Words aur situations avoid karna band karne mein</li><li>Calls aur interviews mein zyada confidence mein</li></ul></div>
<div class="bad"><b>✗ Koi honestly promise nahi kar sakta</b><ul><li>Poori tarah theek hone ka</li><li>Ki aap phir kabhi stammer nahi karoge</li><li>Fixed time mein results ka</li></ul><p>Har insaan alag hai. Progress kaafi had tak <b>regular practice</b> par depend karti hai.</p></div></div>''',
 refs='''<div class="kicker">Sources</div><h1>Is handbook ke peeche ki research</h1>
<p class="lead sm2">Yeh handbook neeche diye sources par based general guide hai. Yeh aapke liye therapist ki salah ki jagah nahi leti.</p><ol class="refs">%%REFS%%</ol>''',
 back='''<div class="kicker">Bahut badhiya</div><h1>Aapne 12 weeks poore kar liye</h1>
<p class="lead">Aapki progress jaisi bhi ho, aapne real tools seekhe aur real situations ka saamna kiya. Iske liye himmat chahiye.</p>
<div class="prog"><div><b>✓</b><span>10 minute ka daily routine jaari rakho (12A)</span></div><div><b>✓</b><span>Situations ka saamna karte raho. Phir se avoid karna shuru mat karo</span></div>
<div><b>✓</b><span>Bure dinon mein apna setback plan use karo (12B)</span></div><div><b>✓</b><span>Doubts ke liye follow-up call book karo</span></div></div>
<h2>Help chahiye?</h2><div class="note big">WhatsApp <b>+91 99106 71188</b> (week ke 7 din) · Email contactus@vocalzz.com · vocalzz.com</div>
<div class="note warn">Yeh handbook stammer karne wale logon ke liye general guide hai. Yeh personal treatment plan nahi hai aur therapist ke sessions ki jagah nahi leti. Har insaan alag hai. Agar aap bahut udaas ya anxious feel karo, toh please apne therapist ya kisi mental health professional se baat karo.</div>
<p class="sm" style="margin-top:6mm">© Vocalzz Speech &amp; Audio, Sector 137, Noida. Sirf cover par likhe insaan ke use ke liye. Please copy ya share na karein.</p>''',
 pb=dict(
  cover=("Practice Book", "Aapka daily log aur progress record · 12 weeks", "Print karo, roz bharo, aur har week photo therapist ko WhatsApp karo"),
  how='''<div class="kicker">Yahan se shuru karo</div><h1>Practice Book kaise use karein</h1>
<p class="lead">Is book mein aap likhte ho ki <b>kya practice kiya</b> aur <b>kaisa raha</b>. Isse aapko apni progress dikhti hai, aur therapist ko aapko guide karne mein help milti hai.</p>
<div class="tiles">
<div class="tile"><div class="ti">🖨️</div><b>Print karo</b><p>Pages print karo, ya kisi PDF app mein likho.</p></div>
<div class="tile"><div class="ti">✏️</div><b>Roz: daily log</b><p>Practice ke baad 2 minute: date, minute, activities, kitna easy (1–5), dono ratings (1–9).</p></div>
<div class="tile"><div class="ti">📋</div><b>Day 7: weekly check</b><p>Week ko rate karo, ek jeet, ek real try aur apne sawaal likho.</p></div>
<div class="tile"><div class="ti">📷</div><b>Photo bhejo</b><p>2 pages ki photo <b>+91 99106 71188</b> par WhatsApp karo.</p></div>
<div class="tile"><div class="ti">❓</div><b>Sawaal box</b><p>Doubt aate hi likho. Next session mein poocho.</p></div>
<div class="tile"><div class="ti">🔒</div><b>Private</b><p>Ise sirf aap aur therapist dekhenge. Honestly likho. Koi jawaab galat nahi.</p></div></div>
<h2>“Kitna easy tha?” kaise rate karein</h2><div class="ease">
<div><b>1</b>Bahut mushkil</div><div><b>2</b>Mushkil</div><div><b>3</b>Theek-thaak</div><div><b>4</b>Easy</div><div><b>5</b>Bahut easy</div></div>
<h2>Darr ya difficulty kaise rate karein (0–10)</h2><div class="gauge">%%GAUGE%%</div>
<div class="note">Stammering (1–9) aur natural lagna (1–9) ki rating <b>Handbook ke page 5</b> par samjhayi gayi hai.</div>''',
  gauge=dict(g_aim="Calm: 2", g_hard="Bahut darr: 9", g_scale="0 = bilkul darr nahi · 10 = sabse zyada darr jo soch sakte ho"),
  situations=["Apna naam bolna", "Phone call", "Class / meeting mein jawaab dena", "Khana order karna ya shopping", "Anjaan logon se baat",
              "Interview", "Group discussion", "Presentation", "Senior / boss se baat", "Zor se padhna"],
  yn="Haan · Kabhi · Nahi",
  start='''<div class="kicker">Week 1 se pehle</div><h1>Meri shuruaat</h1>
<p class="lead">Date: ____________ &nbsp; Honestly bharo. Week 12 mein yahi page phir bharoge aur compare karoge.</p>
<h2>In situations se mujhe kitna darr lagta hai? (0–10 par gola lagao)</h2>
<table class="pt"><tr><th>Situation</th><th>Darr 0–10</th><th>Avoid karta/karti hoon?</th></tr>%%ROWS%%</table>
<h2>Abhi meri rating (1–9, Handbook page 5 dekho)</h2><p class="sm2">Stammering: ____ &nbsp;&nbsp; Natural lagna: ____ &nbsp;&nbsp; Main apni speech se kitna satisfied hoon? (1 = bahut, 9 = bilkul nahi): ____</p>
<h2>1 minute ki recording (padhna + bolna)</h2>
<table class="pt cnt"><tr><th></th><th>Repeat</th><th>Stretch</th><th>Block</th><th>Total</th></tr>
<tr><td>Padhna 1 min</td><td></td><td></td><td></td><td></td></tr><tr><td>Bolna 1 min</td><td></td><td></td><td></td><td></td></tr></table>
<h2>Is programme ke liye mere 3 goals</h2><div class="lines"><div>1.</div><div>2.</div><div>3.</div></div>''',
  start_after='''<div class="kicker">Week 12</div><h1>Pehle aur baad</h1>
<p class="lead">Date: ____________ &nbsp; Honestly bharo. Phir apne shuruaat wale page se compare karo.</p>
<h2>In situations se mujhe kitna darr lagta hai? (0–10 par gola lagao)</h2>
<table class="pt"><tr><th>Situation</th><th>Darr 0–10</th><th>Avoid karta/karti hoon?</th></tr>%%ROWS%%</table>
<h2>Abhi meri rating (1–9, Handbook page 5 dekho)</h2><p class="sm2">Stammering: ____ &nbsp;&nbsp; Natural lagna: ____ &nbsp;&nbsp; Main apni speech se kitna satisfied hoon? (1 = bahut, 9 = bilkul nahi): ____</p>
<h2>1 minute ki recording (padhna + bolna)</h2>
<table class="pt cnt"><tr><th></th><th>Repeat</th><th>Stretch</th><th>Block</th><th>Total</th></tr>
<tr><td>Padhna 1 min</td><td></td><td></td><td></td><td></td></tr><tr><td>Bolna 1 min</td><td></td><td></td><td></td><td></td></tr></table>
<h2>Mujhme kya badla (apne words mein)</h2><div class="lines"><div></div><div></div><div></div></div>''',
  rag="Red · Amber · Green", must=("First name", "Surname", "Shehar", "College / company", "Job role", "Phone number"),
  hide=("Word badalna", "Fillers: umm, matlab, woh", "Bhoolne ka naatak", "Doosron se bulwana", "Call ki jagah message",
        "Sawaal na poochna", "Jo nahi chahiye woh order karna", "Nazar na milana", "Aur: __________"),
  lists='''<div class="kicker">Weeks 1, 5, 7</div><h1>Meri lists</h1>
<h2>Mera sound map: mushkil words (Week 5)</h2><table class="pt"><tr><th>#</th><th>Word</th><th>Tool</th><th>Abhi ka colour</th></tr>%%ROWS%%</table>
<h2>Mere must-say words (Week 5)</h2><table class="pt"><tr><th>Word</th><th>Mera</th><th>First sound ka tool</th></tr>%%MUST%%</table>
<h2>Meri chhupane ki aadatein (Week 7): apni par tick karo</h2><div class="ticks">%%HIDE%%</div>''',
  ladder='''<div class="kicker">Weeks 7–11</div><h1>Meri darr ki seedhi</h1>
<p class="lead">Bolne ki 8 situations likho, <b>sabse easy (1, neeche)</b> se <b>sabse mushkil (8, upar)</b> tak. Har step kam se kam 3 baar karo. Jab darr 4 ya kam ho, tab upar jao.</p>
<table class="pt lad"><tr><th>Step</th><th>Situation</th><th>Pehle darr (0–10)</th><th>Try 1</th><th>Try 2</th><th>Try 3</th></tr>%%ROWS%%</table>
<div class="note">Example: 1 dost ko apna naam batana · 2 counter par order · 3 anjaan se raasta poochna · 4 class mein sawaal · 5 dukaan par call · 6 group mein bolna · 7 group mein introduction · 8 mock interview</div>''',
  day="Din %%d%%", log_h="Daily log", acts="Activities:",
  logcols=("Din", "Date", "Minute", "Kitna easy? (gola)", "Stammering 1–9", "Natural 1–9", "Aaj ki real try"),
  warm="Warm-up kiya?", q="Therapist ke liye mere sawaal",
  check='''<div class="kicker">%%K%%</div><h1>Weekly check</h1>
<table class="pt wk"><tr><td>Is week bolna kitna mushkil laga?</td><td>%%S1%%</td></tr>
<tr><td>Bolne se pehle kitna darr laga?</td><td>%%S2%%</td></tr>
<tr><td>Kitne din practice kiya?</td><td>%%S3%%</td></tr></table>
%%SPECIAL%%
<h2>Ek real situation jo maine try ki</h2><table class="pt sit"><tr><td>Maine kya kiya</td><td></td></tr><tr><td>Kya hua</td><td></td></tr><tr><td>Agli baar main…</td><td></td></tr></table>
<h2>Is week ki meri jeet (badi ya chhoti)</h2><div class="lines"><div></div></div>
<h2>Therapist ke notes</h2><div class="tbox"></div>
<div class="photo">📷 Is page aur daily log ki photo lo, aur <b>+91 99106 71188</b> par WhatsApp karo</div>''',
  special={
   1: '<h2>Is week: meri recording ki ginti</h2><table class="pt cnt"><tr><th></th><th>Repeat</th><th>Stretch</th><th>Block</th></tr><tr><td>Din 2 (padhna)</td><td></td><td></td><td></td></tr><tr><td>Din 3 (bolna)</td><td></td><td></td><td></td></tr></table><p class="sm">Mujhe tightness kahan lagti hai? ☐ Hoth ☐ Jeebh ki nok ☐ Jeebh ka pichla hissa ☐ Gala ☐ Chhaati</p>',
   2: '<h2>Is week: smooth speech check</h2><p class="sm">Kya main ek paragraph slow smooth speech mein padh sakta/sakti hoon? ☐ Abhi nahi ☐ Kabhi-kabhi ☐ Haan · Kya “aam” bina jhatke ke halke se shuru hota hai? ☐ Abhi nahi ☐ Kabhi-kabhi ☐ Haan</p>',
   3: '<h2>Is week: light touch (0 = bilkul nahi, 10 = bahut zor)</h2><table class="pt cnt"><tr><th></th><th>P / B</th><th>T / D</th><th>K / G</th></tr><tr><td>Mera usual pressure</td><td></td><td></td><td></td></tr><tr><td>Ab, practice ke baad</td><td></td><td></td><td></td></tr></table>',
   4: '<h2>Is week: meri speed</h2><p class="sm">Kaunsa speed step pahuncha: ☐ 1 ☐ 2 ☐ 3 · Real baatcheet mein pauses: ☐ Abhi nahi ☐ Kabhi-kabhi ☐ Aksar</p>',
   5: '<h2>Is week: sound map</h2><p class="sm">Map par words: ____ · Red ____ · Amber ____ · Green ____ · Kisi real insaan ko naam bataya? ☐ Haan ☐ Abhi nahi</p>',
   6: '<h2>Is week: blocks</h2><p class="sm">Kitni baar dheere nikla: ____ · Kitni baar ruk kar dobara bola: ____ · Kitni baar zyada zor lagaya: ____</p>',
   7: '<h2>Is week: darr ka saamna</h2><p class="sm">Jaan-boojhkar easy stammer: ____ · Darr ki seedhi ka step: ____ / 8 · Kitni baar khud ko word badalte pakda: ____</p>',
   8: '<h2>Is week: thought check</h2><table class="pt sit"><tr><td>Worried soch</td><td></td></tr><tr><td>Pehle kitna yakeen (0–10)</td><td></td></tr><tr><td>Balanced soch</td><td></td></tr><tr><td>Baad mein kitna yakeen (0–10)</td><td></td></tr></table>',
   9: '<h2>Is week: calls</h2><p class="sm">Kitni calls ki: ____ · Kitni calls apne naam se uthayi: ____ · Kitne voice notes bheje: ____ · Sabse mushkil call: ______________</p>',
   10: '<h2>Is week: interviews</h2><p class="sm">“Tell me about yourself” smooth? ☐ Abhi nahi ☐ Zyadatar ☐ Haan · Kitne mock interviews: ____ · Record karke therapist ko bheja? ☐ Haan ☐ Nahi</p>',
   11: '<h2>Is week: groups</h2><p class="sm">Group mein kitni baar bola: ____ · Kaunsi entry line use ki: ______________ · 2 minute ki talk kitne logon ke saamne: ____</p>',
   12: '<h2>Is week: routine</h2><p class="sm">10 minute routine kitne din: ____ / 7 · Setback plan likha? ☐ Haan ☐ Abhi nahi · Pehli follow-up call book ki? ☐ Haan ☐ Abhi nahi</p>'},
  call="Call %%i%%",
  end='''<div class="kicker">Week 12 ke baad</div><h1>Agle 6 mahine ka mera plan</h1>
<h2>Mera 10 minute ka daily routine</h2><table class="pt sit"><tr><td>Din ka time</td><td></td></tr><tr><td>2 min: practice speed par smooth speech</td><td></td></tr>
<tr><td>3 min: light touch words</td><td></td></tr><tr><td>3 min: pauses ke saath padhna</td><td></td></tr><tr><td>2 min: aaj ka challenge</td><td></td></tr></table>
<h2>Mera setback plan</h2><table class="pt sit"><tr><td>Setback ke signs</td><td></td></tr><tr><td>3 din main kya karunga/karungi</td><td></td></tr><tr><td>Kise bataunga/bataungi</td><td></td></tr></table>
<h2>Meri follow-up calls (6 mahine mein 3–4, sirf doubts)</h2>
<table class="pt"><tr><th></th><th>Date</th><th>Mere sawaal</th><th>Aage kya try karunga/karungi</th></tr>%%ROWS%%</table>'''),
)
