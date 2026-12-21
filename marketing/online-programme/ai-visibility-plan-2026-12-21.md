# Getting Vocalzz recommended by AI assistants for ONLINE therapy (21 Dec 2026)

Scope: online therapy only (stammering first, then voice and clear speech), India and Indian families abroad.
Goal: when someone asks ChatGPT, Gemini, Claude, Perplexity or Copilot "best online stammering therapy in India" or
"Hindi-speaking speech therapist online", Vocalzz is one of the names suggested.

Honest expectation: nobody can guarantee a top spot. AI answers change from run to run, and results build over
2–6 months. What we can control is (1) being findable, (2) being the clearest answer, and (3) being mentioned by
sites the assistants trust.

## 1. How the assistants pick names
| Assistant | Main source it searches | What that means for us |
|---|---|---|
| ChatGPT (search) | Bing index + OpenAI's own crawler (OAI-SearchBot) | Must be in **Bing**; AI crawlers must not be blocked |
| Gemini / Google AI Overviews | Google index + Google Business Profile / Maps | Search Console, Business Profile, YouTube |
| Claude | Web search partner index (reportedly Brave) | Plain, crawlable pages |
| Perplexity | Its own crawler + web index; quotes pages directly | Clear pages it can quote word for word |
| Copilot | Bing | Same as ChatGPT |

All of them lean heavily on **third-party pages** (directories like Practo / Apollo 24|7 / Lybrate / DocGenie,
"best of" lists, Reddit / Quora, news articles, YouTube) more than on our own website, and on **consistent facts**
(same name, credentials, prices, address everywhere) and **reviews**.

## 2. Where we stand today (audit 21 Dec)
- ❌ **No public online-therapy page.** The online pages (vocalzz.com/online-edf6b2/…) are hidden on purpose
  (noindex, not linked). The main site mentions online therapy only in one FAQ line on the home and
  stammering pages. An assistant has nothing to recommend for "online stammering therapy".
- ✅ Checked live 21 Dec: vocalzz.com/robots.txt allows all crawlers, Cloudflare adds no AI-bot blocks, and
  requests as OAI-SearchBot, GPTBot, PerplexityBot, Claude-SearchBot, ClaudeBot and Bingbot all get the page (200).
- ❓ Bing Webmaster Tools: planned in the SEO plan (Nov), not confirmed done. Without Bing, ChatGPT and Copilot
  barely see us.
- ⚠️ Structured data: MedicalClinic + FAQ exist, but no Person data for Dr. Tanu (RCI, BASLP, 10+ yrs,
  Hindi/English) and nothing saying sessions are available online across India.
- ❌ No listing on the online-consult directories that the assistants quote for this topic (Apollo 24|7,
  Lybrate, DocGenie, Practo online consult).
- Competitor example: **Neurova** already has pages like "online speech therapy for NRI families abroad",
  "online vs in-person speech therapy" and "stammering therapy India" with prices (₹800 / 45 min),
  RCI wording and Hindi sessions. These pages show up in exactly the searches we want. Others that show up:
  Stamurai, 1SpecialPlace, Apollo 24|7, Lybrate, Practo.

## 3. Plan

### Phase 0: make sure the assistants can see us (this week, free, ~1 hour of owner time)
1. ✅ AI crawlers are not blocked (checked 21 Dec). Keep it that way: don't switch on Cloudflare "Block AI bots".
2. Bing Webmaster Tools: sign in → import from Google Search Console → submit sitemap. Turn on IndexNow
   (Cloudflare has a one-click "Crawler Hints" switch) so new pages reach Bing fast.
3. Add `llms.txt` (a short plain-text summary of who we are and our key pages). Cheap; benefit unproven.

### Phase 1: publish real, findable online pages (2–3 weeks)
Owner decision needed: on 14 Dec the owner wanted the online pages as a separate mini-site with no links to the
main site. That is fine for **ads**, but for AI visibility the online pages need to be **indexable and linked from
the main site** (the main site's reputation and Google reviews are what make the new pages trusted).
Suggested: keep the fancy mini-site for ads, and publish plain, fast, indexable pages on the main site:
- `/online-therapy/` (hub: what we offer online, who it suits, how a session works, languages, prices)
- `/online-stammering-therapy/` (first; teens and adults, interviews and job confidence)
- `/online-voice-therapy/` and `/online-speech-therapy-clear-sounds/` (later)
- `/online-speech-therapy-in-hindi/` (was: "for Indian families abroad"; renamed 21 Dec, owner wants India-only positioning, see section 5).
  Updated 21 Dec after owner's question: this page can go up with careful wording ("Indian clinic; sessions are
  delivered from India by an RCI-registered therapist; not a substitute for local care where it is needed").
  Don't claim any foreign licence, and don't use a country's protected job title ("Dubai speech therapist",
  UK "speech and language therapist" for UK clients). Before **paid ads aimed at a foreign country**, get a one-time
  legal check for that country. US and UAE are the strictest; Australia is lighter (speech pathology isn't
  government-registered there). Add a client consent / terms line: "services delivered from India, Indian law".

Write every page so an assistant can lift a sentence and quote it:
- First 2 lines answer the question directly ("Vocalzz offers online stammering therapy for teens and adults across
  India, in Hindi and English, led by Dr. Tanu Garg, RCI-registered speech-language therapist with 10+ years'
  experience.")
- Plain facts: programme = 15 one-to-one 30-min sessions in 3 months, price ₹15,000 (₹12,500 paid upfront),
  practice handbook (PDF), up to 4 follow-up calls in 6 months, sessions in Hindi and English,
  evening and weekend slots (owner to confirm).
- "Who it suits / who should see someone in person first", how online sessions work (video call, practice tasks).
- FAQ in the words people type or speak to an assistant: "Can stammering therapy work online?",
  "Is there a Hindi-speaking speech therapist online?", "How much does online speech therapy cost in India?",
  "How many sessions do adults need?" (answer: every person is different; no timelines or cures).
- Credentials visible: RCI registration (owner: share the registration number to show it), BASLP, ex-Fortis Noida
  and BL Kapoor, 4.9★ from 130 Google reviews; approved review quotes only.
- Structured data: Person (Dr. Tanu: credentials, languages), Service with "available online, India",
  FAQPage, links to Google profile, Instagram, LinkedIn, YouTube.
- WhatsApp call to action (wa.me/919910671188), call as second option.
- Links from the home page, the stammering page and the adults page; add to the sitemap.

### Phase 2: become a recognised name outside our own site (month 1–3)
1. **Directories with online consult** (the assistants quote these): Practo (enable online consultation),
   Apollo 24|7, Lybrate, DocGenie, JustDial. Same name ("Vocalzz Speech & Audio"), same credentials, same
   phone everywhere. Check each one's fees/commission before signing up.
2. **YouTube channel** (Gemini and AI Overviews cite YouTube a lot): reuse the Hinglish reels plus 3–4 longer
   videos by Dr. Tanu: "Does online stammering therapy work?", "5 techniques adults can practise",
   "Interview tips if you stammer". Clear titles and descriptions, link to the online page.
3. **Google Business Profile**: add the service "Online stammering therapy" / "Online speech therapy" and the
   "Online appointments" attribute; one Google post a month about online sessions.
4. **Community answers** (honest, signed as Dr. Tanu, no hard selling, no diagnosing): Quora (Hindi + English
   stammering questions), Reddit r/Stutter and r/india, The Indian Stammering Association (TISA) community.
   Assistants quote these threads.
5. **Get onto "best of" lists and articles**: pitch Dr. Tanu as an expert to Indian health / lifestyle sites
   and local papers (stammering awareness, voice care for teachers), and ask writers of "best online speech
   therapy India" lists to consider Vocalzz. No paid "top 10" placements that are presented as independent.
6. **Reviews that mention online**: after a good online programme, ask the client for a Google review in their
   own words (we must not script reviews). Reviews that mention "online" help the assistants connect us to it.
7. **LinkedIn profile for Dr. Tanu** (adult and professional audience; LinkedIn is often cited).

### Phase 3: measure every month (20 min, with Claude)
- A fixed list of ~15 prompts run in ChatGPT, Gemini, Claude, Perplexity and Copilot (logged out where possible).
  Mix English, Hindi and Hinglish, India and "I live in Dubai", e.g.:
  "best online stammering therapy in India", "Hindi speaking speech therapist online",
  "online speech therapy for adults who stammer India price", "हकलाने का इलाज ऑनलाइन",
  "speech therapist online for my child, we live in Dubai, Hindi speaking".
  Log: Vocalzz mentioned yes/no, position, and which source the assistant cited. Baseline = January 2027.
- Website: count visits from chatgpt.com, perplexity.ai, gemini.google.com, copilot (Clarity / GA4 referrers).
- Every new online enquiry: ask "How did you find us?" and add "ChatGPT / AI app" as an option in the booking app.

## 4. Owner decisions / inputs needed
1. OK to publish indexable online-therapy pages on the main site (linked), while the mini-site stays for ads?
2. Dr. Tanu's RCI registration number (to show on pages and directories).
3. Confirm prices to publish (₹15,000 / ₹12,500; the ₹11,500 offer ends 5 Jan) and session timings.
4. Bing Webmaster Tools step (Phase 0): owner logs in; Claude guides step by step.
5. Which directories to join (fees vary).
6. Abroad page: OK with careful wording; foreign paid ads only after a one-time legal check per country.

## Rules that still apply
Never promise cures or timelines ("every person is different"); no diagnosing in Quora / Reddit answers or DMs;
no hearing / audiology push; no fake or scripted reviews; WhatsApp call to action on everything.

## 5. Overseas clients: India-first positioning, no foreign targeting (owner, 21 Dec)
Owner rule: no paid ads in other countries, never market as a Dubai / US / UK / Australia therapist. Vocalzz is an
Indian clinic; overseas people who look for an Indian or Hindi-speaking therapist find us and choose to come to us.

How (all "pull", nothing aimed at a country):
- Words people abroad actually use: "Indian speech therapist online", "Hindi speaking speech therapist",
  "speech therapy in Hindi online", "online stammering therapy India", "हकलाने का इलाज ऑनलाइन",
  "bilingual child Hindi English speech delay", "RCI registered speech therapist online".
  Put these in page titles, headings and FAQ. No country names in titles, headings, URLs or ads.
- One line is enough for overseas visitors: "Families living outside India also join our online sessions;
  sessions are run from our clinic in Noida, India, in IST." Slots: "early morning and late evening IST".
- Structured data: areaServed India, available online; address Noida. No foreign areaServed.
- Channels that reach Indians everywhere without targeting: Hinglish YouTube and Instagram reels, Quora / Reddit
  answers where people ask, Indian directories (Practo, Apollo 24|7, Lybrate), Google Business Profile.
- Google / Meta ads (if any for online): location = India, "Presence" only, so ads never show abroad.

Paperwork that makes it an Indian service:
- Price and invoice in INR from the Indian company (overseas card / UPI-international / Razorpay international);
  CA to advise on GST export of services (LUT) and foreign receipts.
- Online consent and terms (client ticks before the first session): service delivered from India by an
  RCI-registered therapist; governed by Indian law, courts at Noida / Gautam Buddh Nagar; client chose an Indian
  provider and is responsible for checking whether local care is needed; not for emergencies; we may advise local
  in-person care if online does not suit. Claude to draft; a lawyer to glance over once.
- Honest limit: terms and positioning lower the risk a lot, but cannot fully override another country's law.
  Not soliciting in that country is the main protection.

### Paid search ads shown abroad? (owner question, 21 Dec)
- Technically possible: Google lets us show ads in any country on India-flavoured keywords ("Indian speech
  therapist online", "Hindi speech therapist"). But choosing a foreign location IS advertising in that country;
  the keyword or the "from India" wording doesn't change that.
- UAE: health ads need regulator approval and patients there need UAE-licensed care (uae-online-therapy-roadmap.md)
  → no direct ads; partner-clinic model only. US: strictest licensing, highest click prices → skip.
  Australia: lighter licensing, but Google may ask telehealth advertisers there for LegitScript certification (check).
- Recommendation: not now. Order: (1) organic / AI pages, (2) India-only ads (Presence) incl. a line for
  "family abroad", plus ads aimed at relatives IN India ("grandchild abroad? online sessions in Hindi"),
  (3) only if overseas enquiries arrive on their own: one country, lawyer check first, separate ₹300/day test
  campaign with a stop rule (owner rule: test before changing; never touch the main campaign).

### Pricing for clients outside India (owner question, 21 Dec) — PROPOSAL, owner to decide
- Keep prices VISIBLE (assistants quote prices; hidden prices lose careful buyers and bring time-wasting chats).
- Two openly listed plans, chosen by where the client LIVES / pays from (not nationality):
  India plan ₹15,000 (₹12,500 upfront) · International plan ~₹27,000–30,000 for the same 15 sessions,
  shown as ₹ with an approximate $ / AED figure. Still far below private therapy prices abroad.
- Call it "International plan", not "NRI price"; justify with real extras: early-morning / late-night IST
  slots, flexible rescheduling across time zones, WhatsApp support, international payment fees covered.
- Test: first ~10 overseas enquiries at the international price; if most drop at the price, lower it.
- CA to confirm GST on overseas clients (export of services / LUT) and foreign receipts.
