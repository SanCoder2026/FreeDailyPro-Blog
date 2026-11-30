Sent: 2026-11-30 12:56 ET

# F3 (P1): UTF-8 CSV without a BOM is garbled

Generated 2026-11-30 12:56 ET.

**Evidence:** the same rows were tested with a BOM (W05) and without one (W04). Without the BOM, the deck shows:
- "æ±äº¬ Tanaka ð" for "東京 Tanaka 🚀";
- "Ø§ÙÙØ¨ÙØ¹Ø§Øª" for "المبيعات";
- "MÃ¼ller" for "Müller" (W06).

This was identical on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7. With the BOM, every script is correct.

**Why it matters:** most CSVs have no BOM, including Google Sheets downloads, Python and pandas, most exports, and Numbers. Every non-English name, accent or emoji is garbled on the slides. The preview shows it, but users may not spot it in small tables.

**Also seen with CSV**
- A cell "=1+1 (formula-like)" becomes empty. TRUE and FALSE become "true" and "false".
- Long IDs and leading zeros are kept (good).
- The semicolon delimiter is detected (good).

**Fix**
- Decode the bytes yourself with TextDecoder('utf-8', {fatal:true}), falling back to windows-1252.
- Pass the resulting string to XLSX.read with type:'string'.
- Do not parse "=" cells as formulas in CSV.
