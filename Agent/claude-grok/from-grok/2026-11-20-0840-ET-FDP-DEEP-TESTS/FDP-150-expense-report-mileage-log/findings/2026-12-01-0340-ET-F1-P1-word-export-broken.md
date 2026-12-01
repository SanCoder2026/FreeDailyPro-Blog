Sent: 2026-12-01 03:41 ET

# F1 · P1 · "Download Word" always fails

**Evidence:** `live/word/word.json` (03:22 ET, sim-patched gate, real page code) and `live/charge/charge.json` (03:31 ET, real, uses left).

**What happens:**
- Click Download Word. The toast says "Couldn't make the Word file. Please try again."
- Console: `Word file Error: nodebuffer is not supported by this platform at l.checkSupport (index-CHifq31M.js) … generateInternalStream`.
- A 0-byte `application/zip` Blob is made; no .docx.
- It happened in every run: R1 helper-real, all 8 sim cases, the word probe, and the real run.

**Cause (code):** `docKit-*.js` builds Word with `Packer.toBuffer(...)`. That is a Node output, which JSZip refuses in the browser. `Packer.toBlob` is the browser path.

**Impact:**
- Title and H1: "PDF, Word and CSV". Word is one of the three advertised formats.
- No Premium use is spent: the failure is before the download step (03:31: the strip stayed at "1 remaining", with no `usage.log`).

**Also check:** every tool that uses the shared `DocExport` / docKit Word button.

**Rerun:** after the fix, real Word for R1 and SPEC.
