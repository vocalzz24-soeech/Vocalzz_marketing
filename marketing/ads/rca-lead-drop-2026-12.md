# RCA: lead drop from ~30 Nov 2026 (draft, 12 Dec)

Periods: A = 22–29 Nov (8 days, 169 clicks, ₹2,838) · B = 30 Nov–11 Dec (12 days, 273 clicks, ₹6,172). Source: Google Ads via Windsor.

## What dropped (per day, A → B)
- Calls from the ad's call button ("Clicks to call"): 13 → 6 (1.6 → 0.5/day)
- WhatsApp clicks on website: 9 → 8 (1.1 → 0.7/day)
- Calls from website button: 2 → 3 (0.25 → 0.25/day)
- Map-card engagement ("Local actions - Other"): 121 → 55 (15 → 4.6/day)
- Directions: 20 → 33 (2.5 → 2.75/day) — NOT dropped
- Calls + WhatsApp: 24 → 17 (3.0 → 1.4/day); per click 14% → 6%
- Clicks/day rose 21 → 23; CPC ₹17 → ₹23

## Ruled out (with data)
Call button removed/less shown; lower ad position; ad hours (ads ran through evenings); budget running out (A was MORE budget-limited: 55–80% lost to budget 23–25 Nov); fees (live 7–8 Dec); WhatsApp on GBP (since Aug); WhatsApp message assets (0 impressions); logo/business name (~1 in 7–8 ads); device (mobile both periods); network (Search only both).

## What changed in the traffic (search terms with clicks)
- Hearing searches: ~18% of A's clicks (2 of the ad calls + many map actions) → paused 30 Nov (owner rule, stays paused).
- Delhi/Ghaziabad/Faridabad: A had 39 clicks + 18 local actions from there → excluded 27 Nov.
- "speech and hearing clinic" keyword (1 ad call in A) → paused 30 Nov.
- Question-type searches ("2 year old doesn't talk", "how to…", "why…") + other clinics' names: ~2% of A's clicks → ~17% of B's (~28 clicks, ~₹700, ~0 calls). Mostly from the Late Talkers ad group (created 27 Nov) and Greater Noida generic terms.
- "near me" searches: 36% of A's clicks → 26% of B's, and they produced far fewer map actions per click in B.
- CPC cap ₹40 → ₹60 on 29 Nov (reverted to ₹40 on 11 Dec evening).

## Working conclusion (medium confidence)
No single broken setting. Our own changes of 27–30 Nov (hearing pause, area exclusions, a paused high-calling keyword, new question-type keywords, higher CPC cap) shifted spend from "ready to call now" searches to "researching" searches. Same budget, more clicks, far fewer calls. Not yet proven: whether Google Maps/Business Profile visibility also fell in December (organic directions/website clicks look lower too).

## Data still needed from owner
1. Real daily enquiry count 15 Nov–12 Dec (new numbers in call log + new WhatsApp chats) — ground truth.
2. GBP Performance daily: calls, directions, website, profile views, searches; Nov vs Dec search keywords.
3. Auction insights for 3 weeks: 23–29 Nov, 30 Nov–6 Dec, 7–12 Dec.
4. Change history 26 Nov–1 Dec (download).
5. Google Trends: "speech therapy" Noida/Delhi, last 90 days.

## 12 Dec update: owner's real enquiry count + a new prime suspect
- Owner: real enquiries 22–29 Nov ≈ 17 (≈2/day); after 30 Nov ≈ 1 every 2–3 days (≈0.4/day).
- Google-counted calls + WhatsApp taps: 24 → 17. So taps that became real messages/calls: ~70% before → ~30% after.
- On 30 Nov (11:54 / 12:23 go-live) the main WhatsApp buttons on the 5 ad landing pages changed from complete sentences
  ("Hi Vocalzz, I'd like to know about speech therapy.") to messages ending in an open blank the parent must fill
  ("…Age: ", "…Child's age and concern: ", "…My area: "). Only these 5 pages (and their -a test copies) have this.
  child-not-talking already ended in "Age: " before 30 Nov (page new on 27 Nov).
- Hypothesis: parents tap (Google counts a lead), WhatsApp opens with an unfinished message, many close it without sending.
  Fits the timing, the tap→message gap, and owner's 6 Dec observation "Google shows a conversion but nothing reached my inbox".
- The A/B test cannot detect this: both arms use the same messages (owner asked to keep messages identical).
- Proposed fix (needs owner OK): restore complete-sentence messages on all 10 pages, both arms identically (test stays fair).

## 12 Dec: Business Profile Nov vs Dec (owner screenshots; Dec data only reaches ~7 Dec, Google lag)
- Profile views: Nov 742 (~25/day) → Dec 265 in ~7 days (~38/day) — UP.
- Directions: Nov 92 (~3/day) → Dec 24 in ~7 days (~3.4/day) — same.
- Interactions: Nov 140 (~4.7/day) → Dec 32 (~4.6/day) — same.
- Calls: Nov 12 (spread through the month, incl. pre-ads days) → Dec 2. Chat clicks: Nov 8 → Dec 1. Website clicks: Nov 28 → Dec 5.
- Conclusion: Google Maps/Profile visibility did NOT fall. The drop is in website/ad leads, which supports the WhatsApp-message hypothesis.
- Correction: earlier claim that "almost all profile calls came through the ad" was too strong; Nov profile calls were spread across the month.

## 12 Dec: owner's real patient list (booking app export; names/phones NOT stored here)
Google-ad enquiries by day (patient numbers in the booking app):
- 23 Nov 1 (WA) · 24 Nov 4 (3 call, 1 WA) · 25 Nov 3 (calls) · 26 Nov 1 (WA) · 27 Nov 1 (WA) · 28 Nov 0 · 29 Nov 1 (call)
- 30 Nov 5 (4 calls 10:21/13:06/18:00/19:05, 1 WA 19:30) ← best day, AFTER new pages went live (~12 pm) and after the 30 Nov ~5 pm asset changes
- 1 Dec 1 (WA) · 2 Dec 0 · 3 Dec 1 (call) · 4–6 Dec 0 · 7 Dec 1 (call) · 8 Dec 2 (WA) · 9–10 Dec 0 · 11 Dec 1 (call) · 12 Dec 0
Per day: 23–29 Nov 1.6 · 30 Nov 5 · 1–6 Dec 0.33 · 7–11 Dec 0.8.
Per 100 ad clicks: 23–29 Nov 6.5 · 30 Nov 16 · 1–6 Dec 1.9 · 7–11 Dec 2.9.
Calls AND WhatsApp fell together (calls 7 → 3, WA 4 → 3 over similar spans), so the WhatsApp prefilled message cannot be the main cause
(it doesn't affect calls) → downgraded. Drop starts 1 Dec, not 30 Nov.
Facts for 1–6 Dec: clicks/day fell ~30% (16–23 vs 21–33) with the ₹60 CPC cap (from 29 Nov) and ₹400 budget (20–44% of searches lost to budget 1–5 Dec).
Budget ₹600 from 7 Dec evening and cap ₹40 from 11 Dec evening → now close to 23–29 Nov settings: next 7 days = natural test.

## 12 Dec: real enquiry times matched to ad clicks by hour (anonymised)
- Every real Google-ad enquiry had an ad click in the same or previous hour; mostly Child Speech, plus Adults (25 Nov 19h), Late Talkers (1 Dec 17h), Home Therapy (11 Dec 17h). Google's tracking and the owner's list agree on timing.
- NEW SIGNAL: bursts of clicks from one ad group in one hour, Greater Noida only in Dec: 5 Dec 12h (5), 7 Dec 16h (7), 9 Dec 11h (4) + 19h (4), 11 Dec 18h (5). Before 30 Nov GN never exceeded 3/hour. None of these bursts produced an enquiry. Possible invalid / repeat / competitor clicks: NOT proven. Owner to check the "Invalid clicks" column and the search terms in those hours.
- 30 Nov = 32 clicks, 5 enquiries (outlier day). 1-2 Dec = 15-17 clicks/day.
- Hypothesis (label: unproven): launch-week "backlog" demand (parents who had been searching for weeks) inflated 23-30 Nov.

## 12 Dec: Check 1, invalid clicks (owner screenshots, Google Ads UI)
- 22-30 Nov: 201 clicks, 19 invalid (8.64%); 23 Nov alone 9 (27%). Conversions 15, conv. rate 7.46%, CPC Rs17.63.
- 1-12 Dec main: 244 clicks, 15 invalid (5.79%); per day 0,0,1,3,1,0,3,3,0,4,0,0. Conversions 7, conv. rate 2.87%. Trial 12 Dec: 7 clicks, 2 invalid.
- Burst days: 7 Dec 3 invalid, 9 Dec 0, 11 Dec 0 -> Google did not flag the GN bursts. Invalid clicks are filtered out of "Clicks" and not charged.
- Conclusion: invalid-click rate FELL in Dec; fake clicks are NOT supported as the cause (Google's filter is not perfect, so check 2 search terms still pending).

## 12 Dec: Check 2, search terms 7/9/11 Dec + keyword before/after (Windsor, all_conversions incl. local actions)
- 7 Dec GN burst = "best speech therapist in greater noida" 6 clicks from 4 impressions (one person re-clicking). 11 Dec same term 4 clicks Rs169. 3 days: 11 clicks Rs230, 0 leads. Competitor names 4 clicks Rs131; research questions 3 clicks Rs67.
- Keyword 22-29 Nov (8 d) vs 1-11 Dec (11 d): impr/clicks/all_conv
  - speech therapist noida: 46/10/12.5 -> 224/20/1 (CTR 22% -> 9%; Rs544 spent)
  - speech therapist near me: 109/15/7 -> 106/6/3 (CTR 14% -> 6%)
  - speech therapy near me: 192/15/17 -> 197/14/18 (stable)
  - speech therapy greater noida: 94/10/7.5 -> 239/35/8.5
  - best speech therapist in greater noida: <10 impr -> 123/18/3 (Rs392)
  - speech therapy centre: 147/5 -> 229/15 (Rs339)
  - Hearing keywords (audiologist near me, hearing test near me, speech and hearing clinic) A: 24 clicks, 14 all_conv -> paused 30 Nov. Voice therapist near me A: 5 clicks, 2 conv -> <10 impr in Dec.
  - Absolute-top share: A ~10% (floor), B 12-18%.
- Reading: the two best Nov keywords (speech therapist noida / near me) lost click rate by more than half; spend shifted to GN "best"/"centre"/comparison terms; hearing + voice leads gone. Next: auction insights (check 3) to see who takes the core clicks.
- Correction (owner 12 Dec): voice NOT paused. Voice keywords (Adults group) active throughout. Impressions/day: 24-26 Nov 12/36/16, then 27 Nov onward 2-11/day. 24-30 Nov 12 clicks Rs193; 1-12 Dec 7 clicks Rs167. Drop starts 27 Nov = day Delhi/Ghaziabad/Faridabad were excluded (likely link, small numbers).

## 12 Dec: Check 3, auction insights, Child Speech ad group (owner screenshots)
| Period | Our impr share | Our abs-top | Sunshine by Lissun IS / abs-top | Cureable IS / abs-top | Others |
|---|---|---|---|---|---|
| 22-29 Nov | 23.6% | 18.8% | 22.6% / 35.6% | 23.0% / 62.6% | Softhear 14.8, Listening Ears 10.6, Neurohopes/google.com/Momsbelief <10 |
| 30 Nov-2 Dec | 39.4% | 24.4% | 28.3% / 51.3% | 16.5% / 74.6% | Softhear 15.8, Listening Ears 14.8 |
| 30 Nov-6 Dec | 41.6% | 24.7% | 29.0% / 56.3% | 20.0% / 55.6% | |
| 3-12 Dec | 44.2% | 26.3% | 30.8% / 55.0% | 25.9% / 39.6% | Practo <10 |
| 7-12 Dec | 44.0% | 27.3% | 31.5% / 49.6% | 26.9% / 40.2% | Momsbelief 15.6, Softhear 14.9, Practo <10 |
- No new competitor appeared on 30 Nov. Our impression share nearly doubled (Rs60 cap + budget), mostly in positions 2-4.
- Sunshine by Lissun: shown more (22.6 -> ~31%) and 1st about half the time (35.6% -> 50-56%).
- Reading: our extra December impressions sit below Sunshine/Cureable -> CTR on core terms halved. Competitors strengthened somewhat but are not a sudden new cause.

## 12 Dec: summary for owner — where Dec clicks went (search terms 1-11 Dec; Google shows 132 of ~273 clicks, Rs3,065 of Rs6,172)
GN searches 28% clicks/26% cost; core speech (noida/near me/centre) 25%/24%; questions/research 14%/15%; OT 12%/12%; stammering/adults/voice 8%/8%; other clinics' names 6%/7%; home/online 5%/5%; fee searches 2%/2%.
Estimated share of the lead drop (ESTIMATE, not measured): core searches in lower spots under Sunshine/Cureable ~35%; hearing + Delhi-area traffic removed ~30%; spend on comparison/research/competitor searches ~20%; launch-week backlog ~15%.

## 12 Dec: website contact rate (owner question)
Website clicks 89 (Nov) -> 141 (Dec). Google WhatsApp/call taps ~11 each period (12% -> 8%); real enquiries Dec ~3-4% of website clicks. Benchmarks: Unbounce healthcare median 5.1%, all-industry 6.6%, UK healthcare paid search ~7.6%; WhatsApp tap->sent ~60% (Sudonum). Dec website visitors: ~17% research ("child not talking" etc., 24 clicks, 0 leads), ~25% Greater Noida comparison (35 clicks, ~1 lead). Plan parked in OPEN-ITEMS.

## 14 Dec: keyword insight, 8–14 Dec (cache; "actions" = Google all-conversions incl. map actions)
- Spend ₹3,994 / 151 clicks / CPC ₹26.5 (1–7 Dec: ₹2,876 / 139 / ₹20.7; 12–14 Dec after ₹40 cap: ₹1,404 / 44 / ₹31.9).
- Greater Noida 4 keywords = ₹1,486 (37%), 57 clicks, ~13 actions, 0 real-lead taps in test so far.
- Zero-action keywords ₹1,149 (29%): speech therapist noida ₹434/13, late-talker research (child not talking, 2 yr old not talking, speech delay treatment) ₹428/15, speech therapy noida ₹151/5, speech therapist near me ₹136/5.
- Best value: speech therapy near me ₹341/11/14.5 actions; OT near me ₹123/6/7; speech therapy for child ₹158/5/4.5.
- Impression share 36–43% (1–7 Dec) → 45–57% (8–13 Dec); abs-top 10–12% → 13–31%.

## 15 Dec: Greater Noida click bursts (hour + search term + location by day)
- Bursts (≥4 GN clicks in one hour): 7 Dec 16h 7, 9 Dec 11h 4 & 19h 4, 11 Dec 18h 5 (₹206), 12 Dec 11h 4, 14 Dec 14h 7 & 17h 12, 15 Dec 11h 8 → ~51 clicks, ~₹1,005 (~39% of GN Dec spend), 0 WhatsApp/call leads. Before 30 Nov max 3/hour.
- Burst days line up with "best speech therapist in greater noida" (7 Dec 6, 11 Dec 4 ₹169, 14 Dec 11 ₹225) and "speech therapy in greater noida" (14 Dec 7).
- Burst clicks mostly carry NO location: 14 Dec 28 GN clicks, only 5 with a PIN; 15 Dec 11h 8 clicks, none located. Dec overall 30 of 126 GN clicks located (24%).
- Clarity 13–15 Dec: 16 visits to GN pages vs ~41 GN ad clicks in the same days → many clicks never show as a page visit.
- Reading (likely, not proven): repeat/automated or low-quality clicks concentrated in bursts on GN; Google's invalid filter caught only some (Dec 5.8%).
- 15 Dec 4:12 pm owner screenshot, Invalid clicks 14–15 Dec: account 11 invalid / 15.07% (14 Dec 9 = 16.98%, 15 Dec 2 = 10%). Old-pages trial 10 invalid / 23.81% (14 Dec 8 = 28.57%); main 1 / 3.23%. Dec average had been 5.8% → 14 Dec ~3x normal. Confirms abnormal activity on the burst day; Google filtered (and does not charge) these 11, but the 14 Dec 5 pm burst alone was 12 GN clicks, so part of the bursts still charged. Banner still "Balance is running low".
- 15 Dec "best speech therapist in greater noida" proof (search-term report; covers only part of GN clicks): Nov 24–30: 8 clicks, ₹100, CPC ₹12.5, 2.08 WhatsApp/call conv, 21 all actions (24 Nov alone 4 clicks/18 actions). Dec 1–15: 26 clicks, ₹556, CPC ₹21.4, 0 WhatsApp/call conv, 2 all actions; 11 Dec 4 clicks ₹169 (₹42/click), 14 Dec 11 clicks ₹225. Other GN terms Dec: 43 clicks, ₹932, 2.25 conv, 17 all actions. Nov other GN terms: 12 clicks ₹262, 2.9 conv. Note 14 Dec burst also hit "speech therapy in greater noida" (7 clicks ₹126, 0).
- 15 Dec 4:42 pm Google Ads support AI (owner screenshot): filtered invalid clicks past 15 days 35, past 30 days 52, past 60 days 52 (all within last 30 days). Trial 24622515794: 17 in past 30 days (trial started 12 Dec → 17 in ~4 days). Main 24534307196: 16 in past 14 days. Search network 33 of last 14 days. Not charged for these. Owner continuing with formal investigation request.
- 15 Dec 4:58 pm: formal invalid-click investigation submitted by owner (click-quality form). Awaiting case ID.
- Case ID 1-0545000042473 (Google Ads support, opened 15 Dec 4:58 pm).
- 15 Dec 5:02 pm Google reply: case forwarded to expert team, review ~2–3 business days (expect ~18–19 Dec). No action needed.

## 16 Dec: Google's reply to invalid-click case 1-0545000042473 (owner screenshot, 12:14)
- Google confirmed "activity that did not fit a profile of normal user behavior". Most was already filtered (not charged).
- Extra credit of approx. $7.00 (~₹600) for invalid traffic not auto-filtered; arrives in 4–6 weeks in Billing → Transaction history ("Invalid activity"). Amount approximate.
- Conclusion: the Greater Noida bursts were abnormal (confirmed by Google). Next manual investigation possible ~14 Jan (1 per 30 days).

## 19 Dec: burst check 16–19 Dec (19 Dec to ~2 pm), both test arms
- Account: 126 clicks, ₹1,772, 1 lead (17 Dec, 11 am, Child Speech + Stammering 0.5 each).
- Greater Noida ad group: 61 clicks (48%), ₹745 (42%), 0 leads.
- Bursts (normal hour = 1–4 clicks across whole account):
  - 16 Dec 1–2 pm: 21 GN clicks in 2 h (9 old arm 1 pm, 12 new arm 2 pm), ₹283. Visible search term only "speech therapy in greater noida" (3).
  - 17 Dec 5 pm: 15 GN clicks in 1 h (new arm), ₹157. Search terms that day: "speech therapist in greater noida west" 10 clicks ₹126 (new term; earlier block on "best…" didn't cover it).
  - 18 Dec 11 am: 6 GN clicks (old arm), ₹132; searches hidden.
- 16 Dec 4 pm: 3 GN clicks for ₹1.02 → likely already filtered/credited by Google.
- Pattern = same as 7/11/14 Dec: GN only, single hour, many clicks, 0 contacts.
- 19 Dec 3:36 pm owner screenshot (Invalid clicks 16–19 Dec): 8 invalid vs 126 valid (5.97%); by day 3 / 1 / 3 / 1 (18 Dec 10.3%). So Google filtered only ~8 of ~42 burst clicks; the rest were charged as valid. Include 16–18 Dec in next invalid-click request (~14 Jan, within 60 days).
