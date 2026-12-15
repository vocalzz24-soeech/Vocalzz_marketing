# Online programme: running plan (session "Vocals Online Therapy", started 14 Dec 2026)

Scope rule for this discussion: online therapy only; anything else is flagged first.

## Campaign start (owner chose Option A, 14 Dec)
- ₹200/day, all India, stammering only at first, ads evenings (~6–11 pm) + weekends, strongest keywords only.
- Later (Option B, only after A brings real enquiries): ₹300–400/day, add voice + misarticulation.
- Existing paused setup: campaign "Search - Online Stammering Adults (India)" 24598744798; page /online-stammering-therapy/ (not live, prices outdated).
- Target people: 15–30, interview / job confidence (Google age targeting starts at 18; check health-ad limits).

## Point 1: pricing ✅
- 15 sessions × 30 min, to be used within 3 months.
- Regular ₹15,000 · paid upfront ₹12,500 · Christmas/New Year offer ₹11,500 (upfront), 20 Dec 2026 – 5 Jan 2027, for anyone who pays by 5 Jan (Claude's suggestion, owner may change).
- Replaces 3 Dec prices (₹13,500 / ₹12,000).

## Point 2: programme contents ✅
- 15 one-to-one online sessions.
- Practice handbook: PDF only (no paperback), shared week by week.
- After the 15 sessions: 3–4 follow-up calls, doubt-solving only (nothing new), 20–25 min, max once a month, for 6 months. Ad wording: "up to 4 follow-up calls in 6 months".

## Point 3: handbook (in progress)
- One master PDF, three blocks: A Stammering, B Voice, C Clear Sounds (misarticulation); pages can be pulled out per block.
- Diagrams only (tongue/mouth side views, breathing, voice box): no photos, no faces.
- English with Hindi practice words (default; owner to confirm).
- Every topic: issue → what you want to say → what happens → what should happen → how to do it → how it feels → time/repeats → practice ladder → tracker.
- Sample (8 pages) built 14 Dec: handbook/handbook-sample.pdf (build_handbook.py). Dr. Tanu must check all content before clients get it.

### Handbook decisions (owner, 14 Dec) — FULL BOOK = OPEN ITEM, do NOT build until owner says
- Full book for all 3 blocks (Stammering, Voice, Clear Sounds), in 3 language editions: English, Hindi (Devanagari), Hinglish. Client gets the edition they prefer.
- "Spoon-feeding" style: very simple words, big clear pictures, one picture per step.
- Blue & white theme; Vocalzz logo + watermark on every page (plus "Licensed to: ____" line to discourage sharing).
- Sample 2 built 14 Dec: handbook/handbook-sample-2.pdf (build_sample2.py), topic "The S sound" in all 3 languages. Waiting for owner to finalise the sample.

## Point 4: landing page ✅ agreed — OPEN ITEM, build later (owner, 14 Dec: "I like it, put it as an open item")
- Audience 15–30, tech-savvy, careful buyers → interactive, "futuristic" pages; mobile first; must stay fast.
- Preview 1: website/drafts/online-programme-preview.html (self-check → WhatsApp, tongue explorer, interview timer, timeline, prices).
- Owner loved the tongue explorer; asked for more advanced + moving blocks → Preview 2: website/drafts/online-programme-preview-2.html
  (3D floating tiles, animated bento blocks, voice box explorer, live pitch meter on-device, pacing coach, fear ladder → WhatsApp).
- Separate pages per problem (stammering first). Not live; nothing published.

## Point 5: campaign details discussed (14 Dec) — NOT final, decide later
- Time windows: owner idea = night only 12–5 am (avoid bidding wars). Claude suggested testing two windows in one campaign
  (evening 6 pm–12 am + weekend daytime vs night 12–5 am), compare hour report after 2 weeks; WhatsApp away message at night, reply first thing in the morning.
- Budget: ₹100–300/day range from owner; Claude suggests ₹200 start.
- Target: owner needs only 5–6 converted clients/month. Estimate: ₹200/day can do it only if page + follow-up convert well, else ~₹400–500/day.
  Suggested cost-per-client ceiling ₹3,000 (Claude's suggestion, owner to set). Log in booking app which clients came from the online campaign.
  Capacity check: 5–6 new/month builds to ~15–18 active clients by month 3 vs ~10/week capacity (3 Dec) → more therapist hours or lower target.
- Locations: DECIDE LATER (owner). Suggested Group 1 Hindi-belt states + Group 2 Pune/Mumbai/Hyderabad; skip Bangalore (owner), Chennai, Kerala, Bengal, Odisha, NE.
  Exam-hub/UPSC focus DROPPED (owner: aspirants usually can't pay). Focus = working professionals + job-seekers in private jobs. Possible later: part-payment option (owner decision).
- Location option: "Presence" only.

## Feature lab (14 Dec)
- Live private page (claude.ai artifact) "Online pages feature lab": https://claude.ai/artifact/1b8Gd2yXov3NdXhF3B169V
  15 feature tabs + "My decisions". Owner marks Keep/Change/Remove, colour, notes → saved in the artifact's db (collection "reviews"; Claude reads with db_list).
- Source: marketing/online-programme/feature-lab/index.html
- Owner goal: online pages = separate mini-site; NO links to the old static website (logo → Lab hub); keep own privacy/terms/contact pages in the new style.

## Online pages preview (14 Dec) — LIVE on a hidden address
- vocalzz.com/online-edf6b2/stammering/ · /voice/ · /clear-speech/ (noindex, not linked anywhere, no links to the old site)
- Topic switch + language switch (EN / हिंदी / Hinglish); ad links can set the language with ?lang=hi or ?lang=hl
- Build: `python3 website/drafts/build_online_pages.py` (text in website/drafts/online_pages_content.py; tools come from the feature lab)
- Owner rule: when the owner says "commit", rebuild with base "online" (`python3 website/drafts/build_online_pages.py online`), giving vocalzz.com/online/stammering/ etc., then merge to the live branch.
- Before real ads: add conversion tracking, own Privacy/Terms page in the new style, translate the text inside the tools.

## Stammering books, English edition (15 Dec 2026) — DRAFT, Dr. Tanu to check
- Handbook: handbook/books/stammering-en-handbook.pdf (68 pages, A4). 12 weeks, 24 activities, each 2 pages (understand it + do it).
- Practice Book: handbook/books/stammering-en-practice-book.pdf (31 pages, printable). Starting point, lists, fear ladder, daily log + weekly check per week, before vs after, 6-month plan.
- Build: `NODE_PATH=$(npm root -g) python3 marketing/online-programme/handbook/build_stam_en.py` (text in stam_en_content.py, drawings in book_art.py).
- Still to do: Dr. Tanu review; Hindi and Hinglish editions; Voice and Clear Sounds books; personalised name per client; split into weekly PDFs for sharing.
- v2 (15 Dec, research-updated): stammering-en-handbook-v2.pdf (70 pages) and stammering-en-practice-book-v2.pdf. Smooth speech (speech restructuring) is now the core method; breathing only a calming aid; block tools and voluntary stammering labelled with their evidence; facts sourced; References page. Change log: handbook/changes-v2.html (artifact "Stammering handbook v2 changes"). v1 PDFs kept for comparison.

## Stammering books v2: Hindi and Hinglish (15 Dec 2026)
- Built: books/stammering-hi-handbook-v2.pdf (70 pages), stammering-hi-practice-book-v2.pdf (31),
  stammering-hl-handbook-v2.pdf (70), stammering-hl-practice-book-v2.pdf (31). Same method and pages as English v2.
- Hindi uses Hindi practice words (दस, टीम, पानी, बस, काम, गंगा…); English interview lines kept where Indian interviews use English.
  Hinglish mixes Roman Hindi with English interview lines.
- Builder: build_stam.py [en hi hl]; text in stam_ui.py (front pages, Practice Book) and stam_{en,hi,hl}_content.py (weeks).
- Before any client gets them: a fluent Hindi reader proofreads Hindi; Dr. Tanu checks all three.

## File library (15 Dec 2026)
- Private page: https://claude.ai/artifact/2k91XB77n39xe1688jGaeY (source: marketing/online-programme/file-library/index.html).
- Upload, tag (topic, type, language), filter, download, delete. Holds PDFs, images, video, CSV/text up to 32 MB; not Word/Excel.
- Pre-loaded: 6 stammering v2 books (EN/HI/HL) + 9 free samples.
- 15 Dec: hidden file page on the website: vocalzz.com/files-e54a6e/ (noindex, not linked). Files in website/public/files-e54a6e/docs,
  list in files.json. To add a file: copy it into docs/ and add one entry to files.json, then deploy.
- 15 Dec: file page now has "Weekly pack for a client" (pick language + weeks → one PDF of Handbook + Practice Book pages)
  and "Choose pages" per book (tick weeks/activities or type page numbers). Trimming runs in the browser (pdf-lib, loaded only on click).
  Page map: files-e54a6e/maps.json (same layout for EN/HI/HL). Rebuild maps.json if the books' page order changes.

## Voice and Clear Sounds books (15 Dec 2026)
- Research round done for both (voice: ENT-first, voice care + SOVT/resonant voice, puberphonia pitch work; clear sounds: ear training, sound-by-sound practice, no non-speech tongue exercises, accent is not a disorder).
- Built v1 Handbook (70 pages) + Practice Book (31 pages) for Voice and Clear Sounds, each in English, Hindi and Hinglish (12 PDFs).
- Published on the hidden files page vocalzz.com/files-e54a6e/ with weekly-pack and page-picking support.
- Before any client gets them: Dr. Tanu checks content; a native Hindi reader proofreads the Hindi books.

## Owner decisions on the judge's verdict (15 Dec 2026)
- ACCEPTED: judge plan (marketing/online-programme/debate-verdict-2026-12-15.md): ₹200/day, month-1 cap ₹6,000, expect ~2–3 clients in month 1 (estimate), stop/scale rules as written.
- Offer ₹11,500 runs 20 Dec – 5 Jan; owner may extend.
- Next experiment after launch = Hindi-belt states. Night 12–5 am window: NOT to be tested (owner: "not the timing for sure").
- Launch gates still to meet: page prices fixed + Hindi switch, privacy/terms, tracking, Noida campaign untouched; no payments before Dr. Tanu's handbook review.
