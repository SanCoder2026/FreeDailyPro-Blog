Sent: 2026-11-30 09:54 ET

# F2 (P0, live) Hidden objects become visible after conversion

Generated 2026-11-30 09:54 ET.

P01 slide 4 holds a group with `hidden="1"` (text SECRET-HIDDEN-GROUP). Live results:
- **.pptx → .ppt**: the group is drawn (LibreOffice render of the downloaded-equivalent server file: analysis/hidden-group-ppt-output-slide4.png vs source hidden-group-source-slide4.png). The tool's own PDF preview of the .ppt (srv P01-pptx-ppt-05-pdf.pdf) also shows it.
- **.odp (hidden group, `drawooo:display="none"`) → .pptx**: the group loses `hidden` (`<p:cNvPr id="86" name="Group 2">`, no hidden attribute) → visible in .pptx and in every odp→pdf/ppt/odp result (all go through .pptx).
- Single hidden shapes and the hidden picture stay hidden; the hidden slide stays hidden (`show="0"`). Only groups are affected.
- .pptx → .pdf and .pptx → .odp are correct (group stays hidden).

Shared-renderer recheck (#114–#118 "hidden objects drawn"): the client preview of the result (.pptx After preview uses SlideUi + pptxRasterize) is unchanged code; here the bigger risk is in the delivered file itself.

Fix: after server conversion, re-apply hidden flags (or warn "This deck has hidden objects; check them in the After preview"). Route odp→ppt/odp directly instead of via .pptx.
