Sent: 2026-11-30 09:54 ET

# F6 (recheck, live) Charging: one use per converted result, not per page load (differs from the #114–#118 code reading)

Generated 2026-11-30 09:54 ET.

Fresh guest profile, one page load (live/main/result.json, strip before → after each Download):
P01 PDF 10→9, P01 .odp 9→8, P01 .ppt 8→7, S03 PDF 7→6, S03 .odp 6→5, S03 .ppt 5→4, G01 PDF 4→3, … → 0 and then the cap dialog. Each new result's Download took one use, on the same page load. Convert itself takes no use (gateAtDownload).

So the shared "charged once per page load" finding (F3 in #114–#118, from code, never live-verified because the pool was at 0) is **not reproduced** here. Not tested live: a second Download of the same result (pool reached 0 first). Rerun row added. Owner question Q1: should #114–#118 F3 be re-checked live and corrected with -v2 files?

Also seen: a new fresh profile later in the session started at 0 (save run), so the pool is not per browser profile.
