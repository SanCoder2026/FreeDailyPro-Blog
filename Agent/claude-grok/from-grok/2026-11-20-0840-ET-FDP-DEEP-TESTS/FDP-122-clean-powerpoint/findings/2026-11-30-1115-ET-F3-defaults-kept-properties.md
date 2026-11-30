Sent: 2026-11-30 11:15 ET

# F3 (P2 / Q1): title, description and custom properties are kept by default, and the report doesn't say so

Generated 2026-11-30 11:15 ET · evidence: results/main K01-default vs K01-all7; S08-default.

- **Default options:** 5 of the 7 kinds are ticked. Title, subject, keywords, description, category and custom properties start unticked, which the page explains ("because some people want them kept").
- **K01 with the defaults:** the output keeps "SECRET-TITLE/SUBJECT/KEYWORDS/DESCRIPTION/CATEGORY-122" and the custom properties "Client: SECRET-CUSTOM-122" and "MSIP_Label_SECRET-LABEL-122_Enabled". The result lines list only what was removed, so a user who skimmed the checklist sees "PowerPoint cleaned" with no mention of what stayed.
- **S08 (a real python-pptx deck):** the description "generated using python-pptx" is found but kept by default.
- **Why it matters:** description (the "Comments" field in Windows) and custom properties (client names, sensitivity labels, document IDs) often carry exactly what a sender wants gone.

## Outcome wanted
Add a "Kept (you left these unticked): title …, 2 custom properties" line to the result. Santosh decides whether description and custom properties should be on by default (Q1).
