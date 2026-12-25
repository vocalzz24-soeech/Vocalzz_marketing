# Google Ads change log and decision rules (started 7 Dec 2026, owner request)

## Rules (owner, 7 Dec: "stick to one decision, based on facts")
1. One change at a time; never undo a change before its review date.
2. Every change has: reason (fact), what we expect, the metric, and a review date (min. 4–5 days).
3. Withdrawn: suggestion to lower CPC cap ₹60 → ₹40 (7 Dec) — contradicted the 29 Nov decision without new evidence.

## Log
| Date | Change | Why (fact) | Expected | Metric | Review |
|---|---|---|---|---|---|
| 29 Nov | CPC ceiling → ₹60 | Rank-lost impression share 55–72% (27–29 Nov) | Higher position, more share | Impression share, rank-lost IS, abs-top | Done 7 Dec: our IS 24%→38%, rank-lost IS ~40% avg (13–58%), abs-top 24%→27%; CPC ₹17.6→₹22.2. Worked as intended → KEEP |
| 7 Dec | 7 new ads "v3 fees+trust" (₹399, from ₹600/session, Dr. Tanu, 4.9★ 130) enabled alongside old ads | Lead rate fell to 2.9%; competitor ₹100 hook; parents search fees | Higher CTR and lead rate | CTR, click→lead, cost/lead | 11 Dec |
| 7 Dec ~7:30 pm | Daily budget ₹400 → ₹600 | Budget spent by ~5 pm on 7 Dec; leads peak 5–9 pm | Ads run through the evening | Spend by 9 pm < ₹600; evening clicks; cost/lead | 11 Dec (keep if cost/lead ≤ ~₹500) |
| 7 Dec | Brand ad group "Brand - Vocalzz" ENABLED (6 keywords + 1 ad) | Sunshine ads above us on search "vocalzz" | Own name searches land on us; low CPC | Brand impressions, CPC, leads | 11 Dec |

## Daily check 9 Dec (Windsor, cached)
- Campaign: 257 impr, 35 clicks, ₹782 (budget ₹600; Google may spend up to 2× on a day), CTR 13.6%, CPC ₹22.3, Google conversions 0.375 (WhatsApp click, Greater Noida).
- Impression share 47%; lost to budget 1.5%; lost to RANK 51.5% (8 Dec: 52%). Budget no longer the limit, ad rank is.
- Clicks: 20 headline + 3 sitelink = 23 to website; 11 listing card; 1 directions.
- Ad groups: Greater Noida 17 clicks ₹358; Late Talkers 8 ₹195; Child Speech 6 ₹131; Adults 2; Home 1; OT 1; Stammering 0; Brand no impressions.
- v3 vs old (8–9 Dec): v3 124 impr / 14 clicks (11.3%) / ₹316 / 0.375 conv; old 328 / 43 (13.1%) / ₹900 / 1.625 conv. Day-1 v3 lead (27.5% vs 13.9%) did not hold. Decide on 11 Dec.

## 10 Dec: why ~52% of searches are lost to ad rank (facts, 8–9 Dec keyword data)
- Landing page experience BELOW AVERAGE on 25 of 26 keywords with a score (only "stammering treatment" = average). Ad relevance mostly above average; expected CTR mostly average.
- Quality scores: 7 (gr noida, adults, stammering) · 5–6 (most) · 4 (speech therapy/therapist near me, voice therapy) · 3 sensory integration · 2 "speech therapy centre" (lost 84%) · 1 "occupational therapist near me" (all three parts below avg).
- Page speed tested locally (mobile, slow 4G, 4× CPU): LCP 0.9–1.4 s, 130–270 KB → speed is NOT the issue (live site not reachable from this workspace).
- Likely cause: page headings don't match searches (H1s "Helping little voices grow", "Little words start with play!", "Speech therapy that fits your family"). Google's landing-page rating is based on history, so it lags 1–2 weeks after changes.
- Proposed (owner to choose): 1) keyword-matching H1 + first line on landing pages; 2) pause QS1–2 keywords; bids NOT raised (avg CPC ₹22 vs ₹60 cap).

## 10 Dec — LANDING PAGE FIX (owner approved: "change the headings of every page… leave Greater Noida out… do the floating buttons")
- Headings now match searches: speech-language-therapy "Speech Therapy in Noida, Sector 137"; child-not-talking "Child Not Talking Yet? Speech Delay Therapy in Noida"; therapy-at-home "Speech Therapy & Occupational Therapy at Home in Noida"; stammering-therapy "Stammering & Stuttering Treatment in Noida"; homepage "Speech, Occupational & Behavioural Therapy in Noida, Sector 137"; OT first line "Looking for an occupational therapist near you in Noida?". Friendly lines moved to the small label.
- Floating buttons: call circle + jump arrow hidden, "Chat with us" → small round WhatsApp icon (sticky header keeps Call + WhatsApp). Staff: footer link or booking app icon.
- Greater Noida page UNCHANGED (heading + old floating buttons, body.keep-floats) = comparison page.
- Keywords NOT paused (owner: leak minimal).
- Baseline (8–9 Dec): landing page below avg on 25/26 keywords; QS speech therapy near me 4 (lost 79%), speech therapy centre 2 (84%), speech therapist noida 5 (33%), occupational therapist near me 1, child not talking –, Greater Noida 5–7.
- Watch: daily rank-lost share + CPC per keyword; QS/landing-page rating from ~3–7 days; Clarity quick-backs. Review vs Greater Noida.

## 10 Dec — "Request a call back" button (owner: "add the request callback button on the website")
- Button under WhatsApp/Call on all service + landing pages EXCEPT Greater Noida (comparison page). Topic pre-picked per page.
- Form: mobile (phone suggests own number), topic, best time. No tick box: consent line above "Call me back" (tap = consent, DPDP clear action; owner wanted no extra click, pre-ticked box not valid consent).
- Saved in booking app → menu "📞 Call-back requests" + green banner on the schedule. Marks "Google ad" if visit came from an ad (gclid / gad_source). Event "callback_request" pushed to dataLayer + Clarity (not yet a Google Ads conversion).
- Phone alert: optional ntfy app (secret NTFY_TOPIC in Cloudflare) — owner to set up.
- Watch: requests per day, from ad vs not; do WhatsApp taps drop (cannibalisation)?
- 11 Dec daily check (10 Dec, Windsor cache): 196 impr / 14 clicks / ₹320 / CPC ₹22.9 / 0 Google-recorded conversions (9 Dec: 257 / 35 / ₹782 / 0.375). Shown 47%, lost to rank 53%, to budget 0%, abs top 12%. v3 3-day (8–10 Dec) 186 impr / 17 clicks (9.1%) / ₹375 / 0.375 conv vs old 462 / 54 (11.7%) / ₹1,162 / 1.625. Flags: OT near me QS1 ₹33 lost 65%; speech therapy centre QS2 ₹26. Block SUGGESTIONS (9–10 Dec paid): homeopathy, folinic acid, grace foundation, rainbow speech (~₹97). No changes made.
- 11 Dec 1 pm (owner: CPC high, ~2 leads in a week): today so far 138 impr / 10 clicks / ₹371 / CPC ₹37 (paid search terms all ~₹37.4), lost to rank 63%, abs top 17%. Week 27 Nov–3 Dec: 145 clicks / ₹2,893 / 11.5 Google leads (₹252/lead, 7.9%); 4–10 Dec: 157 clicks / ₹3,248 / 4 leads (₹812/lead, 2.5%). Drop began 2 Dec. Competitor-name paid clicks: grace foundation, rainbow speech, synaptica. Suggested: block those + homeopathy/folinic acid; max CPC cap ₹60→₹40. No changes made.

## 11 Dec 2026 (evening): CPC ceiling ₹60 → ₹40 (owner approved)
- Why: 11 Dec 31 clicks / ₹1,054 / 1 lead; avg CPC ₹34 (normal ₹20–22), single searches ₹37–44; spend 1.76× the ₹600 budget. Up to 29 Nov at ₹40 cap, CPC was ₹17–20 with good lead rate.
- Done before the old-vs-new pages experiment starts, so both halves share the same setting. Freeze all other changes until 26 Dec.
- Watch: avg CPC (target ~₹20–25), impression share / rank-lost IS (expect slightly lower), absolute-top share, leads.

## 11 Dec 2026, 10:17 pm: A/B experiment "Old vs new pages" set up (owner, in Google Ads UI)
- Trial campaign "Search - Speech Therapy Noida [Old pages]" (campaignId 28149951101785x in URL). 21 ads copied; 12 ads' Final URLs changed by owner via Find & replace to the -a old-design pages (child-not-talking-a ×2, stammering-therapy-a ×3, speech-language-therapy-a ×3, speech-therapy-greater-noida-a ×2, therapy-at-home-a ×2). Verified from owner screenshot: OT, Adults, Brand, Hearing ads unchanged. Edited trial ads "Pending / Under review".
- To schedule: 50% cookie split, 12 → 26 Dec. Freeze all other changes until 26 Dec. Decision rule: more leads per click wins, if Google marks result significant and owner's enquiry log agrees.
- 12 Dec daily check (11 Dec): 288 impr, 31 clicks, ₹1,054, CPC ₹34, 1 lead (Home Therapy); 45% shown, 35% lost to rank, 20% lost to budget; abs-top 17%. v3 ads 8 clicks/₹290/0 leads vs old 23/₹763/1. Suggest blocking 'synaptica…' (₹82) after 26 Dec freeze. ₹40 CPC cap from 11 Dec evening; A/B test starts 12 Dec.

## 12 Dec 2026: negatives added to BOTH test arms (owner approved)
- Campaigns: Search - Speech Therapy Noida (24534307196) + [Old pages] trial (24622515794)
- synaptica (broad), "rainbow speech", "grace foundation", homeopathy (broad), "folinic acid", "how to do speech therapy at home" (phrase). Cost ~Rs230 in prior 2 days, 0 leads.
- 13 Dec daily check: 12 Dec data INCOMPLETE (Windsor cache only to early 12 Dec; free plan, no refresh). Partial: new pages 3 clicks Rs100, old pages 9 clicks Rs229, 0 leads both. 11 Dec final: 31 clicks Rs1,054, 1 WhatsApp + 3 directions. Suggest block 'agra' (speech therapist agra Rs38, old-pages arm).
- 14 Dec daily check: 13 Dec (ads off until ~8 pm funds top-up) ₹392 / 62 impr / 11 clicks / CPC ₹36 / 1 WhatsApp click (new-pages arm) vs 12 Dec ₹329 / 46 / 12 / ₹27 / 0. Arms 13 Dec: new 5 clicks ₹169 1 conv; old 6 clicks ₹223 0. Block suggestion pending: agra.
- 14 Dec experiment snapshot (12–14 Dec, cache): NEW pages 188 impr / 22 clicks / ₹720 / website clicks 13 / leads 2 (WhatsApp 13 Dec, click-to-call 14 Dec); OLD pages 108 impr / 22 clicks / ₹684 / website clicks 8 / leads 0. Too small to decide.
- 14 Dec owner: ~3 real enquiries 13–14 Dec (Google counted 2, both new-pages arm). First recovery after the 13 Dec funds top-up.
- 15 Dec daily check: 14 Dec ₹1,075 / 307 impr / 44 clicks / CPC ₹24 / 1 click-to-call (new arm) + 3 directions; vs 13 Dec ₹392 / 62 / 11 / ₹36 / 1 WhatsApp. Budget-lost 39–48% (both arms spend ~₹600 each). Greater Noida 28 clicks ₹580 0 leads ('best speech therapist in greater noida' 11 clicks ₹225). Funds likely nearly out. Block suggestions: 'learning hub', 'agra'.
- 15 Dec experiment snapshot (12–15 Dec, cache): NEW 246 impr / 35 clicks / ₹946 / website 19 / map 14 / dir 2 / leads 2; OLD 194 / 35 / ₹928 / website 15 / map 15 / dir 5 / leads 0. Greater Noida both arms 37 clicks ₹835 (45% of spend), 0 WhatsApp/call leads.

## 15 Dec 2026: negatives added to BOTH arms (owner approved, exception to test-first: irrelevant searches)
- "learning hub" (PHRASE, competitor name, ₹35 on 14 Dec), agra (BROAD, other city, ₹38 on 12 Dec). Main 24534307196 + trial 24622515794: "Added 2" each.

## 15 Dec 2026 (~4:40 pm): TEMPORARY negative in BOTH arms (owner approved, exception to freeze)
- "best speech therapist in greater noida" (PHRASE) added to main 24534307196 + trial 24622515794. Reason: Dec 1–15 26 clicks, ₹556, 0 WhatsApp/call leads, burst clicks (14 Dec 11 clicks, 17% invalid rate). REVIEW: unblock after Google's invalid-click reply or on 26 Dec, then retest on small budget (it worked in Nov: 8 clicks, 2.1 leads).
- 15 Dec ~6 pm: Dr. Samriddhi removed from website (owner: she has left). Home + About team cards, About schema, team chart image re-cut (Tanu → Minhaj + Tanishk). Same on all page versions; landing pages untouched (she was not on them) → page test unaffected.
- 16 Dec daily check (15 Dec): ₹716, 256 impr, 37 clicks, CPC ₹19 (14 Dec: ₹1,075, 44 clicks, ₹24). Leads: 1 WhatsApp (new pages, Greater Noida). GN 14 clicks ₹208 vs 28/₹580 on 14 Dec (best… blocked 4:40 pm 15 Dec). IS 45% new / 62% old; lost to budget 44% / 37%. Test 12–15 Dec: new 36 clicks ₹1,095, 3 leads vs old 45 clicks ₹1,025, 0. Spend 13–15 Dec ≈ ₹2,183 > the ₹2,000 top-up → check funds. Block suggestion: "bhashan near me" (₹16).

## 16 Dec 2026: owner approved
- Negative "bhashan" (BROAD) added to BOTH Noida campaigns (main 24534307196 + trial 24622515794). Irrelevant public-speaking search; exception to freeze.
- "best speech therapist in greater noida" stays BLOCKED until 26 Dec (Google confirmed abnormal clicks 16 Dec), then retest on small budget.
- Online Stammering campaign 24598744798 (PAUSED, ₹0 spend), ad group 202272604683: added 6 keywords as PAUSED — EXACT speech therapist for stammering, stammering treatment, stammering treatment for adults, stammering therapy, doctor for stammering; PHRASE stammering treatment. Enable at launch (with the 2 existing PHRASE keywords).
- Online Stammering campaign: created ad group "Online Stammering - Hindi" (id 202933956677, PAUSED, max CPC ₹30) with 3 PAUSED keywords: haklane ka ilaj (EXACT + PHRASE), हकलाने का डॉक्टर (EXACT). Owner rule 16 Dec: NOTHING goes live until owner manually reviews every item.
- Online Stammering campaign 24598744798 (still PAUSED, everything paused), 16 Dec:
  - 25 campaign negatives (medicine, dawa, दवा, homeopathic, homeopathy, ayurvedic, patanjali, "home remedies", desi, gharelu, free, quora, hakla, tutlana, child, children, kids, baby, toddler, bacche, bachche, best, vs, sunshine, lissun).
  - Ad schedule (account time zone): Mon–Fri 18:00–23:00; Sat–Sun 09:00–23:00.
  - Languages: en, hi. Budget already ₹200/day (unchanged).
  - Geo: campaign had NO location targeting (would have served everywhere). Set radius targets (city IDs not available): Noida 20 km, Gurgaon 20, Pune 25, Hyderabad 30, Mumbai 30, Ahmedabad 25, Jaipur 20, Indore 20. Owner to set "Presence: people in or regularly in" in UI.
  - 2 RSAs created PAUSED: "Online Stammering EN v1" (id 834872818060, /online-stammering-therapy/) and "Online Stammering HI v1" (id 834872979838, ?lang=hi). Page not live yet (ONLINE_LIVE=False).
  - NOT done (Windsor needs owner approval of the exact change): bidding strategy → manual CPC; English ad group max CPC → ₹30. Hindi ad group already ₹30.
- 17 Dec daily check (16 Dec): ₹574, 230 impr, 51 clicks, CPC ₹11; leads 0 WhatsApp/call (1 directions). Lost to budget 73–74% while spending under budget → funds likely ran out mid-day (estimate). Test 16 Dec: new 20 clicks/₹311/0, old 31/₹264/0. Suggest-only: 'what is …' / 'reasons for …' research searches (₹80, 15 Dec).
- 18 Dec daily check (17 Dec): ₹487, 257 impr, 36 clicks, CPC ₹13.5; leads 1 WhatsApp (old pages). 16 Dec revised: 2 call taps (1 each arm). Lost to rank up to 33–52%, budget 14–21%. Greater Noida (new arm) 17 clicks/₹186/0 leads; 'speech therapist in greater noida west' 10 clicks ₹126 — watch for burst. Test 12–17 Dec (Google count): new 78 clicks/₹1,698/4 leads; old 90/₹1,484/2.
- 19 Dec daily check (18 Dec, cache may be partial): ₹451, 193 impr, 26 clicks, CPC ₹17; 0 leads. New arm only 3 clicks/₹57 vs old 23/₹394. Lost to rank 44–56%. Greater Noida (old arm) 10 clicks ₹178/0. No irrelevant terms. Test 12–18 Dec: new 81 clicks/₹1,755/4 leads; old 113/₹1,878/2.
- 19 Dec progress report: 8–18 Dec spend ₹5,816; 30-day total ₹12,028 (promo ₹20k: ~₹7,970 left by 21 Jan). Test 12–18 Dec: new 91 clicks/₹1,904/5 WhatsApp+call leads; old 116/₹1,825/2. Since 16 Dec most clicks are map-card taps (16 Dec 42/51). Invalid-click credit (~$7) not due until ~13–27 Jan; billing not visible via Windsor.

## 19 Dec 2026: page test status (12–19 Dec, 19 Dec partial; Windsor)
- NEW pages: 625 impr, 91 clicks, ₹1,903; website visits 40 (39 + 1 sitelink), map 50, directions 3; conversions 4 (3 WhatsApp, 1 website call) → 10% of website visits; ₹476 per lead.
- OLD pages: 759 impr, 120 clicks, ₹1,913; website visits 42 (38 + 4 sitelinks), map 78, directions 6; conversions 1 (WhatsApp, 17 Dec) → 2.4%; ₹1,913 per lead.
- Booking app real Google-ad enquiries 13–19 Dec = 4 (13, 14, 15, 17 Dec) — matches Google's daily pattern.
- Not yet conclusive (4 vs 1; could be chance). Odd: new arm only 3 clicks on 18 Dec and 0 on 19 Dec vs old 23 / 4 — check Experiments page.
- Drafts for post-test relevance changes: marketing/drafts/relevance-test-v2-drafts-2026-12.md (not live).

## 19 Dec 2026: FIX (owner approved, broken-link exception): "Read all 130 reviews on Google" link
- Old link search.google.com/local/reviews?placeid=… opened a Google search for the address on phones/tablets (ZaubaCorp results first, profile on the side).
- Now maps.google.com/maps?cid=5557810347074861479 (same link as the "See us on Google Maps" button) on 11 pages: home, speech-language-therapy, child-not-talking, stammering-therapy, speech-therapy-adults, therapy-at-home, occupational-therapy, behavioral-therapy, special-education, voice-therapy, audiology. Old (-a) test pages have no review link → unchanged. Affects NEW-pages arm only (bug fix).
- 19 Dec 2:45 pm follow-up: cid link on owner's tablet still opened a Google SEARCH (reviews popup over address results incl. ZaubaCorp). Root cause of odd results: GBP name 'Vocalzz -speech and audio' — ' -speech' acts as Google's minus (exclude) operator in the search Google builds. Changed all 13 review/'See us on Google Maps' hrefs to google.com/maps/place/?q=place_id:… (opens Google Maps itself). hasMap in schema left as cid. Owner to re-test.
- 19 Dec 2:49 pm: place_id:… link opened Maps app with 'No results found' (format not supported by app). Switched all 13 to Google's official Maps URL format: maps/search/?api=1&query=Vocalzz Speech and Audio Sector 137 Noida&query_place_id=ChIJz71slSnpDDkRpzljahBPIU0 (same format as the working Directions link). Owner to re-test. Map also showed a label 'Vocalzz - Speech and Audio Centre' near Logix Blossom County — check whether it is the main or the Audiology listing.

## 19 Dec 2026 (~3:10 pm): owner approved 3 small contact changes now (exception to the freeze)
- Blog list page (/blog/): new contact box (WhatsApp, Call, Request a call back).
- All 3 blog articles: new box right after the opening lines ("Worried your child isn't talking yet?" / "Worried about your child's speech?" / "Want to work on your stammer with a therapist?") with WhatsApp + Request a call back, Consultation ₹399.
- Greater Noida page, BOTH test arms (new /speech-therapy-greater-noida/ and old -a): Request a call back added (new: hero + end box; old: both button rows + callback.js). Same change in both arms, so the page test stays fair.
- Checked at phone width: call-back form opens on all 5 pages.

## 19 Dec 2026 (~3:30 pm): Greater Noida ad group PAUSED in BOTH arms (owner approved, exception: stop burst waste)
- Main campaign ad group 202199467373 and [Old pages] ad group 203693543038 paused.
- Reason: 16–19 Dec GN = 61 of 126 clicks (48%), ₹745 of ₹1,772, 0 leads; bursts 16 Dec 1–3 pm (21), 17 Dec 5 pm (15), 18 Dec 11 am (6).
- Plan: keep paused until the page test ends (26 Dec); then bring back as a small separate test with a lower click limit. Reverse with enable_ad_group.
- 20 Dec daily check (19 Dec): ₹409, 230 impr, 19 clicks, CPC ₹21.5, 0 conversions (18 Dec: ₹451, 26 clicks, 2 directions). IS 44% (rank-lost 56%, budget-lost 0%). New pages 5 clicks/₹114, old pages 14/₹294, 0 leads both. Greater Noida ₹53 before 3:30 pm pause. No block suggestions (all paid searches relevant).

## 20 Dec 2026: OWNER DECISION — end page test early, keep NEW pages
- Owner: checks show no issue with either design; new pages better (more realistic, colourful) → switch to new pages now (6 days before planned 26 Dec end).
- Data at decision (12–20 Dec): new pages website 40 visits → 3.5–4 taps (~9%); old 43 → 1 (~2%); not statistically conclusive (p≈0.16) but new ahead on every check; old arm 65% map clicks.
- Action: owner ends experiment in Google Ads UI (Experiments → "Old vs new pages" → End experiment; NOT Apply, since the base campaign already = new pages). Trial "[Old pages]" (24622515794) stops; base campaign 24534307196 gets 100% traffic.
- Page-test freeze lifted → next single experiment can start on the main campaign (proposal: map card / location asset on vs off).
- ✅ 20 Dec 2026, 5:10 pm: experiment ENDED by owner (screenshot shows "Complete (Not applied)"). Final Google numbers 12–19 Dec: Control/new pages 82 clicks, ₹1,770.78, 4 conv; Treatment/old pages 113 clicks, ₹1,881.98, 1 conv. NOT applied (correct): main campaign 24534307196 keeps NEW pages and now gets 100% of traffic and the full ₹600/day budget. Trial 24622515794 should show 0 clicks from 21 Dec (check in next daily data). Google summary (20 Dec): both arms lost >38% search impression share to budget.
- 20 Dec 2026, evening: OWNER APPROVED next experiment = MAP CARD TEST on main campaign 24534307196. Custom experiment "Map card test", trial suffix "[No map]": trial gets campaign-level "No location assets" (removes paid map card + Get directions); everything else identical (new pages). 50/50 cookie-based, experiment sync ON, 21 Dec 2026 – 10 Jan 2027 (3 weeks; holidays + low lead volume). Rule set before start: if [No map] gets same or more leads at lower cost per lead → remove map card from main; if fewer leads → keep it. Stop early if total enquiries drop clearly in week 1. Check after 2–3 days that [No map] shows 0 map-card/directions clicks. Owner sets it up in the Google Ads UI (Windsor cannot create experiments). Organic Business Profile on Maps is NOT affected.
- ⚠️ 20 Dec 2026, ~5:35–5:42 pm: map card was accidentally turned OFF on the LIVE main campaign for about 7 minutes. The experiment draft screen's Assets → Location → "No location asset" save went to the base campaign, not the trial. Owner removed it at 5:42 pm ("1 asset removed"); only the account-level Business Profile location asset is left. Lesson: location assets can't be changed inside an experiment draft. New method: schedule the experiment first (start 21 Dec), then set "No location asset" from the normal Assets page on the campaign named "[No map]".
- ✅ 20 Dec 2026, 5:46 pm: MAP CARD TEST CREATED and set up correctly (owner screenshots). Schedule: 21 Dec 2026 – 10 Jan 2027, 50/50 cookie-based, success metric Conversions, auto-apply OFF, sync ON. Assets → Location now shows "Turned off at campaign level → Search - Speech Therapy Noida [No map]" plus the account-level Business Profile asset (main campaign keeps the map card). Check on 23 Dec: [No map] should show 0 map-card/directions clicks.
- 21 Dec daily check: 20 Dec ₹945, 30 clicks, CPC ₹31.5, 0 leads counted by Google (19 Dec ₹409, 19 clicks, 1 ad call). Main campaign impression share 59% (lost to rank 41%, budget 0%). Old-pages trial still spent ₹270 on 20 Dec (ended 5:10 pm). Map card test starts 21 Dec. Suggested blocks (owner to decide): 'indirapuram' (₹56), Greater Noida leaking via Child Speech/OT (₹103, 0 leads). Flags: 'speech therapy near me' QS 3; 'child not talking' lost 62% to rank.
- 21 Dec ~6 pm (day 1 of map card test, cached data): Map half 69 impr / 5 clicks (2 web ₹79, 3 map ₹83) / ₹161 / 0 conv; No-map half 44 impr / 4 web clicks / ₹156 / 1 WhatsApp click. No-map half shows 0 map/directions clicks = setting works. Greater Noida leakage today ₹2.90 only. Same day: an online adult stammering enquiry from Assam came in by typed WhatsApp message (not via ads or a website button; likely AI assistant/organic, owner to ask).
- 21 Dec: owner confirmed a 2nd WhatsApp enquiry today = matches the no-map arm's WhatsApp click (ad lead #1 of the map card test, No-map half). Assam online lead = organic/AI, not ads.

## 21 Dec 2026, evening: ad text corrections (owner approved point 8 of the 9-point decisions page; exception to test-first as a price/wording correction)
- Windsor update_responsive_search_ad (edits in place, ad ids and stats kept), main campaign 24534307196:
  - "Therapy From ₹600 Per Session" → "Therapy From ₹633 Per Session" and "... Sessions from ₹600." → "... Sessions from ₹633." in 7 ads: Child Speech 833898213001, OT 833843243673, Adults 833898113905, Late Talkers 833843188449, Stammering 833975638781, Brand 834052609655, Greater Noida 833977507391 (ad group paused).
  - "Speech, OT, behaviour support & special education under one roof. WhatsApp us 7 days." → "Speech, OT & special education under one roof. WhatsApp us 7 days a week." in 4 ads: Child Speech 832441924541, 832857973120; OT 832310643486, 832803822231.
- Verified (Windsor, force refresh): main campaign and the [No map] half show no ₹600 and no "behaviour support"; ₹633 serving in both halves (sync worked). [Old pages] (ended 20 Dec, 0 impressions on 21 Dec) still holds old texts; not serving, left as is.
- NOT done (Windsor can't edit price assets): account price asset items "Therapy Package ₹600" and "Speech Therapy ₹600" → owner to change to ₹633 by hand.
- Note: vocalzz.com still says "from ₹600" until the website branch goes live (₹633 is on branch claude/sweet-faraday-fhhx8y).

## 21 Dec 2026, ~7 pm: ALL 9 COMPLETE PAGES LIVE (owner: "make every single page go live today", apart from the online stammering campaign/page)
- Owner-approved exception to "test before changing" (the planned old-vs-new page test after 10 Jan is dropped).
- Live: new /autism-therapy/; complete versions of speech-language-therapy, child-not-talking, stammering-therapy, therapy-at-home, speech-therapy-adults, voice-therapy, occupational-therapy, special-education (trust strip, Dr. Tanu card + team chart, swipe photos, reviews, fees "from ₹633", all therapies, FAQ, visit block, "Reviewed by Dr. Tanu", short titles, darker WhatsApp button). /behavioral-therapy/ closed (301 → /autism-therapy/). Greater Noida page and /online-stammering-therapy/ (not live) untouched.
- Map card test note: both halves land on the same pages, so the change hits both equally; it happens on day 1 of the test (21 Dec evening). Read test results from 22 Dec onwards where possible.
- Tracking checked before going live: Google tag, conversions.js, callback.js and call-back form present on every page; WhatsApp/call links all +91 99106 71188.
- ✅ Verified on vocalzz.com ~7:10 pm 21 Dec: all 9 pages + home/services/about/Greater Noida show ₹633, no ₹600, no behaviour/ABA wording; new titles live; /behavioral-therapy/, /behavioural-therapy and /best-speech-therapy-for-autism-in-noida/ 301 → /autism-therapy/; sitemap lists /autism-therapy/.
- ✅ 21 Dec ~7 pm: owner changed the account PRICE ASSET to ₹633 (Therapy Package, Speech Therapy); empty item slots deleted. Under Google review.
- 21 Dec ~7:45 pm (owner): fees box 3rd block now "Home & online sessions · Available" on all 9 pages; "Autism support" is the FIRST block of "Every therapy under one roof" on all 9 pages (autism page included) and first card in the home page's services section.
- 21 Dec ~8:50 pm pull (part-cached): map half 100 impr / 6 clicks (2 web, 4 map) / ₹199 / 0 leads, IS 54% top 44% abs-top 10%; no-map half 64 impr / 5 web clicks / ₹195 / 1 WhatsApp, IS 50% top 50% abs-top 10%. Total ₹395, 11 clicks, 1 lead. Final day numbers in 22 Dec daily check.
- ✅ 21 Dec ~8:30 pm (owner: "approve all, build the autism campaign paused"): **Search - Autism Noida** BUILT, campaign PAUSED (id 24657650549)
  - Budget ₹150/day ("Autism Noida budget (150/day)"); Maximize clicks with ₹60 max CPC ceiling
  - Location copied from main campaign: 15 km around 28.509216, 77.413537 (Sector 137); excluded Delhi (20456), Ghaziabad (1007820), Faridabad Division (9186271); Presence only
  - Google Search only (Search Partners OFF, Display OFF); all languages (same as main); schedule 09:00–23:45 every day
  - Ad group "Autism" (208664183408) ENABLED inside the paused campaign; 28 keywords enabled (14 phrases × phrase + exact)
  - 19 campaign negatives: aba, applied behavior/behaviour analysis, free, pdf, youtube, job(s), salary, course, training, certification, online test, quiz, medicine, ayurvedic, homeopathy, stem cell, adult autism
  - RSA "Autism RSA v1" (208664183408~835346381994) ENABLED inside the paused campaign: 15 headlines, 4 descriptions, final URL /autism-therapy/, path autism-therapy/noida
  - Campaign callouts (6): Consultation ₹399 · RCI Registered Therapist · Hindi & English Sessions · Home & Online Sessions · CCTV-Equipped Clinic · No Diagnosis Needed
  - Campaign sitelinks (4): Speech therapy for autism (/speech-language-therapy/#autism) · Occupational therapy · Special education · Meet Dr. Tanu & team (/about/)
  - Nothing serves or spends until the CAMPAIGN is enabled (owner switches it on after topping up the balance). Main campaign and map card test untouched.
  - Stop rule: pause if 0 real enquiries after ₹2,500 spend; full review after 4 weeks. Negatives only from the latest 2 days of search terms.
- 21 Dec ~9 pm (owner: autism families need one-to-one sessions AT THE CLINIC, not home/online; clicks are costly, so only nearby people who can walk in): autism campaign (24657650549, still PAUSED)
  - Radius 15 km → **6 km** around Sector 137 (same 3 exclusions; Presence only). Owner asked "5 to 6 km"; 6 chosen for a little more reach, can go to 5 in one step.
  - Callout "Home & Online Sessions" (450290959193) PAUSED on this campaign; new callout "1-to-1 Sessions in Clinic" (450292223207) added.
  - No test needed: campaign has never run (no data), owner's direct request.
- 21 Dec ~9:30 pm (owner: "we are targeting clinic sessions now, I want people to come to the clinic"): AUTISM PAGE ONLY made clinic-only. 5 places changed: trust box "One-to-one sessions · Face to face at our Sector 137 clinic"; why-us card "🏥 One-to-one at our clinic"; fees 3rd box "One-to-one sessions · At our clinic"; FAQ "Are sessions at the clinic, at home or online?" → one-to-one at the clinic; centre paragraph (no home/online). All other pages keep home & online. Builder: complete_pages.py clinic_only option.
- 21 Dec ~10 pm: autism ad 835346381994 already REVIEWED + APPROVED by Google. Campaign status PAUSED only (reason CAMPAIGN_PAUSED). Owner steps sent: top up ~₹6–7k, enable campaign; ads can show from 09:00.
- 22 Dec ~12:02 am: OWNER ENABLED the autism campaign. Confirmed via API: ENABLED, primary status LEARNING (bid strategy learning), ad APPROVED. Serves 09:00–23:45 within 6 km. Daily checks start 22 Dec; first read of search terms after 2 days.
- 21 Dec position breakdown: today eligible ~316 searches, shown 165 (52%), lost 48% to ad rank, 0% budget; #1 ~19% of our impressions (<=10% of eligible), top-of-page ~88%. 15-21 Dec: eligible ~3,990, shown 41%, lost rank 36%, lost budget 20% (pre-funds days); #1 ~16% of eligible. Every keyword with a QS has landing page BELOW AVERAGE; QS 1-7; worst #1 share: speech therapist near me / speech therapy centre / near me (<=10%).
- 21 Dec END OF DAY (data to ~11 pm): total 202 impr / 17 clicks / ₹627 / 1 lead (WhatsApp, No-map, kw 'speech therapist home visit'). Map half: 125 impr, 9 clicks (4 web ₹155, 5 map ₹160), ₹315, 0 leads, IS 56%, abs-top 14%. No-map half: 77 impr, 8 web clicks, ₹313, 1 lead, IS 51%, abs-top <10%. Map clicks came from speech therapist noida x2, speech therapist near me, child speech therapist, speech therapy centre. Budget lost 0%.
- 22 Dec ~1:30 am (owner: "Sure, do those changes as well", exception to test rule, applied to BOTH map-test halves; ads are shared so one edit = both arms):
  - Headlines added (backup of old text: marketing/ads/rsa-backup-before-2026-12-22.json):
    - Child Speech 832441924541: "For Noida & Greater Noida" -> "Speech Therapy Near You"; "Stammering Therapy in Noida" -> "Speech Therapy Centre Noida".
    - Child Speech 832857973120: "Unclear Speech in Children?" -> "Speech Therapy Near You".
    - Child Speech 833898213001: "Sector 137 Noida Clinic" -> "Speech Therapy Centre Noida"; "Unclear Speech? We Can Help" -> "Speech Therapy Near You".
    - OT 832310643486: "For Noida & Greater Noida" -> "Occupational Therapist Noida"; "Vocalzz Speech & Audio" -> "Occupational Therapist Nearby".
    - OT 832803822231: "OT Therapist Near You" -> "Occupational Therapist Nearby"; "Child Not Sitting Still?" -> "Occupational Therapist Noida"; D1 -> "Occupational therapist near you in Noida: sensory issues, fine motor, handwriting, focus."
    - OT 833843243673: added "Occupational Therapist Noida", "Occupational Therapist Nearby" (13 -> 15).
  - New ad group "Voice" built PAUSED in main (ag 204531028242, ad 835492276991) and No map (ag 205729986609, ad 835358620797): keywords "voice therapist near me", "voice therapy" (phrase, paused); RSA -> /voice-therapy/. Waiting for owner's go on the spend preview; then enable + pause the 2 voice keywords in Adults (criteria 336471728050, 301627046113 in ag 203056682820 and 204505029562).

## 22 Dec 2026, ~12:45 am: stroke update (owner "Yes, go ahead with both"; test-rule exception approved, same change in both map-test halves)
- Website: /speech-therapy-adults/ stroke section expanded: brain stroke / paralysis (लकवा), aphasia, slurred speech (dysarthria), swallowing difficulty (dysphagia), home therapy and OT-after-stroke links. Published. Page counts now: stroke 16, aphasia 3, dysphagia 1, dysarthria 1, paralysis 2, brain stroke 2. Dr. Tanu to read the wording.
- Keywords (phrase, enabled) added to Adults in main (203056682820) and No-map (204505029562): dysphagia therapy, dysphagia treatment, aphasia speech therapy, aphasia treatment, speech therapist for stroke patients, post stroke speech therapy, brain stroke speech therapy, paralysis speech therapy, swallow therapist, speech and swallowing therapy. Source: Keyword Planner (Noida + Greater Noida), see stroke-keyword-library-2026-12-22.md.
- Headlines: Adults ad 833898113905 (shared by both halves) 13 → 15: + "Speech Therapy After Stroke", + "Stroke Speech Therapist Noida". Backup: rsa-backup-adults-833898113905-2026-12-22.json. The other 2 Adults ads are full (15/15) and already have "Speech After a Stroke?".
- Watch: "dysphagia treatment" search terms (may pull gastro searches); swallowing searches should now go to Adults, not Child Speech. Check search terms on 24 Dec.

## 22 Dec 2026, ~00:57 IST: Voice items 1 and 2 (owner "do voice items 1 and 2"; test-rule exception approved, same in both map-test halves)
- Website: /voice-therapy/ new section "Weak voice, vocal cord problems and nodules" (weak/breathy voice, vocal cord weakness or palsy after ENT diagnosis, nodules and strain, "vocal doctor or voice therapist?", link to stroke section on Adults page). Published. Dr. Tanu to read.
- Ads: Voice ad groups ENABLED in main (204531028242, RSA 835492276991) and No-map (205729986609, RSA 835358620797), with keywords "voice therapist near me" (336471728050) and "voice therapy" (301627046113) enabled, phrase. Final URL /voice-therapy/.
- Same 2 keywords PAUSED in Adults (203056682820 and 204505029562) so Adults and Voice don't compete.
- Baseline (30 days, all via Adults page): voice searches ~36 impressions, 5 clicks, ₹98. QS before: "voice therapy" 4, "voice therapist near me" 7. Check 24–26 Dec: Voice ad approved, impressions flowing, search terms.
- Undo: pause_ad_group 204531028242 / 205729986609 and re-enable the 2 keywords in Adults.

## 22 Dec 2026, ~01:01 IST: unclear speech / तुतलाना update (owner "Yes, do that"; test-rule exception approved, same in both map-test halves)
- Website: /speech-language-therapy/ new section "Unclear speech or तुतलाना (totla bolna)" (id #totla, linked from the "Speech is hard to understand" card); /stammering-therapy/ box "Is it stammering or तुतलाना?" linking to #totla; /speech-therapy-adults/ short "Lisp or unclear sounds in adults" line (so the adult-lisp link has a match). Published. Dr. Tanu to check the ages (about 4 years / 5–6 years).
- Keywords (phrase, enabled) added to Child Speech in main (210752625548) and No-map (204505030042): speech therapist for lisp, lisp treatment, totlapan, tutlana, totla bolna, tutlane ka ilaj, तुतलाना, misarticulation therapy, articulation therapy, articulation disorder treatment. Source: totla-keyword-research-2026-12-22.md. No negatives (totla searches cost ₹0).
- Check 24–26 Dec: totla searches now served by Child Speech, not Stammering.

## 22 Dec 2026, ~01:17 IST: new clinic photos on the website (owner approved all 5 placement parts; test-rule exception, same pages in both map-test halves)
- 31 approved owner photos (marketing/photos/catalog.md) as webp in /photos/clinic/; no child face visible; metadata removed.
- Top photo changed: /speech-language-therapy/ + /autism-therapy/ → Dr. Tanu in a session; /stammering-therapy/ + /voice-therapy/ → consultation room.
- "Inside our clinic" gallery on all 9 service pages rebuilt from the new set; older "A peek inside" photo boxes removed on speech, late talkers, stammering, home therapy.
- Home slider +3 slides (OT room, climbing wall, reception); About 9 photos; hearing page 3 photos. Greater Noida page unchanged.
- Text, prices, forms and tracking unchanged. When reading map-test results, note photos changed on 22 Dec.

## 22 Dec 2026, ~01:45 IST: 6 small SEO fixes from the audit (owner "Yes"; exception to test rule, same pages in both map-test halves)
- Home: Google title "Vocalzz Speech & Audio | Speech Therapy & OT, Sector 137 Noida" (61 ch), description 142 ch; share image added; clinic data + image, logo, map point (28.509216, 77.413537 = Ads location), price range (₹399 / from ₹633).
- Share image (photos/clinic.jpg) on every page built by the site builder (About, Contact, Services, Blog, Audiology, Greater Noida, blog posts); one per page.
- Privacy: footer, contact page and sitemap now /privacy (was /privacy.html → 307); privacy page canonical fixed.
- Grey note text darker (#5f637d, contrast 5.3 on the calm pages).
- Blog index: "Parent Tips on Speech & Learning" (no "Behaviour").

## 22 Dec 2026, ~02:30 IST: Greater Noida page upgrade + special education text LIVE (audit points 3 + 4; owner "update both also. I'm good with that"; exception to test rule)
- /speech-therapy-greater-noida/: complete-page design like the other 8 service pages (trust boxes, Dr. Tanu card + team chart, swipe gallery of 8 clinic photos, reviews, fees, all therapies, FAQ, visit us). H1 "Speech Therapy for Greater Noida & Greater Noida West"; title "Speech Therapy for Greater Noida Families | Vocalzz"; new section "Speech therapy near Greater Noida"; top photo Dr. Tanu in a session. Note: the Greater Noida ad groups are PAUSED, so no ad traffic lands here now (sitelink "Speech Therapy Services" may still point to it).
- /special-education/: new section "Learning difficulties, dyslexia and school support" (dyslexia, dysgraphia, dyscalculia; diagnosis by a qualified professional; how our special educator helps; special education vs tuition) + 2 FAQs. Unique text on both pages ~45% (was ~29%).
- Checked before going live: 1 H1, valid schema (MedicalWebPage + FAQPage), Google tag + conversions present, no noindex, 1 share image, ₹633 only, no ABA/behaviour wording, phone test 0 broken images / no sideways scroll / no errors.
- Daily check 22 Dec (for 21 Dec, cached, may miss last hour): 202 impr, 17 clicks, ₹627, CPC ₹36.9, 1 lead (WhatsApp, No-map, Home Therapy). Map half 125/9/₹315/0 leads; No-map 77/8/₹313/1. IS 56–58%, lost to rank ~43%, budget 0%. vs 20 Dec: 287 impr, 30 clicks, ₹945, 1 call + 3 directions. Flags: speech therapy centre QS 2, speech therapy near me QS 3, child speech therapist 70% lost, speech therapy for child 62% lost. Suggestion: block 'indirapuram' (₹56, 2 clicks, 20 Dec). No changes made.
- 22 Dec 2:24 pm check (Windsor cache ~5 h old, so today = midnight to ~9:20 am): 89 impr, 5 clicks, ₹194, 0 leads. New Voice group shown 6 times (1 click ₹40, No-map); visible search was 'speech near me' (4 impr, not a voice search). Stroke + totla keywords: 0 impressions yet. Map test so far (21 Dec + 22 Dec morning): Map half 185 impr / 10 clicks (4 website, 6 map) / ₹354 / 0 leads; No-map 106 impr / 12 clicks (all website) / ₹467 / 1 WhatsApp. Too early to decide (planned read 10 Jan).
- 22 Dec 6:50 pm (owner screenshots, autism campaign): status Eligible (Limited); 0 impressions / 0 clicks / ₹0 today (first day, serves 09:00–23:45). Diagnostics: only 'Account prepaid funds are low' (warning) + 'New bid strategy is learning, 5 days left'; Ads, Goals, Audiences all green (no ad/policy/targeting issue flagged). Fact seen today: search 'speech therapy for autistic child near me' was served by No-map Child Speech (2 impr), not the autism campaign. Plan: no change; owner to screenshot Autism → Keywords status column; recheck 24 Dec; if still ~0 impressions, propose (owner OK needed) wider radius / higher ₹60 ceiling / autism negatives in main.
- 22 Dec FULL DAY (pulled 23 Dec 6:50 am): total 198 impr / 17 clicks / ₹635 / 1 lead (call, No-map, kw occupational therapy noida). Map half 130 impr, 9 clicks (4 website incl 1 sitelink, 4 map + 1 directions), ₹322, 0 leads, IS 42%, lost rank 58%, abs-top 12%. No-map 66 impr, 8 website clicks, ₹313, 1 call, IS 51%, lost rank 49%, abs-top 15%. Test so far (21+22 Dec): Map 255 impr / 18 clicks (8 web, 10 map) / ₹636 / 0 leads; No-map 143 / 16 (all web) / ₹626 / 2 leads. New kws: dysphagia therapy 2 impr (first stroke kw shown), Voice 6 impr 1 click, totla 0. Autism: 2 impr ('autism treatment noida'), 0 clicks, IS 20%, lost to BUDGET 80% with ₹0 spend (likely low prepaid funds; estimate). Click search seen: 'meenakshi speech & hearing clinics pvt ltd near me' (competitor name, ₹39, map half).
- 23 Dec deep check of map test (21–22 Dec, Windsor):
  - Call button shown (phone impressions): Map half 23 of 255 views (9%); No-map 33 of 143 (23%). Calls from the ad's call button: 0 both. No-map's 22 Dec "Click to call" lead likely came from the website's call button.
  - Device: ~90% mobile both halves; no difference. No click bursts (max 3 clicks in one hour, No-map 21 Dec 8–9 pm).
  - Map half's 10 map/directions clicks all 12 pm–9 pm; 0 leads recorded (owner to confirm walk-ins/calls).
  - Top-of-page share similar (Child Speech 85% vs 94%; OT 77% vs 83%), so the gap is not ranking.
  - PINs: Map half views cluster on clinic PIN 201304 (58 of 190 located). No-map clicks spread; 201310 (3) and 201306 (2) = Greater Noida side.
  - Greater Noida searches still ~34 views across both halves (GN ad group paused, other groups catch them), ₹43 in 2 days. For 26 Dec decision.
  - Other clinics' names searched and our ad shown ~13 times (Ananya, Meenakshi, Dr Murli Singh, Dr Jolly Gupta Jain, Rising Stars, Bridging Barrier, Dr Samrat Jain), 1 click ₹39.
  - Autism searches answered by main halves ~5 views vs Autism campaign 2.
  - New content matching: "who treats swallowing disorders" (2), "voice therapy for vocal cord palsy" (2).
  - Junk at ₹0 (syrup, ayurvedic remedies): no block (2-day rule: only searches that cost money).
- Daily check 23 Dec (for 22 Dec): 198 impr, 17 clicks, ₹635, CPC ₹37.3, 1 lead (call, No-map, OT) — same as 21 Dec (202/17/₹627/1 WhatsApp). IS map 42% / no-map 51% (21 Dec 56%/58%), lost to rank 58%/49%, budget 0%. Fee ads 36 impr/5 clicks/₹195/1 lead vs older ads 151/11/₹401/0. Flags: speech therapy near me QS 3 (lost 73%), speech therapy centre QS 2, child not talking lost 67%. No block suggestions (paid terms all relevant; Greater Noida ₹43 for 26 Dec decision). Autism 2 impr, ₹0, 80% lost to budget (funds low). No changes made.
- 23 Dec ~12:30 pm (Windsor cache, morning only): Map 24 impr / 3 clicks (1 website, 2 map card) / ₹50 / 0 leads; No-map 14 / 3 (all website) / ₹112 / 0 leads. Test so far 21–23 Dec: Map 279 / 21 / ₹686 / 0 leads; No-map 157 / 19 / ₹738 / 2 leads.
- 23 Dec ~1 pm, map test 21–23 Dec (23 Dec partial): Map 341 impr / 28 clicks (15 website, 12 map card, 1 directions) / ₹901 / 1 lead; No-map 183 / 20 (all website) / ₹775 / 2 leads. CORRECTION: Google now credits the Map half with 1 WhatsApp click on 21 Dec (Child Speech), reported late; earlier notes said Map 0. Cost per lead Map ₹901 vs No-map ₹387; CTR 8.2% vs 10.9%; CPC ₹32 vs ₹39. Owner to confirm whether a Child Speech WhatsApp came 21–22 Dec. Too early to decide; keep to 10 Jan.
- 23 Dec ~10:40 pm (Windsor; click types/lead types only to ~6:30 pm): Map 100 impr / 11 clicks / ₹302 / 2 leads (keywords: speech therapist noida, speech therapy centre; type not yet in Windsor); IS 47%, lost rank 39%, lost BUDGET 14%, abs-top 18%. No-map 64 / 6 / ₹224 / 0; IS 65%, rank 19%, budget 16%, abs-top 28%. Test 21–23 Dec: Map 355 / 29 / ₹939 / 3 leads (₹313 each); No-map 207 / 22 / ₹850 / 2 (₹425 each). Autism 3 impr / 0 clicks / ₹0 (5 impr in 2 days).
- 23 Dec: owner CONFIRMED 2 real child speech enquiries today = the 2 Map-half leads (Child Speech ad group; keywords speech therapist noida, speech therapy centre). Real-enquiry tally for the test 21–23 Dec: Map 2 confirmed (23 Dec) + 1 unconfirmed (21 Dec late WhatsApp click); No-map 2 confirmed (21 Dec WhatsApp, 22 Dec call).
- Daily check 24 Dec (for 23 Dec): 165 impr, 17 clicks, ₹526, CPC ₹31, 2 leads (1 call + 1 WhatsApp, both Map half, Child Speech; owner confirmed 2 real child speech enquiries) vs 22 Dec 196/17/₹635/1. IS map 46% / no-map 68%; lost to rank 39%/18%; lost to BUDGET 15%/14% (22 Dec 0%). Fee ads 46 impr/4 clicks/₹124/1 lead vs older 115/13/₹402/1. Flags: speech therapy centre QS 2 (₹76, but gave a lead), speech therapy near me QS 3 (₹36); landing page still Below average on all 4 main keywords (Windsor's 'QS 10' for speech therapist noida was two rows of 5 added together). No block suggestions. Autism 3 impr, ₹0, 50% lost to budget. No changes made.
- 24 Dec Autism review: 5 impr / 0 clicks / ₹0 in 2 days; all 28 keywords eligible; lost to budget 80%→50% with ₹0 spend (likely low funds, fixed today). 5 more autism searches went to the main halves (₹0). No change; recheck 27 Dec. Details marketing/autism/README.md.
- 24 Dec CORRECTION: owner did not add funds (balance ~₹1,500). Main campaign's 23 Dec 'lost to budget' (15%/14%) = real budget limit: ₹600/day split 50/50 by the map test (~₹300 a half; Map spent ₹302). Autism's 'lost to budget' with ₹0 spend: cause unknown, not funds; awaiting owner screenshot of the status reason. Balance ₹1,500 covers ~2 days of budgets (₹750/day; Google may spend up to 2× a daily budget on one day).
- 24 Dec ~7:15 pm (Windsor to ~6 pm): Map 52 impr / 15 clicks (CTR 29%; 2 website, 12 map card, 1 directions) / ₹278 / 0 leads; IS 31%, lost rank 69%, budget 0%. No-map 59 / 5 (all website, CTR 8.5%) / ₹196 / 0; IS 54%, rank 46%. Map card clicks spread 9 am–5 pm (max 3/hour, ₹10–18 each) = not a burst. Autism 0 impr so far. Test 21–24 Dec: Map 407 impr / 44 clicks (18 website, 26 map/directions) / ₹1,217 / 3 Google leads (2 confirmed); No-map 267 / 27 (all website) / ₹1,046 / 2 confirmed.
- Daily check 25 Dec (for 24 Dec): 161 impr, 25 clicks, ₹660, CPC ₹26, 1 lead (WhatsApp, No-map, Child Speech) vs 23 Dec 165/17/₹526/2. Map 59 impr / 16 clicks (2 website, 13 map card ₹220, 1 directions) / ₹310 / 0 leads; IS 20%, lost rank 20%, lost BUDGET 60% (map taps used its ~₹300 share). No-map 102 / 9 (all website) / ₹351 / 1; IS 69%, rank 4%, budget 27%. Fee ads 40 impr/8 clicks/₹174/0 vs older 121/17/₹486/1. QS flags: speech therapy near me (QS 3) ₹156, speech therapy centre (QS 2) ₹122. No block suggestions. AUTISM 24 Dec: 0 impr, lost to RANK 90% (new; 22–23 Dec was 0%). No changes made.
- 25 Dec correction: 'speech therapy centre' is now quality score 6 (was 2); the daily check called it 2 from older data. See quality-score-log.md.
- 25 Dec: found secondary conversion 'Clicks to call' (ad/map card Call button taps) = 20 in 30 days, not in our lead counts. Dec call taps ≈0.5/day (not zero). See map-card-timeline-2026-12-23.md.
- 25 Dec ~8:30 pm (Windsor to ~evening): Map 62 impr / 16 clicks (2 website, 13 map card ₹183, 1 directions) / ₹227 / 0 leads; IS 40%, rank 45%, budget 14%. No-map 49 / 4 (all website) / ₹146 / 0; IS 71%. Autism 3 impr / 0 / ₹0 (lost to budget 90%, rank 0%; 24 Dec was rank 90%). No leads or call taps (incl. background 'Clicks to call') today. Brand 'vocalzz' 12 impr / 4 clicks / ₹48 in map half (usual ~3/day; possibly owner's own search for the GBP post, unconfirmed). Map half 24–25 Dec: ~₹420 of ₹537 went to map card/directions, 0 leads. Test 21–25 Dec: Map 476 impr / 61 clicks / ₹1,476 / 3 Google leads (2 confirmed); No-map 359 / 35 / ₹1,347 / 3 (2 confirmed). Search terms 24–25 Dec: none to block. Balance estimate: ~₹1,500 on 24 Dec minus ~₹1,030 spent since = low; owner to check.
- 25 Dec (Windsor, data to ~8–9 pm IST): Map half 91 impr / 17 clicks / ₹253.88 / 0 conv (IS 32%, lost budget 53%, rank 15%, abs-top 18%; clicks: 13 map card + 1 directions + 2 website, older cache); No-map half 61 / 6 / ₹224.37 / 0 (IS 67%, lost budget 29%, rank 5%, abs-top 36%; 3 website + 1 sitelink); Autism 3 / 0 / ₹0. Top cost: speech therapist noida ₹121 (7 clicks, map half), voice therapist near me ₹79 (2, no-map), vocalzz brand ₹48 (4). Christmas day.
