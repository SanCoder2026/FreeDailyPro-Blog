Sent: 2026-11-30 17:48 ET

# F10 (PASS): no upload; orientation, structure, transitions and opening

Generated 2026-11-30 17:47 ET.

- **No upload:** 3,692 requests over all runs; the largest POST is 447 B (page-view telemetry); no POST body contains a file name, caption or canary. Photos are decoded in the tab (arrayBuffer / createImageBitmap / canvas). Matches "Your photos are read and the file is built inside your browser tab and are not uploaded."
- **Orientation:** JPEG orientations 2–8, the phone portrait (o6) and 40 sideways-stored 12 MP photos are upright and correctly mirrored (pixel check). Exception: WebP (F2).
- **Metadata of the deck:** creator, lastModifiedBy, company and subject empty; dc:title = the title slide text or "Photo slideshow". No FreeDailyPro mark anywhere.
- **Structure:** DEFLATE-compressed (unlike #124/#131); valid `<p:transition>` after clrMapOvr; "None" + 0 s writes nothing; loop writes `<p:showPr loop="1">`; 4:3 = 9144000×6858000.
- **Opening:** of 50 decks (all runs + the real download), 46 open in LibreOffice and 45 in python-pptx; every failure is the control-character case B02 (F3). 200-slide and 51-slide decks open. LibreOffice keeps the transitions as automatic, with the set time and loop (endless=true).
- **Escaping:** XML specials, injection attempts, RTL, emoji with ZWJ: correct.
- **Ordering:** natural name sort (1, 2, 10), move earlier/later, remove and add-more all reflected in the deck (C01).
- **HEIC:** clearly refused with "save it as JPG first".
- **Engines:** the same structure on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7; JPEG re-encodes differ in bytes per engine (expected).
- **Real = *sim*:** the one real download matches its *sim* Blob except core.xml timestamps.
