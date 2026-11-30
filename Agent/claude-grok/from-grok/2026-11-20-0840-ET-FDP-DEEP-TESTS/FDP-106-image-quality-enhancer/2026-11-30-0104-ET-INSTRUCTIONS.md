Sent: 2026-11-30 01:04 ET

Sent: 2026-11-30 01:04 ET

# INSTRUCTIONS: how this package was produced, and how to use it

- **Brief (Santosh, 12:25 AM ET Nov 30):** deep-test #106 image-quality-enhancer (C16). Cover:
  - sharpening, denoising, colour and contrast fixes and the plain 1.5x/2x/4x resize, each measured against baselines (PSNR/SSIM, crops);
  - any AI claim vs what the tool really does;
  - overlap with #105's "Plain resize (no AI)" and the link from this tool to the upscaler;
  - formats, large files, transparency, corrupt and renamed files;
  - privacy first; trial charging (per page load, many saves per use, saves at 0 are each P1);
  - what carries over from #105.
- **Work folder:** /workspace/deep/106-enhancer-work (durable, `.OWNER` marker; no other agent wrote there). Large inputs/outputs are excluded from the zip and listed with sha256 in evidence/MANIFEST-excluded.json; regenerate with scripts/make106.py and the runs in REPRODUCE.md. The 132 MB M05 output was deleted after measuring.
- **Test data:** scikit-image sample photos and synthetic text/line art/logo, all made up. Degradations are synthetic (Gaussian blur, Gaussian noise, JPEG, channel gains, gamma), so the scores are exact but real photos vary.
- **Constraints kept:** guest profiles only; stopped at the Quick Buy email field, at Stripe, at Google sign-in and at the cloud storage sign-in; no card; no ad clicks; no API/MCP testing; no site/repo changes; Stripe and OAuth params, device IDs and UUIDs redacted.
- **Severity rules:** OWNER-DECISIONS.md. Per-page-load charging and a real save at 0 uses are P1; a full result at 0 uses is an owner question.
- **Related correction:** #105 said this tool names the AI Image Upscaler without a link. That was wrong (the link is under the Resize buttons after a drop). Correction: /workspace/deep/zips/FDP-105-ai-image-upscaler-2026-11-30-v2.zip.
- **How to read this package:** REPORT.md, then PRIORITIES.md. REPRODUCE.md has the commands, findings/ one page per issue. Evidence: evidence/json (raw runs), evidence/analysis (scores.json, crops), evidence/results (tool outputs), evidence/cases (screenshots), evidence/matrix, evidence/page (HTML, text, JSON-LD, JS chunks, blog text), evidence/video (frames, info), evidence/testfiles, evidence/downloads.
- **Caveats:** Firefox and WebKit are Playwright builds; the "AI same size" column is an offline experiment for Q3, not a site feature; the guest counter is sometimes pooled (Q2).
