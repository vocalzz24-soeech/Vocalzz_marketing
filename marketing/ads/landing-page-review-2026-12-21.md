# Landing page rating review, 21 Dec 2026 (night, after the 9 complete pages went live ~7 pm)

Source: Windsor google_ads keyword QS 15-21 Dec (main campaign) + live-page audit (Playwright, 390px) + text analysis of public/.

## Google rating today (still reflects OLD pages; "historical" = same)
- ONLY Above average: home page (/) via brand keyword "vocalzz" (navigational search, not comparable).
- Every service page: landing page BELOW AVERAGE on every keyword with a score.
- QS fits the model 1 + LP(0/1.75/3.5) + expCTR(0/1.75/3.5) + adRel(0/1/2) on all 9 checked keywords.

| Page (ad group) | Top keywords (QS) |
|---|---|
| /speech-therapy-adults/ (Adults) | voice therapist near me 7, speech therapy for adults 7, voice therapy 4 |
| /stammering-therapy/ | stammering treatment 7 |
| /therapy-at-home/ | speech therapy at home 5 |
| /speech-language-therapy/ (Child Speech) | speech therapist noida 5, speech therapy noida 5, speech therapist near me 4, speech therapy near me 3, speech therapy centre 2 |
| /occupational-therapy/ | occupational therapy noida 5, sensory integration therapy 3, occupational therapist near me 1 |

## Technical checks on the live pages: all fine
First content 0.3-1.0 s; 127-234 KB; no sideways scroll; AdsBot-Google and AdsBot mobile get 200; robots.txt allows all; no redirects; HTTPS; privacy link, address, hours, phone, map, schema on every page; old -a pages are noindex.

## Possible blockers found
1. "voice therapist near me" (49 impr, biggest Adults keyword) and "voice therapy" go to /speech-therapy-adults/, which never says "voice therapist"; /voice-therapy/ exists. Proposed test: send voice keywords to /voice-therapy/.
2. Shared blocks: unique text per page = OT 37%, at-home 43%, adults 45%, stammering 48%, late talkers 49%, child speech 60%, home 92%. OT page (lowest unique text) has the lowest scores. Plausible drag, not proven.
3. Low-scoring keywords are held down mainly by ad relevance / expected CTR (ad text), not only the page: occupational therapist near me (all 3 below), speech therapy centre (CTR below), speech therapy near me (ad relevance below).
4. Child Speech page is child/autism-led while its biggest keywords are generic (speech therapist noida / near me). Medium risk.

## Expected QS if landing page moves Below -> Average (likely) / Above (possible)
voice therapist near me, speech therapy for adults, stammering treatment: 7 -> 8-9 / 10
speech therapist noida, speech therapy noida, occupational therapy noida, speech therapy at home: 5 -> 7 / 8-9
speech therapist near me 4 -> 6 / 7; speech therapy near me 3 -> 5 / 6; sensory integration therapy 3 -> 5 / 6-7
speech therapy centre 2 -> 4 / 5-6; occupational therapist near me 1 -> 3 / 4-5 (needs ad text too)
Timing: 1-3 weeks; slower at ~17 clicks/day. Check in the 3-day QS reports.
