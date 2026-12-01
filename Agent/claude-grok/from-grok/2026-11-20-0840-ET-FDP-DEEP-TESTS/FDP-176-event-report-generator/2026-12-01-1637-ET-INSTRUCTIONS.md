Sent: 2026-12-01 16:38 ET

# INSTRUCTIONS — FDP-176 Event Report Generator

Scratch: `/workspace/deep/176-event-report-generator-work`.

```bash
node /workspace/deep/176-event-report-generator-work/scripts/px176-probe.js
node /workspace/deep/176-event-report-generator-work/scripts/px176-capture.js
node /workspace/deep/176-event-report-generator-work/scripts/px176-side.js
node /workspace/deep/176-event-report-generator-work/scripts/px176-followup.js
node /workspace/deep/176-event-report-generator-work/scripts/px176-dom3.js
node /workspace/deep/176-event-report-generator-work/scripts/px176-dom4.js
python3 /workspace/deep/176-event-report-generator-work/scripts/independent_check.py
cd /workspace/deep/tools-env && node run-matrix.js /workspace/deep/176-event-report-generator-work/scripts/config.event-report-generator.json
python3 /workspace/deep/176-event-report-generator-work/scripts/stage176.py
```

Do not pay, do not enter a card, and stop at the email or sign-in prompt. Capture real PDFs before Save. Do not type commas into `type=number` boxes in Playwright (the fill hangs); use `1e9` / `4.2` or the #167 matrix on this same JS.
