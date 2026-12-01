Sent: 2026-11-30 20:58 ET

# F1 · P1 · A control character in a deck's file name produces an unopenable merged file

Generated 2026-11-30 20:57 ET. Engines: Chromium, Firefox, WebKit (identical). **One real, charged download** (WebKit, about 20:38 ET).

## What happens
- When the first deck has sections, each later deck becomes one new section **named after its file name**.
- The name is escaped for `& < > "` (`et()` in MergePowerPoint), but **control characters are not removed**.
- A file named `D7-ctrl<U+0007>name<&>"q".pptx` writes `<p14:section name="D7-ctrl^Gname&lt;&amp;&gt;&quot;q&quot;" …>` into ppt/presentation.xml.
- U+0007 is not allowed in XML 1.0, so:
  - lxml: `invalid character in attribute value, line 2, column 3942`;
  - python-pptx: XMLSyntaxError (cannot open);
  - LibreOffice: conversion fails, and the file does not open at all;
  - desktop PowerPoint: not checked (no PowerPoint on the box). A repair prompt or refusal is expected (rerun row).
- The page shows a normal After panel ("D1-alpha-merged.pptx · 8 slides") and charges the use.

## Evidence
- evidence/results/A-webkit/out/…m-ctrl-D1-alpha-merged.pptx (real; `cmp` = its *sim*)
- evidence/results/{C-chromium,A-firefox,A-webkit}/blobs/…m-ctrl.sim.pptx
- evidence/analysis/ana138.json (error entries); evidence/analysis/lo (no PDF produced for m-ctrl)

## How likely
Control characters in file names are rare but real: macOS/Linux allow them, and names that come from email subjects, web downloads or scripts can carry them. Tabs and other C0 characters behave the same. The same class of bug was found in #137 (replace text).

## Fix
- Strip XML-invalid characters (C0 except \t\n\r, U+FFFE/FFFF, lone surrogates) from section names, and better from every string written into XML.
- Validate the merged XML before offering Download, and never charge for a file that fails validation.
