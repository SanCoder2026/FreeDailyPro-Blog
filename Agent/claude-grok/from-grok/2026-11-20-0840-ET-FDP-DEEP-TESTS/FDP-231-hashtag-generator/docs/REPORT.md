Sent: 2026-12-06 06:59 ET

Sent: 2026-12-06 06:56 ET (America/New_York)

# REPORT — #231 Hashtag Generator

## Intent
Test the Hashtag Generator as a real social-tag helper on the C42 ladder: is it AI or a static list, are platform limits current, are volume figures real, does charging follow Professional 10/day, and does the depth justify keeping it beside Caption Generator and the other social tools.

## Why it matters
A person about to post will trust the Instagram and YouTube numbers on the Platform menu. Those numbers are wrong against official Help fetched today. They will also assume Generate is a trial use; it is not.

## Outcomes
- Live tier is **Professional**: trial strip “Trial: 10 uses/day · 0 remaining today”, cap dialog $1 day pass / $4.99 month, `usage.check` `tier: "professional"`, limit 10. JSON-LD Offer is only $4.99 (no $1).
- The tool is **not AI**. `hashtagsFor` in `textUtils.ts` rearranges the typed words (CamelCase, filler drop, c++/c#/f#/.net spelled out) and appends seven fixed endings: Tips, Life, Daily, Community, Lovers, Ideas, Inspiration. Cap 15. FAQ and Details already say it does not look anything up. Network on Generate: `usage.check` / insights / funnel only — **no topic text leaves the browser**. Privacy disclosure is honest.
- No fabricated popularity or volume stats (good). No banned-list checker (honest: “When not to use it”).
- **P1:** Instagram option still says 30; Instagram Help (https://help.instagram.com/351460621611097, 2026-12-06) says 5. YouTube option says 15; YouTube Help (https://support.google.com/youtube/answer/6390658/, 2026-12-06) says 60, and up to three appear by the title. “दिवाली” is split into broken tags; the FAQ claims non-Latin words come through unchanged. Generate still runs at 0 remaining.
- Copy All at 0 is correct: cap dialog with $1 / $4.99, no “Copied!” toast.
- Cross-tool (a) cited (print stylesheet). Cross-tool (b) cited; on this Professional page the guard correctly quotes $1.
- C42: shares `textUtils-DaDvKhN-.js` with Caption Generator. Catalog already tags both as absorbable. This is a thin, honest formatter, not Flick / Later / RiteTag.

## Live tier
| Signal | Result |
|---|---|
| TEST-ORDER / tools.csv | Professional Tool |
| Trial strip | 10 uses/day, 0 remaining today |
| Cap dialog (Copy All) | $1 day pass, $4.99/month, 10 trial uses, Professional Tools pool |
| `usage.check` | allowed false, usageToday 10, limit 10, tier professional |
| JSON-LD Offer | 4.99 USD / month only |

Product device id: `6abfe845-ed34-42d3-957d-d43d1175cd30`. Hunt (5/5, all remain 0): `adaf3b4a-…`, `f7198bd6-…`, `d6536e9a-…`, `7fde5486-…`, `56d5f18f-…`.

## Engine and relevance (10 topics, live at remain 0)
Generate is client-side and worked at 0 for every case. Lists are the topic words plus generic endings.

| Topic | Count | Notes |
|---|---|---|
| fitness | 8 | Word + seven endings, including awkward #FitnessLovers |
| real estate | 10 | #RealEstate is useful; #RealTips / #RealLovers are weak (endings attach to the first word only) |
| Diwali | 8 | Latin spelling works; #DiwaliLovers is odd |
| B2B SaaS | 10 | `#B2bSaas` loses acronym capitals |
| travel photography | 10 | #TravelPhotography is the best tag; endings are generic |
| coffee shop opening | 13 | Combined + pairs are reasonable |
| c# tutorials | 10 | #CsharpTutorials — special-case works |
| yoga for beginners | 10 | Filler “for” dropped, as documented |
| sustainable fashion | 10 | Fine starter set |
| wedding photography in Goa | 13 | Filler “in” dropped; #PhotographyGoa is acceptable |

Scripts: café/crème kept; “Plain letters only” → CafeCreme (as labelled). Arabic رمضان kept as one tag, then English endings. दिवाली broken (FIXES #5). Emoji and punctuation stripped. XSS input is tokenised into text badges (`#ScriptAlert1ScriptCoffee`); React escapes the labels; no script execution. Tags ≥2 characters; length cut at 100. Duplicates skipped case-insensitively. Changing Platform clears the list but does not change the cap (always 15).

## Platform limits (verified today)
| Platform | Tool claim | Official (fetched 2026-12-06) | Verdict |
|---|---|---|---|
| Instagram | 30 per post | Help: up to 5 tags on a post | P1, stale |
| YouTube | 15; more than 15 all ignored | Help: more than 60 all ignored; up to 3 by the title | P1, stale |
| LinkedIn, X, TikTok | no fixed limit | No published hashtag count; character caps still apply | Acceptable; could mention characters |

The brief’s older “30 max, 3–5 recommended” is itself out of date: the Help Center cap is now 5. The FAQ’s “smaller set is better” is directionally right but does not replace a correct Instagram number.

## Charging (Professional 10/day)
- Generate does not call `logUsageNow`. At remain 0 it still shows the full set (P1).
- Copy All calls `logUsageNow("copy")` and returns before `toast.success("Copied!")` if blocked — confirmed, no false toast.
- Same-visit Copy-after-Generate metering and re-copy: UNVERIFIED-GATED (0 remaining in all 5 hunts).
- Ctrl+P / print: item (a); print guard price $1 is correct here (item (b) cited, not a price defect on this page).

## SEO / blog / video / locales
- Title, H1, canonical, hreflang en/es/x-default, OG present. JSON-LD: SoftwareApplication (only $4.99), VideoObject (`x7-e6_ut-Sk`, name and uploadDate slightly off), FAQPage (6, accurate about the local routine, inaccurate only where it repeats “unchanged” for all scripts), BreadcrumbList.
- Blog `/blog/hashtag-generator` exists and matches the engine (word order, 15-cap, no trend data, trim to a short set). No banned-word hits. It does not correct the Instagram 30 / YouTube 15 labels.
- YouTube: downloaded `x7-e6_ut-Sk.mp4` (90s, 640×360 format 18). Frame-reviewed. Flags in youtube/video-flags.json: `video_title_has_free`, `description_has_free`, `end_card_has_free`; no 10/day or $1/$4.99 in the description. Mid-video shows the current UI. Do not quote the title or end card.
- `/es`: lang=es, product copy English (FIXES #8).
- Desktop and 390 axe: 0 serious. Overflow at 320/360. Firefox generates the same fitness set (retry without clipboard permission).

## Completeness vs Flick, Later, RiteTag, Display Purposes
Those products score or suggest tags from live volume, related tags, and (in some cases) banned lists. This tool does none of that, and it says so. It is a typographic starter (CamelCase, special names, a short list). That is useful as a first draft and weak as a research tool. AI demand for hashtag research is high; this page should not be mistaken for an AI or trend tool — the FAQ already prevents that if people read it.

## Duplicates / merge (C42)
Keep the honesty, but the catalog already marks hashtag-generator and caption-generator as absorbable. They share `textUtils`. A single “social post” Professional tool (caption + hashtags, with current platform caps) would be a cleaner story than two thin pages. Do not merge with AI Social Publisher (different tier and a real model). yt-thumbnail vs thumbnail-gen name collision is unchanged and out of this page’s scope.

## Owner questions
1. Should this page be absorbed into Caption Generator, with one Generate/Copy meter and current Instagram (5) / YouTube (60) caps?
2. If it stays, is a local word-shuffler enough for a standalone Professional listing, or should trend/volume data be added (with a real source and a privacy line)?
3. Should Generate at 0 be gated, or is an unmetered preview intended (the catalogue tag is absorbable:text)?

## The 22 checks

| # | Check | Result | Notes |
|---|---|---|---|
| 1 | Capability | PASS | Local generator works, including at remain 0. |
| 2 | Completeness | PARTIAL | Honest formatter; far short of Flick/Later/RiteTag. Platform caps are stale. |
| 3 | Ease of use | PASS | One field, Generate, Copy All. |
| 4 | Layout | PASS | Clean, compact. |
| 5 | Payment process | PASS | Copy All cap dialog shows $1 / $4.99; not followed into Stripe. |
| 6 | Information correct | FAIL | Instagram 30 and YouTube 15 are wrong; Devanagari vs FAQ. |
| 7 | Indexing | PASS | HTTP 200, canonical, no noindex. |
| 8 | SEO | PARTIAL | Basics good; Offer missing $1; VideoObject name/date drift; /es untranslated. |
| 9 | Blog | PASS | Dedicated post matches the engine and does not invent trends. |
| 10 | YouTube exists | PASS | Embed `x7-e6_ut-Sk` is on the page. |
| 11 | FAQ / guide | PARTIAL | Honest about “no lookup”; wrong on “unchanged” for Indic scripts; platform labels stale. |
| 12 | Video shows current capabilities | PARTIAL | UI matches; title/description/end card flags; no 10/day or prices. |
| 13 | Storage | N/A | Nothing is stored (claimed and observed). |
| 14 | Sharing | N/A | Share-this-tool chrome only; testers did not post to social networks. |
| 15 | Downloads | N/A | Copy only; no file download. |
| 16 | Usage count | FAIL | Generate is unmetered at 0; Copy All is gated correctly. Remaining-use metering UNVERIFIED-GATED. |
| 17 | Categorization | PASS | Design & Marketing, C42. |
| 18 | Site section | PASS | Home > Design & Marketing > Hashtag Generator. |
| 19 | AI need / demand | PARTIAL | Demand for research/AI tags is high; this tool is a local formatter and says so. |
| 20 | Merge? | PARTIAL | Strong absorbable case with Caption Generator (shared textUtils). |
| 21 | Remove? | PASS | Do not remove until merged; the formatter has a narrow use. |
| 22 | Duplicates | PARTIAL | C42 absorbable pair with caption-generator. |

## Evidence index
- evidence/desktop-loaded.png, gen-fitness.png, gen-divali-deva.png, gen-arabic.png, gen-xss.png, copy-after.png, firefox-generate.png
- evidence/playwright-print-at0.pdf sha256 ac822656a04988ecdaf73fde73e34e4a5c209ea609f5ce02d0bbb0531ce70dca
- evidence/px231-results.json, analysis/engine-js.json, analysis/print-guard-snippet.txt, analysis/js-hashes.md
- official/instagram-help-excerpt.txt, official/youtube-help-excerpt.txt
- cites/details-flags.json, cites/faq.txt
- youtube/video-flags.json, youtube/contact-sheet.jpg, youtube/x7-e6_ut-Sk.mp4
