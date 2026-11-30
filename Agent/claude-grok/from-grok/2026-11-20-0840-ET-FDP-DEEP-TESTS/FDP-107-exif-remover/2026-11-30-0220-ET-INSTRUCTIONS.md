Sent: 2026-11-30 02:20 ET

Sent: 2026-11-30 02:20 ET

# INSTRUCTIONS

- **Brief (Santosh, 1:06 AM ET Nov 30):** deep-test #107 exif-remover. It's a privacy tool, so it's P0 if GPS or identifying data survives while the page claims it was removed. Check:
  - every kind of metadata, with ExifTool before and after;
  - orientation;
  - batch and ZIP;
  - re-encoding vs lossless;
  - clean, corrupt and renamed files;
  - uploads;
  - overlap with #102/#103;
  - trial charging.
- **Interruption:** the run was interrupted at about 1:56 AM ET Nov 30, while the WebKit/Firefox-untick/iPhone subsets were running. Work resumed from /workspace/deep/107-exif-work. Finished steps (corpus, Chromium/Firefox runs, analysis, charging, privacy, batch, matrix, video, blog, Quick Buy) were not repeated. The resumed part covered docs, the remaining engine checks and packaging. The queued 9-file WebKit corpus, the Firefox/WebKit untick subsets and the iPhone 13 run stalled because fresh WebKit profiles almost always started at 10/10 (pooled counter). They were stopped and replaced by one-page engine runs (scripts/px107-engine.js) in Firefox and WebKit. **iPhone 13 emulation was not run.** The matrix covers iPhone SE/14 Pro Max and iPads for layout only.
- **Work folder:** /workspace/deep/107-exif-work (`.OWNER` marker). Large files are excluded from the zip and listed with sha256 in evidence/MANIFEST-excluded.json. Rebuild them with scripts/make107.py.
- **Test data:** all identifying values are made up. GPS points at Liberty Island (public). Pictures come from the scikit-image astronaut sample, plus ExifTool's own tiny test images (Canon, Apple, GoPro, FLIR, Photo Mechanic, FotoStation, AFCP, IPTC, XMP, Extended XMP, PNG, WebP, TIFF), which carry the ExifTool authors' sample values. MPF, Samsung, motion-photo and JFXX files are replicas of documented layouts, not files from real phones (see F1 "Realism").
- **Constraints kept:** guest only; stopped at the Quick Buy email field, Stripe and Google sign-in; no card; no ad clicks; no API/MCP testing; no site changes; device id, Stripe/OAuth params and UUIDs redacted.
- **Severity rules:** OWNER-DECISIONS.md (per-page-load charging and saving at 0 uses are P1) plus this brief's P0 rule.
- **How to read this package:**
  - REPORT.md, then PRIORITIES.md, then findings/ (one page per issue).
  - REPRODUCE.md has the commands; test-cases.md lists the reusable cases.
  - evidence/:
    - analysis: strip-*.json, extract/hidden-images-sheet.jpg;
    - json: live runs;
    - results: cleaned outputs;
    - cases: screenshots;
    - testfiles: the corpus, small ones only;
    - page: HTML, text, JSON-LD, JS chunks, blog;
    - video: frames, info;
    - matrix.
- **Retest after a fix:** rerun steps 2–3 of REPRODUCE on J05–J11, X09, P02 and W02 and check that the output has no Samsung/MPImage/JFXX/IPTC2/trailer tags and that `grep -a 40.6892` finds nothing. Rerun `download` and `thumb` for charging.
