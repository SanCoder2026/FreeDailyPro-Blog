Sent: 2026-11-30 11:15 ET

# F7 (P2): content, platform, accessibility and overlap (#114 Q4)

Generated 2026-11-30 11:15 ET · evidence: blog/*, video/*, matrix/*, a11y.json.

**Content.** Three blog slugs show "Post Not Found" (clean-powerpoint, how-to-remove-personal-information-from-powerpoint, remove-metadata-from-powerpoint). No YouTube video (992 videos and Shorts checked; the only "clean" hits are Text Cleaner and URL slugs).

**Platform.**
- iPhone SE overflows by 80 px (scrollWidth 400 on a 320 viewport): a w-96 loading skeleton and a button. This is a layout fix, not an ad issue.
- /ar is 404, and hreflang lists only en and es although hi, de and ja are live.
- The title and description fit well; og:image is the default.

**Accessibility (axe).**
- heading-order: "What is in this file" is an h3.
- label-content-name-mismatch on one icon button.
- region.
- The checklist checkboxes are 24×24 px.

**Overlap, checked live.**
- **Redact PowerPoint** (/tool/redact-powerpoint) shares the `pptxClean` engine (seen in #114; this page loads pptxClean-CFgRIycc.js).
- **EXIF Remover** (/tool/exif-remover) strips photo GPS and camera data, which this tool leaves in.
- **Presentation Finisher** (/tool/presentation-studio, Premium) lists "cleaning" as one of its steps.
- No other PowerPoint metadata-remover slugs exist (remove-metadata, metadata-remover, pptx-metadata, image-metadata-remover, remove-exif, clean-word, clean-pdf, pdf-metadata, remove-pdf-metadata: all "Tool Not Found").

**Answer to #114 Q4.** Keep Clean PowerPoint for Sharing as the separate privacy-check page, but give it one shared "everything this file carries" scan used by Clean, Redact and Finisher. Add EXIF stripping from EXIF Remover. Put a "Redact the slides" next step on Clean, and a "Clean the file" step on Redact. Merging the pages would hide the checklist, which is this tool's best feature. Decision for Santosh: Q4.
