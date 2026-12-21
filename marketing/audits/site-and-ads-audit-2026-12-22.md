# Full website + Google Ads audit, 22 Dec 2026 (night, after all pages and ads went live)

Owner asked: check every live page and every ad for anything that could hold back landing-page ranking (Google Ads quality and Google search). Online stammering campaign/pages excluded (owner).

## How it was checked
- Crawled all 23 sitemap pages + the 5 old "-a" test pages + hidden online pages on the LIVE site: status, redirects, title/description length, H1, canonical, robots, structured data, alt text, image sizes, wording rules, phone/WhatsApp links. 94 internal links and images checked.
- Google Lighthouse (mobile) on home + 7 main landing pages (built files served locally with compression; identical to live, checked byte for byte).
- Unique-text share of the 9 service pages (8-word shingles, header/footer removed).
- Google Ads (Windsor): all 37 ads in enabled ad groups of the 3 live campaigns (text, approval, ad strength, final URL), 281 enabled keywords with Quality Score parts (last 30 days), all assets with activity (sitelinks, callouts, price), campaign spend last 7 days.

## Results: website
| Check | Result |
|---|---|
| Mobile speed (Lighthouse) | 95–99; LCP 2.0–2.8 s; layout shift 0; TBT 0–150 ms (Google tag + Clarity not loaded in the test, so real TBT a bit higher) |
| SEO score | 100 on all 8 tested pages |
| Accessibility | 100 (96 on stammering, voice, adults: grey note text contrast 4.45, needs 4.5) |
| Pages | all 200, one H1 each, canonical correct, structured data valid, no broken links or images |
| Redirects | old WordPress + behavioural addresses → 301 to the right page |
| Hidden pages | -a pages, online, lab, files: noindex ✓ |
| Contact | 139 WhatsApp + 113 call links, all +91 99106 71188 |
| Wording | no ₹600, ₹9,500, ABA, behaviour therapy, physio, Parkinson's, old phone, help@; "cure" only in honest FAQ answers |
| Internal links | every service page linked from all 22 public pages |
| Unique text | speech 66%, autism 59%, adults 55%, OT 51%, stammering 50%, late talkers 48%, home 48%, voice 45%, **special education 29%** |

Issues found:
1. **http://vocalzz.com is NOT redirected to https** (Cloudflare serves 200 over http; "Always Use HTTPS" off). Canonicals point to https, so the ranking effect is small, but http visitors see "Not secure". Owner fix: Cloudflare → SSL/TLS → Edge Certificates → Always Use HTTPS = On.
2. **Greater Noida page is the weakest page**: H1 "Speech therapy that fits your family" (no "Greater Noida"), title 90 chars, 655 words, no photos, old design (owner kept it unchanged on 10 Dec). Its ad groups are paused now. Recommend: upgrade to the complete-page design before Greater Noida ads restart.
3. **Special education page: only 29% of its text is its own** (rest is the shared blocks). Organic only (no ad group). Recommend ~400 words of its own (dyslexia, learning difficulties, school support, how sessions run, FAQs).
4. Home page: Google description 205 chars (cut at ~155), title 81 chars, no share image (og:image). Also no og:image on About, Contact, Services, Blog, Audiology, Greater Noida, blog posts.
5. Sitemap + footer link to /privacy.html, which 307-redirects to /privacy.
6. Home clinic structured data has no image, map coordinates or price range (recommended by Google for local businesses).
7. Grey note text contrast on stammering, voice, adults pages (4.45 vs 4.5).
8. Blog index title "Parent Tips on Speech, Learning & Behaviour": "Behaviour" could read as behaviour therapy (owner rule). Optional rename.
9. www.vocalzz.com: https www → 301 to https://vocalzz.com (same page) ✓. Plain http://www could not be tested from here (no response through the proxy); Always Use HTTPS covers it.

## Results: Google Ads
- All 37 live ads APPROVED. Text follows the rules: ₹399 / ₹633, RCI, 4.9★ 130 reviews, ex-Fortis & BL Kapoor; no ₹600, behaviour, ABA, hearing promotion or cure promise. "Speech therapist & audiologist" (Dr. Tanu's credential) is fine.
- Every ad's final URL is the matching page and loads directly (200, no redirect).
- Price asset: ₹399 consultation, ₹633 per session (APPROVED_LIMITED = normal for health). Callouts and sitelinks approved.
- [Old pages] trial: no spend since 20 Dec (experiment ended) ✓. Hearing ad groups paused ✓. Greater Noida ad groups paused.
- Ad strength: GOOD/EXCELLENT on 9 ads, AVERAGE on 9 (autism, stammering, adults, OT, home, late talkers), PENDING on 2 new Voice ads.
- **Landing page experience = BELOW AVERAGE on almost every keyword that has a rating** (e.g. speech therapist noida ₹1,368, speech therapy near me ₹760, speech therapist near me ₹710, OT noida ₹704, speech therapy greater noida ₹738; 30 days). These ratings were built mostly on the OLD pages; the new pages went live 21 Dec and Google refreshes this over 1–3 weeks. Re-check ~5 Jan.
- Lowest Quality Scores: occupational therapist near me QS 1 (₹421), speech therapy centre QS 2 (₹642), speech therapy near me QS 3 (₹760), speech therapist near me QS 4 (₹710). Expected CTR and ad relevance are also below average on some of these. Re-check with the landing page rating on ~5 Jan before any change (test rule).
- Sitelink "Speech Therapy Services" opens the Greater Noida page (text does not match the page). Check where it is attached; rename or repoint.
- Sitelink "Speech Therapy Mistakes" exists twice (two asset IDs). Harmless.
- New autism callouts/sitelinks not yet in the report data (sync delay); checked when created.
- Search Console is not connected to Windsor, so indexing and search rankings can't be checked from here.

## Suggested order
1. Owner (1 min): Cloudflare Always Use HTTPS = On.
2. Claude, with owner OK (small, safe): items 4–8 above.
3. Owner decision: upgrade Greater Noida page; add own content to special education page.
4. ~5 Jan: re-check landing page experience + Quality Score after the new pages have been live 2 weeks; then decide any ad experiment.
5. Check the "Speech Therapy Services" sitelink attachment.

## Still open after the audit (on record, 22 Dec, so nothing comes as a surprise at the ~5 Jan re-check)
Page side: all known basics done (speed, mobile, titles, schema, content, photos, trust, internal links, wording rules).
Known levers still open:
1. Owner: Cloudflare "Always Use HTTPS" = On.
2. Low-QS keywords (OT near me QS1, speech therapy centre QS2, speech therapy near me QS3, speech therapist near me QS4): test tighter ad groups / ads after the map card test ends 10 Jan (one experiment at a time).
3. 9 ads at AVERAGE ad strength: improve through a test after 10 Jan.
4. Image assets from the clinic photos: images on/off test after 10 Jan.
5. Clarity recordings / scroll depth on ad landing pages: watch where parents leave.
6. Search Console not connected to Windsor: connect so indexing and search positions can be watched.
7. Sitelink "Speech Therapy Services" → Greater Noida page: check where it is attached.
Google search ranking (separate from the Ads rating): more Google reviews, Business Profile services/posts, matching directory listings (Justdial, Practo), links from other sites, and time (new pages usually 4–12 weeks).
Outside our control: Google's own measurement and its lag, competitors' bids and pages, how parents behave on the page.
