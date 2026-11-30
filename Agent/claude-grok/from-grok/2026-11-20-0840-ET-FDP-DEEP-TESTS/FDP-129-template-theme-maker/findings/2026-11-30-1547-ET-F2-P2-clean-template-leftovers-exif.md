Sent: 2026-11-30 15:47 ET

# F2 (P2, privacy): a "clean starting point" still carries picture EXIF/GPS, document properties and leftover names

Generated 2026-11-30 15:47 ET. *sim* outputs. Canaries are fake (SECRET-*-129, SECRET-*-122).

## What stays in every mode, even with the box ticked
- **Picture metadata.** The logo on the master (and every kept picture) keeps its EXIF and XMP: Artist, ImageDescription, camera Make, **GPS 40.7488 N, 73.9857 W** and the XMP creator. The logo stays in "None (layouts only)" (A05) because it is part of the master. There is no logo upload on this page (verified live: the only file input is the deck), so the "uploaded logo" is the one already in the deck.
- **Document properties.** Title, description (SECRET-COMMENTS-129), keywords, category, subject, status, identifier, version, custom properties (SECRET-CUSTOMPROP-129), the Template field, Manager (B05), the customXml part (SECRET-CUSTOMXML-122) and printer settings.
- **Structure names.** The custom show name SECRET-CUSTSHOW-122 stays as an empty show after every slide is removed (B05/B06). The section name SECRET-SECTION-122 stays (B06).
- **Orphan parts.** ppt/orphan-backup.xml (SECRET-ORPHAN-122), an unreferenced part, is copied into the template in every mode (B05–B07).
- **Slide titles in app.xml.** These are rebuilt correctly for the kept slides (removed slide titles do not linger).
- Removed slides' pictures, notes and charts are dropped cleanly: in A05 only the master logo remains in ppt/media (PASS, F8).

## Why it matters
Templates are made to be shared, often outside the company. A brand template that carries the photographer's GPS position, an internal project keyword or a client name in a custom property is a quiet leak. The page calls the result "a clean starting point".

## Fix
- In template mode, offer "Clean for sharing" (on by default for .potx). Reuse Clean PowerPoint for Sharing's full set: docProps (core, app, custom), customXml, printer settings, custom shows and sections that point to removed slides, unreferenced parts, and EXIF/XMP/GPS stripped from JPEG/PNG media (lossless).
- List what was removed in the result.
- Link Clean PowerPoint for Sharing from the result for a deeper check.
- Retest: test-cases T2.
