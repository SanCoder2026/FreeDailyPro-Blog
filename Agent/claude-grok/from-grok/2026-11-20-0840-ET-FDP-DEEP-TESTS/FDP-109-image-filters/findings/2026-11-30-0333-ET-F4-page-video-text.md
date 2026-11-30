Sent: 2026-11-30 03:33 ET

# F4 (P2): wrong or contradictory information
- **FAQ "Is the blur amount adjustable? No — Blur is a single fixed preset"**: false. Picking Blur shows a "Blur strength" slider from 5 to 100 (live labels "Blur strength: 40%").
- **FAQ "Are these AI…? … real CSS image filters"** vs FAQ "Why do results match…: rather than through the canvas filter feature" and Details "does not rely on the browser's built-in canvas filters". These contradict each other; the code is custom pixel maths that matches the CSS definitions for single filters (≤1 level), but not for stacks.
- **Duplicate FAQ:** "Do the preset filters … replace the sliders, or work together?" and "Do the presets and sliders work together?"
- **"Download saves … in the same format as the original":**
  - GIF/TIFF/AVIF/SVG → PNG; HEIC → JPEG;
  - BMP → PNG in Chromium/WebKit but BMP in Firefox;
  - an animated GIF becomes a still frame.
- **Badge not explained** outside the small note under the button (F3a). EXIF/GPS removal is not mentioned anywhere.
- **Cap dialog:** "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs" on an image tool. The mark here is on images.
- **Blog /blog/image-filters (Oct 17, 2026):**
  - The maths is right: 4 worked examples were reproduced exactly with the site formula.
  - Wrong: "what you see matches the file you get" (F3); "Downloading counts toward your daily trial uses" (per page load, F1).
- **Video dU_eP-19CKk (97 s, 2026-09-30):**
  - Old UI: presets None/Grayscale/Sepia/Blur/Brightness/Contrast/Saturate/Invert as buttons, only Brightness/Contrast sliders, subtitle "Apply professional filters", chips "10 free uses daily" and "Pro".
  - End card "200+ Free Productivity Tools".
  - Title "… Free Step-by-Step Walkthrough"; description "Try … free", "Free daily uses … no account needed".
  - Frames: evidence/video/.
- **JSON-LD VideoObject:** uploadDate 2026-08-22 and a different title from YouTube.
