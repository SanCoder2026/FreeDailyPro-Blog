Sent: 2026-11-30 00:24 ET

Sent: 2026-11-30 00:24 ET

# INSTRUCTIONS: how this package was produced, and how to use it

- **Brief (Santosh, 11:51 PM ET Nov 29):** deep-test #105 ai-image-upscaler (C16). Cover:
  - real AI vs resampling (bicubic and Real-ESRGAN baselines, PSNR/SSIM, visual crops) at 2x and 4x on faces, text, line art and photos;
  - large inputs and output limits, transparency, JPG/PNG/WebP, corrupt and renamed files;
  - processing time on mobile;
  - privacy first (does the image go to a server, Cloudflare or xAI; disclosure; storage);
  - trial charging per new result vs per page load;
  - AI demand (check 19) and the C16 sibling (image-quality-enhancer) for duplicates and merging.
- **Work folder:** /workspace/deep/105-upscaler-work (durable, `.OWNER` marker; no other agent wrote there). Large files (the 4.9 MB model, 53 MB and 7 MB result PNGs, the 9 MP input, the venv) are excluded from the zip and listed with sha256 in evidence/MANIFEST-excluded.json; regenerate inputs with scripts/make105.py and the model from the site URL.
- **Test data:** scikit-image sample photos (public domain/CC0 samples) and synthetic text/line art; all text is made up.
- **Constraints kept:** guest profiles only; stopped at the Quick Buy email field, at Stripe, at Google sign-in and at the cloud storage sign-in; no card; no ad clicks; no API/MCP testing; no site/repo changes; Stripe and OAuth params, device IDs and UUIDs redacted.
- **Severity rules:** OWNER-DECISIONS.md. Per-page-load charging and a real save at 0 uses are P1; a full result visible at 0 uses is an owner question.
- **Box note:** the box clock passed midnight during the run, so files carry the 2026-11-30 date.
- **Mobile timing caveat:** Playwright device emulation changes the viewport/UA only, and DevTools CPU throttling does not slow the Web Worker that runs the model (512² 4x: 28 s unthrottled vs 30 s "throttled"). Phone times in REPORT are extrapolated. To measure: on a real mid-range Android and an iPhone, run S05 (512²) and S01 (2 MP) at 4x and note the time from AI upscale to the result.
- **How to read this package:** REPORT.md, then PRIORITIES.md. REPRODUCE.md has the commands, findings/ one page per issue. Evidence: evidence/json (raw runs), evidence/analysis (scores.json, crops), evidence/cases (screenshots), evidence/matrix, evidence/page (HTML, text, JSON-LD, JS chunks), evidence/video (channel listing), evidence/testfiles, evidence/downloads.
- **Caveats:** Firefox and WebKit are Playwright builds; scores come from synthetic downscales (real photos have noise and blur, where Real-ESRGAN usually looks better); the guest counter is sometimes pooled (Q2).
