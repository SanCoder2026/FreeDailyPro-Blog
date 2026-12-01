Sent: 2026-11-30 23:10 ET

# F2 (P2): "everywhere" leaves fonts in the file

Generated 2026-11-30 23:09 ET. Evidence: evidence/results/A/blobs/R1.dom.txt (table), R1d.dom.txt (rows missing), R1.s0.sim.pptx, evidence/analysis/ana-A.json (`fonts_left`, `theme_script_fonts`, `embeddedFontLst`).

The page says the tool "swaps any of them for another font everywhere at once: on the slides, speaker notes, layouts, the slide master, the theme and in charts". After **"Use one font for everything → Arial"** on R1, the output still names:

| where | font | listed? | replaced? | note |
|---|---|---|---|---|
| presentation.xml default text style (`<p:defaultTextStyle>`) | Segoe UI | no | no | presentation.xml is not scanned |
| run symbol font `<a:sym>` | Wingdings | no | no | only latin/ea/cs are matched |
| bullet font `<a:buFont>` | Webdings | no | no | **intended**: the page says bullet symbols are left alone |
| theme per-script fonts `<a:font script="Jpan" typeface="ＭＳ Ｐゴシック"/>` and 59 more (60 in all, 30 each in the heading and body sets: Hans 宋体, Arab Times New Roman, …) | many | no | no | these are what PowerPoint uses for Japanese/Chinese/Arabic text when the run has no own font |
| embedded font not used in any text | Unused Embedded Font (20 KB part) | no | no | "embedded" is only shown for fonts found in text |
| tableStyles.xml `<a:font>` | – | – | – | code-read: the file is not in the scanned list (not built as a live case) |

Also right: the embedded copy of a **replaced** font is removed (Georgia: list entry, relationship and the 30 KB `ppt/fonts/font1.fntdata` are gone; size 93.9 → 64.5 KB). So the brief's P1 condition (a replaced font's embedded copy stays) is **not** met.

## Impact
A brand change or "font you don't have" problem is not fully solved: the old name stays in the file and shows in PowerPoint's own font list; East Asian and Arabic text without its own font keeps using the theme's script fonts.

## Fix (direction)
Scan presentation.xml and tableStyles.xml. List symbol fonts and the theme's script fonts in a collapsed "Other fonts" group with their own choice. List embedded fonts that are not used and offer to remove them. Or narrow the copy to what is covered.
