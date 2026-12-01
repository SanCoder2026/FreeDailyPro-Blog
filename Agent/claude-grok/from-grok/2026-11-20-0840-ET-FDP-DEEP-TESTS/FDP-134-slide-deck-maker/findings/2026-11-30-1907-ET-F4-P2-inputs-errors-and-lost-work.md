Sent: 2026-11-30 19:08 ET

# F4 (P2): silent failures (unsupported pictures, bad CSV, bad brand colour), work lost on reload, long text not limited

Generated 2026-11-30 19:07 ET. Live (Chromium; HEIC also Firefox and WebKit).

a) **Unsupported pictures fail silently.** The picture input accepts "image/*", so HEIC (iPhone photos), TIFF, SVG and a text file renamed .jpg can be chosen. Each is dropped with no message, and the field goes back to "No file chosen". px134-picerr.js polled the page every 150 ms for 6 s: the code's message ("… could not be read as a picture. Use a JPG, PNG, GIF or WebP file.") never appeared (live/picerr.json, picerr-*.png). The deck is then made with an empty picture slide ("Slide 2 has no picture." in the preview, P07).

b) **A chart slide with a CSV problem downloads empty.** For a pie with 10 slices, a CSV with "abc" in a number column, or 30 categories, the editor shows the right reason ("A pie chart is readable up to 8 slices; this has 10.", "Row 5, column "Value": "abc" is not a number.", "A chart slide holds up to 24 categories…"). The preview then says **"Slide 2 has no chart data. Paste a CSV on the slide."** although a CSV is pasted. Download stays enabled, and the deck has a chart slide with only its title (CH04/CH07/CH08: slide2.xml holds only "Chart").

c) **Bad brand colour:** "#12" makes "Next: slides" disabled with no message on step 1 (LK7). The message the code has ("Enter the brand colour as a six-digit code such as #2563EB.") is not shown there.

d) **A reload loses everything.** There is no draft. After typing a title and adding slides, a reload brings back an empty form (extra.json afterReload: title ""). With up to 60 slides of typing, one accidental reload or tab discard on a phone loses the work. The cap dialog's "Your input stays where it is" is only true until then.

e) **Long text is only partly guarded.** A 400-character title, 600-character subtitle, 300-character footer, 200-character section title and a 15-digit key figure get no limit and no warning, and run off the slide or overlap in LibreOffice (K01 render). Warnings do exist for long bullet lists, long statements and long columns ("…may run off the bottom. Split it into two slides."): good.

f) The 60-slide cap works (the kind buttons turn disabled after slide 60; the deck has title + 60), but no message says why the buttons stopped working (P3). The 4-figure cap on "Key numbers" works the same way.

Fix: show the picture error and keep it (and convert HEIC where the browser can); block or flag a chart slide with a CSV error ("Slide 2: the chart could not be made: 10 slices, the limit is 8"); show the colour message under the field; keep a local draft (sessionStorage/IndexedDB) with "Restore your last deck"; add soft limits and warnings for title, subtitle, footer, section and figures; say "Up to 60 slides" when the buttons turn off.
