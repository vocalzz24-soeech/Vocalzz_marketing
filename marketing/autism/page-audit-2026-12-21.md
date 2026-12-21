# Page audit: complete pages + autism page (21 Dec 2026)

Scope: the 9 preview pages built this session (website/drafts/complete_pages.py; preview https://claude.ai/artifact/NqjKDrJP4m4SaLUaXTSdm3) and the 10 live pages whose fee line changed (1 line each: "Therapy starting from ₹633 per session"; nothing else changed).

## Checks run
- Automated: title/description/H1, one H1 per page, heading order, duplicate ids, jump-menu anchors, image alt text, internal links, WhatsApp/phone numbers, schema validity, unique-vs-shared text, banned words (behaviour therapist, ABA claims, hearing ads, physio, Parkinson's, cure/guarantee, ₹9,500, ₹600).
- Browser (390 px phone): first screen, call-back form opens, late-talker quiz works, all images load, no script errors.
- Lighthouse (mobile, simulated slow phone), live-mode build: SEO 100, Accessibility 96, Performance 96–98, LCP 2.5–2.7 s, CLS 0. Page weight ~0.5–0.6 MB.
- Ad ↔ page match against the v3 ads and the 19 Dec keyword relevance check.

## Fixed in the preview (21 Dec)
| # | Issue | Fix |
|---|---|---|
| 1 | Autism page repeated the speech-page parent guide word for word (~900 words duplicate between 2 pages) | Autism page now has its own sections: speech therapy for autism, occupational therapy for autism (sensory integration), special education for autism, early intervention + 3 different home tips, "autism therapy centre near you"; links to the speech-page guide |
| 2 | Autism page missed its Keyword Planner terms (0× "speech therapy for autism", "occupational therapy for autism", "early intervention", "autism therapy centre") | All now in headings/text; title shortened to 60 chars; description 158 |
| 3 | Speech page: "speech therapy centre" (QS 2 keyword) 0×, "child speech therapist" 0×, "speech therapist" 2× | New short section "A speech therapy centre near you" |
| 4 | Late-talker page: "late talker" 0× in the text | New section "Is my child a late talker?" |
| 5 | Stammering page: "stuttering" only in H1 | New section "Stammering, stuttering or हकलाना?" |
| 6 | OT H1 changed to "Occupational Therapy" (live is "Occupational Therapist", keyword "occupational therapist near me" QS 1) | Restored "Occupational Therapist in Noida, Sector 137"; voice and special-education H1s back to live wording (match titles) |
| 7 | Adults page lost the live "Prefer not to talk on the phone? … WhatsApp" note (Clarity fix, 10 Dec) | Restored |
| 8 | Adult pages showed a parent's quote about their child (Lalit) | Adults/voice: Anjali + Murtaza only |
| 9 | Same review quotes shown twice on a page (hero + reviews section) | Reviews section shows only quotes not already in the hero |
| 10 | Thin unique text on adults, voice, OT, special education (24–35% unique) | Each got its own section: adult speech therapist + family tips after a stroke; voice therapist + voice care tips (ENT if hoarse 2–3 weeks); OT home activities; special educator + signs a child may need learning support. Unique text now 30–61% |
| 11 | BreadcrumbList schema left in while the visible trail was removed (structured data should match what people see) | Removed on these pages |
| 12 | No link-preview image (WhatsApp/Facebook shares show no picture) | og:image = clinic photo |
| 13 | Clinic schema had no hours/email/links | Added opening hours Mon–Sat 10–8, email, image, Instagram + Google Maps links |

## Still open — owner decisions
1. Dr. Tanu appears twice on 8 pages: "Meet Dr. Tanu Garg" (page-specific text) and her card in the team section. Suggest: keep one (merge the page text into the team card).
2. Top of page repeats trust points: hero chips (4.9★, RCI, Sector 137, Hindi & English, CCTV) and then the 8-box trust strip. Suggest: drop the hero chips on these pages.
3. Pages are long on a phone (12–16k px, ~15–19 screens). Jump menu helps; check Clarity scroll depth during the test.
4. Titles 79–88 characters and several descriptions 165–182 (Google shows ~60 / ~155). Keyword is first, so impact is small; shorten when going live.
5. White WhatsApp text on the coral button is below the contrast guideline (same on live pages today). Suggest a slightly darker coral.
6. White review panel sits on the dark blue hero of the adults, voice and stammering pages (same as the live stammering page).
7. Health pages (Google "YMYL"): add "Reviewed by Dr. Tanu Garg, BASLP, RCI registered · Updated <month>" on every page, only after she actually reviews the text.
8. Live site still says "behaviour therapist" (home, OT, footer, /behavioral-therapy/ incl. ABA FAQ).
9. Google ads still say "Therapy From ₹600 Per Session" (7 paused v3 ads; possibly price/callout assets) while pages say ₹633.

## Go-live checklist for /autism-therapy/ (new page)
- Dr. Tanu signs off the clinical text (signs list, diagnosis line, ABA answer, home tips, OT/special-ed tips).
- Add to header/footer menu, /services/ page and sitemap.xml (not there now).
- Change the old redirect /best-speech-therapy-for-autism-in-noida/ → /autism-therapy/ (today it goes to /speech-language-therapy/).
- Remove the preview banner/noindex (build with preview=False), then request indexing in Search Console.
- The 8 other complete pages go live as the old-vs-new page test after the map card test ends (10 Jan); links to /autism-therapy/ must not go live before the autism page does.

## 21 Dec, later: decisions page for the 9 points
- Decisions page (before/after previews, Approve / Not now / Discuss, Copy answers): https://claude.ai/artifact/RJJxHbSmAKsTpJuhoE3AmD
- Builder switches added to website/drafts/complete_pages.py: `OPT` (merge_tanu, no_hero_chips, swipe_gallery, short_titles, dark_wa, reviewed_by), all OFF until the owner approves. `SHORT` holds the shorter titles/descriptions.
- **Correction (Windsor, last 7 days):** "Therapy From ₹600 Per Session" is in RUNNING ads, not only paused ones: the v3 ads in Child Speech, Late Talkers, Stammering, Adults, OT, Brand (and Greater Noida, ad group paused), in both test campaigns, ~420 impressions. The same ads have the description "... Sessions from ₹600." Account price asset also says ₹600 (2 items).
- **Also found:** 4 older running ads (Child Speech 832441924541, 832857973120; OT 832310643486, 832803822231) have the description "Speech, OT, behaviour support & special education under one roof. WhatsApp us 7 days." (~440 impressions in 7 days). Proposed: "Speech, OT & special education under one roof. WhatsApp us 7 days a week."
- **Also found:** live /about/ and /services/ (the two ad sitelink pages) and the menu/footer of every page still say "behavioural therapy". The Brand ad lands on the home page.
