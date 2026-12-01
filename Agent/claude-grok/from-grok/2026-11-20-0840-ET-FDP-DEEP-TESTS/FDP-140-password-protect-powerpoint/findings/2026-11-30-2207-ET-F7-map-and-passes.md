Sent: 2026-11-30 22:07 ET

# F7 · Map of the tool and the security PASSes

Generated 2026-11-30 22:07 ET. Evidence: evidence/page/js/PasswordProtectPowerPoint.pretty.js, evidence/analysis/ana140.json, evidence/results/*/log.json.

## Engine (from the code, confirmed by the files)
- EncryptionInfo version 4.4, flags 0x40, XML: keyData saltSize 16, blockSize 16, keyBits 256, hashSize 64, AES, ChainingModeCBC, SHA512; p:encryptedKey spinCount 100000, same algorithms; dataIntegrity (HMAC-SHA512, random 64-byte key).
- Key: random 32-byte intermediate key; verifier: random 16 bytes + its SHA-512, both encrypted with password-derived keys (SHA-512(salt + UTF-16LE) + 100,000 iterations).
- Package: 4096-byte segments, IV = SHA-512(keyDataSalt + block index)[:16]; StreamSize 8 bytes LE.
- CFB: real OLE compound file (olefile opens it); no SummaryInformation streams; no docProps outside.

## Checks that passed
| check | result |
|---|---|
| Standard | ECMA-376 agile, AES-256, SHA-512, 100k spins ✓ |
| Metadata outside encryption | none: no core/app props, thumbnail, slide text, file name in the raw file ✓ |
| Right password (msoffcrypto, integrity on) | 15/15 locked files → bytes equal to the input ✓ |
| Right password (LibreOffice 25.2 UNO) | 9/9 open (8 or 38 slides) ✓ |
| Wrong / near-miss / none | fail in msoffcrypto and LibreOffice ✓ |
| Fresh salts per lock | ✓ (5 distinct salts for 5 locks; the real download equals its own *sim*) |
| Password sent anywhere | 0 hits in 5,014 requests to 73 hosts (raw, URL-encoded, base64, UTF-16LE) ✓ |
| File uploaded | no (largest POST 9.3 KB AdSense ping; usage.log 136 B) ✓ |
| URL / history / storage / cookies / title | no password ✓ |
| Page text / output name | no password ✓ |
| Recovery honesty | "If you lose the password, nobody can open the file, including this site." ✓ |
| Claim level | open-password only; "Restrict editing … is not encryption"; no read-only/modify claim ✓ |
| Already locked | refused in Lock mode with a Switch-to-Unlock hint ✓ |
| Unlock | own / Unicode / msoffcrypto-made files → original bytes ✓ |
| Engines | Chromium 1.0 s, Firefox 2.6–3.1 s, WebKit 3.1 s per lock; all decrypt ✓ |
| Large | 300 slides ~1 s; 48 MB 1.9 s ✓ |
