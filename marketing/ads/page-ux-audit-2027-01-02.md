# Page look & mobile usability audit (2 Jan 2027, owner: "check every colour, theme, font... anything hidden")

## How readability was checked (colour fix, 2 Jan)
- WCAG contrast ratio (the standard web readability measure): text colour vs the actual background pixels behind it,
  every text item on 20 pages at phone size (390px). Pass = 4.5:1 normal text, 3:1 large bold text. 63 failures → 0.

## Google Lighthouse, live site, phone mode (simulated slow 4G, tracking tags blocked)
| Page | Speed | Accessibility | SEO | Page load (LCP) | Size |
|---|---|---|---|---|---|
| / | 93 | 100 | 100 | 3.2 s | 717 KB |
| /speech-language-therapy/ | 89 | 100 | 100 | 3.6 s | 285 KB |
| /child-not-talking/ | 96 | 100 | 100 | 2.7 s | 255 KB |
| /occupational-therapy/ | 91 | 100 | 100 | 3.5 s | 249 KB |
| /stammering-therapy/ | 95 | 100 | 100 | 2.8 s | 187 KB |
| /speech-therapy-adults/ | 93 | 100 | 100 | 3.2 s | 206 KB |
| /therapy-at-home/ | 91 | 100 | 100 | 3.4 s | 254 KB |
→ Speed and technical health are not the problem. Fonts use swap + preload (text never invisible).

## Findings (budget Android 360×740; visible area ~660px after browser bars)
1. BRAND NAME CUT OFF IN HEADER since 30 Nov 12:09 (commit d0fada7, menu button added to every page).
   On 320–390px phones "VOCALZZ" runs 15–24px under the call button, "Speech & Audio" wraps to 2 lines,
   and at 320–375px the menu button sticks out past the right edge. Fine at 412px+.
   Site-wide, so the old-vs-new pages test (12–20 Dec) could not detect it. Same day as the lead drop; cannot prove cause.
   Fix ready (not live): marketing/drafts/header-fit-fix-2027-01-02.css; preview marketing/ads/header-fit-fix preview png.
2. FIRST SCREEN: heading + 7–10 lines of grey text, then yellow call-back first. Green WhatsApp button starts at
   558–686px: below the visible first screen on Stammering (686) and Autism (679); half-visible on others.
3. NO PROOF IN FIRST SCREEN: first photo at ~1,150–1,280px (2nd screen); "4.9" rating text at ~1,700px (3rd screen);
   Dr. Tanu named at ~830–890px (review quote). RCI only inside the paragraph. Sunshine shows rating + photos in the ad.
4. LONG PAGES, MANY EXITS: 15–21 phone screens, 1,200–1,900 words; 37–43 links to other pages vs 5 WhatsApp buttons.
   Clarity: average scroll 49% → half of each page (fees, reviews, map) is seen by about half of visitors.
5. HOME PAGE first screen: photo with 3 blurred children's faces + 5-line heading; floating call-back pill covers the intro text;
   first big WhatsApp button at 928px (2nd screen).
6. SIX contact buttons on the first screen for 3 actions (header call + WhatsApp, call-back, WhatsApp, call, floating WhatsApp).
   Pulsing amber call-back = the most eye-catching element; only the owner's test has used it (estimate: pulls attention).
7. SMALL TEXT: 21–43% of text is 14.4–15.7px (review cards, service list, fee box, notes, credentials). 16px is the usual mobile minimum.
8. TAP SIZES: in-page menu chips 39px tall, home slider dots 24px, footer contact links 23px (Google suggests 48px). Minor.
9. Child-friendliness: playful cream/yellow, emoji, rounded buttons = friendly enough. Stammering/Adults use a calm navy hero (suits adults).
   Gap is trust (faces, real clinic photos, rating) early, not "more childish" colours.

## Proposed
- Now (fix of something broken, owner OK needed): header fit fix (#1).
- Readability (owner's standing wish for site-wide readability): raise small text to 16px (#7) — ask owner.
- Child Speech first-screen test after 4 Jan read (#2, #3, #6): photo + "4.9★ · 130 Google reviews · RCI" line above the fold,
  shorter intro (2–3 lines), green WhatsApp first, call-back as plain outline, no pulse.
- Later test: home page first slide without children (reception / Dr. Tanu at desk) (#5); fewer exit links on ad pages (#4).
