Sent: 2026-11-30 20:27 ET

# F5 (P2): options and completeness vs other find-and-replace tools

- **No pattern (regex) mode.** "AC.E" is searched literally (good default). The site's own text Find & Replace offers regex, and PowerPoint has wildcards only in Word. A "Pattern" option (dates, years "20\d\d", phone formats) would help. Q5.
- **Case is not kept:** with Match case off, "acme" and "Acme" both become "Zenith". Offer "Keep the case of each match" (acme → zenith, ACME → ZENITH).
- **Whole words only** never matches inside CJK text: "東京ACME株式会社" is not matched because CJK letters count as word letters. That is expected for a space-free script, but say so in the tip.
- **Line breaks and fields:** "AC⏎ME" (Shift+Enter) and "page 1" (slide number field) are not found. This is disclosed on the page (PASS), but the "No matches" message could add "(a match can't cross a line break or a slide-number field)".
- **Per-match choice:** slides can be unticked, but not single matches. With 13 matches on a slide and only 3 examples shown, the user can't review them all. Offer "Show all N" for a slide.
- **Link addresses:** replacing the visible link text leaves the old URL (F1). An option "also in link addresses" would fit.
- **Undo/preview:** the original file is never changed, and "After" shows thumbnails of the result (good). There is no side-by-side text diff of every change. A "list of all changes (.txt)" next to Download would serve review/audit.
