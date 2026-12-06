Sent: 2026-12-06 12:04 ET

# JS hashes — #257 Text Read Aloud vs #258 Text to Speech

| Bundle | sha256 | bytes | Notes |
|---|---|---|---|
| TextReadAloud-Cff_6e8J.js | 2f6a1388d24ac8046eb2fc5fc04ce126975569438762a60b9594f3919f208cca | 8719 | Own shell (`TextReadAloud.tsx` + `ttsUtils.ts`) |
| TextToSpeech-Cc4o9R6Z.js | 0a6f93a2e8bdc949fac32d4cb442270d968fe02141bc6230cc3164c4ef35c112 | 5967 | Own shell (`TextToSpeech.tsx`); server `trpc.speech.synthesize`; no `ttsUtils`, no `speechSynthesis` |
| UsageAndUpgradeStrip-B8cemqQF.js | 26799ba4f420fe5ad3a25138360c5ad554db370d33baac167abf1577e25cfb78 | 7295 | IDENTICAL to #255 and #256 |
| ToolPage-CA7fde-K.js | 6e9f5d9ea825dec0ca37ee5a5c6ab61efc885359773c67bace75cdd2ff3102f2 | 1833594 | IDENTICAL to #255 and #256 |
| slider-CxXLf5bh.js | 4918626fa4dd30da0303e16e620826f57993ef24784264fd9e60ff02363a33a0 | 10489 | Shared Radix slider; IDENTICAL on #258 |

`ttsUtils.ts` (chunking, script-language voice pick, listening time) is bundled only with #257. #258 does not import it.

Print guard lives in `PrintGuard.tsx` inside the ToolPage bundle (hard-coded “Get a $1 day pass”). Correct on this Professional page; must stay tier-aware for Premium siblings.
