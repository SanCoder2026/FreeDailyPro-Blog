Sent: 2026-12-01 16:15 ET

# INSTRUCTIONS — FDP-175 Event Hotel & Rooming Manager

Scratch: `/workspace/deep/175-accommodation-manager-work`.

```bash
# Official capture (will spend uses if any remain — PDFs first, not Save)
node /workspace/deep/175-accommodation-manager-work/scripts/px175-capture.js

# Side: FAQ, blog, locales, siblings
node /workspace/deep/175-accommodation-manager-work/scripts/px175-side.js

# DOM typo / import / reload / print / overflow (should not spend uses)
node /workspace/deep/175-accommodation-manager-work/scripts/px175-dom.js

# Leftover official files if uses remain, sibling carry, Quick Buy (stop at email)
node /workspace/deep/175-accommodation-manager-work/scripts/px175-followup.js

# Independent maths vs official files
python3 /workspace/deep/175-accommodation-manager-work/scripts/independent_check.py

# Matrix
cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/175-accommodation-manager-work/scripts/config.accommodation-manager.json

# Zip
python3 /workspace/deep/175-accommodation-manager-work/scripts/stage175.py
```

Do not pay, do not enter a card, and stop at the email or sign-in prompt. Because the Premium pool is only 2 uses, capture real hotel-facing files before Save or typo-export loops. Prefer a guest with remaining uses for R2–R4.
