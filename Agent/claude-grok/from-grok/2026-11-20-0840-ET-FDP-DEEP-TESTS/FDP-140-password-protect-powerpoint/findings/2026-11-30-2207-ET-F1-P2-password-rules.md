Sent: 2026-11-30 22:07 ET

# F1 · P2 · Password rules: no length or strength guidance; invisible characters and cut-offs are silent

Generated 2026-11-30 22:07 ET. Evidence: evidence/results/B-chromium (lk-weak, lk-255, lk-256, lk-space, lk-ctrl, lk-nfd, ul-nfd-as-nfc), evidence/analysis/ana140.json, evidence/results/dup/dup.json, evidence/results/dup/pdf-password-1char.png.

## Seen
- **"a" (1 character) locks without any message**; the file is real AES-256 and LibreOffice opens it with "a". The page's own tip says "a short one can be guessed however strong the lock is", but nothing enforces or flags it. Code: `ue()` only rejects empty and >255.
- **Add Password to PDF** (same site, same tier) shows **"Strength: Weak" and "Use at least 6 characters."** for "a".
- **Leading/trailing spaces** (" pad 140 ") are kept with no hint; the trimmed form fails to open (msoffcrypto: integrity failed). A password copied from a chat often carries a trailing space.
- **Control characters** (BEL U+0007, TAB) are accepted and used; such a password cannot be typed in PowerPoint's dialog.
- **256 characters:** maxLength 255 silently drops the last character (value length 255). A pasted 256+ password from a manager is cut with no notice.
- **Normalization:** "Café" typed as NFD (e + U+0301, as some Mac/Linux input does) is locked raw; the NFC form "Café" gets "That password is not correct." Office also does not normalize, so the lock stays Office-compatible; the issue is only that nobody is told.

## Why it matters
A lost or mistyped password is unrecoverable (the page says so). The tool's job is to make the lock both strong and re-typeable.

## Fix
Reuse the PDF tool's strength line and minimum (Q1 on the number); warn (not block) on leading/trailing spaces and on characters that cannot be typed; say "Only the first 255 characters are used" when a paste is cut; one line under the field: "Accented letters must be typed the same way each time." Keep the raw (non-normalized) hashing for Office compatibility (Q2).
