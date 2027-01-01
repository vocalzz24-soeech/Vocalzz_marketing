# Ranking & landing-page health audit (2 Jan 2027, owner: "any other metric... leave no stone unturned")

## Technical checks (all on the live site) — ALL PASS
- Google robots: robots.txt allows everything; pages return 200 + full content to AdsBot-Google, AdsBot-Mobile and Googlebot user agents (no Cloudflare block).
- Ad final URLs (36 active ads): all point straight at the page with trailing slash → 200, no redirect. With ?gclid=…&gad_source=1 → 200.
- http → https and www → non-www: single 301. No-slash URLs → 307 to slash version (no ad uses them).
- Crawl of 86 internal URLs (pages + images/CSS/JS): 0 broken links, 0 errors.
- Every page: 1 H1, self-canonical, no accidental noindex; lang en-IN; mobile viewport; valid JSON-LD (MedicalClinic, MedicalWebPage, FAQPage, Article, Breadcrumb); no duplicate titles; images have alt text.
- Old test pages (-a) and hidden preview folders: noindex (no duplicate-content risk). /behavioral-therapy/ → 301 to /autism-therapy/.
- No pop-ups on load (call-back form opens only on tap). HTTPS, security headers OK.
- Lighthouse (phone, slow 4G): speed 89–96, accessibility 100, best practices 96–100, SEO 100.
- Minor: sitemap lastmod all 22 Dec (pages changed 2 Jan); a few titles/descriptions longer than Google shows (audiology 92 chars, some blog posts).
- Not checkable from here: real-user speed (PageSpeed API quota), Search Console indexing/positions, GA4.

## Google Ads quality score parts (25 Dec–1 Jan, Windsor)
- Landing page experience: BELOW AVERAGE on every rated non-brand keyword (unchanged since 10 Dec);
  ABOVE AVERAGE for brand (vocalzz, vocalzz noida → home page, QS 8).
  → Google can reach and read the pages fine; it rates the service pages less useful than competitors' pages for those searches.
- Ad strength: several ads only "Average" (all Adults ads, Autism, Late Talkers v3, OT v3, Home v3, 2 Stammering).

## Keyword ↔ page wording gaps (biggest-spend keywords)
| Keyword (7d spend) | Page | Gap |
|---|---|---|
| speech therapist noida (₹159) | /speech-language-therapy/ | "therapist" not in title or heading (page says "therapy") |
| speech therapy centre (₹157+69, QS 3–4) | same | "centre" not in title, heading or first screen |
| speech therapist near me (₹202) | same | "therapist" not in title/heading |
| occupational therapy noida (₹326) | /occupational-therapy/ | title/heading say "Therapist", not "Therapy" |
| speech delay treatment (QS 5) | /child-not-talking/ | "treatment" only once, not in title/heading/first screen |
| speech and swallowing therapy (₹124+40) | /speech-therapy-adults/ | phrase not on page; "swallowing" not in title/heading |
| adult speech therapist (₹144) | same | not in title/heading/first screen |
| autism treatment (40 views) | /autism-therapy/ | word "treatment" not on the page at all |

## Metrics the owner can send (I cannot reach them)
1. Search Console → Pages (indexing): indexed vs not indexed + reasons.
2. Search Console → Performance, last 3 months, Queries and Pages tabs (clicks, impressions, CTR, average position).
3. Search Console → Core Web Vitals (mobile) + Manual actions + Security issues.
4. Google Ads → Insights and reports → Landing pages: "Mobile speed score" and "Mobile-friendly click rate".
5. Clarity (since 25 Dec night): custom events tap_whatsapp / tap_call / callback_open counts.
6. GA4 → Reports → Engagement → Pages and screens: views, average engagement time, engagement rate per page.
Option: connect Search Console + GA4 in Windsor so these can be pulled daily.
