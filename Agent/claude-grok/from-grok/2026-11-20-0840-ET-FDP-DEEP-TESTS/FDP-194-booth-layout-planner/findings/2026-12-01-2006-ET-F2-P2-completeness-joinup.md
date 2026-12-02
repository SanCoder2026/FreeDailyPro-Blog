Sent: 2026-12-01 20:06 ET

# F2 — P2 completeness and join-up

**Result:** reproduced.

The standalone page is the same `BoothLayoutPlanner-Cafg-qlb.js` used as Floor layout inside Event Booth Manager (#183) and as a step in Seating / Floor Planner (#180). On `/tool/booth-layout-planner` there is no project bar, no Try a sample, and no Save project. Injecting `fdp-project-v1` with exhibitors Northwind / A1 and Contoso / A2 did not place those booths or show the names. Carry from #183 is one-way at best: this page does not read the exhibitor list, and the drawing is not written into `project.data` (confirmed: no layout keys in localStorage or sessionStorage; a reload returns 0 booths of 600, with the default hall boxes only).

That matches the on-page notice: “Your plan stays in this tab and is gone when you close it, so download it before you leave.” The FAQ “Nothing is stored, so download the PDF, PNG or CSV before you close the tab” is accurate here. The “enter things once” claim lives on Booth Manager, not on this page.

Fill rows labels booths 1, 2, 3…, not exhibitor codes. Presets are only 10 × 10 ft and 3 × 3 m (no 10 × 20 or island). Live-verified absences: rotation, undo / redo, furniture / fixture library, power / lighting / Wi-Fi marks, hanging signs, dimension lines, 3D / isometric, CAD export, and a shareable plan link. The official PDF draws “Grid lines every 2 m” (correct for a 30 × 20 m hall). The official PNG is a raster of the hall and booths plus the title and the trial mark; it has no grid and no scale bar. Fire / access checking is correctly disclosed as out of scope.

250 booths on a 100 × 80 m hall placed in one click (2,250 of 8,000 sq m, 28.1%), so a large item count is not the gap.
