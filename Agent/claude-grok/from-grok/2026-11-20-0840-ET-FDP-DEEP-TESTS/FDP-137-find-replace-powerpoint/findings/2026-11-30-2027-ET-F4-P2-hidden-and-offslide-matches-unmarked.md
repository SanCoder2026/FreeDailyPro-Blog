Sent: 2026-11-30 20:27 ET

# F4 (P2): matches in hidden shapes and off-slide text are replaced and listed with no mark

**Evidence:**
- Find "HIDDEN-SHAPE" → "1 match will be replaced on 1 slide", with the example `ACME-HIDDEN-SHAPE → ACME-X` under "Slide 1". Nothing says the shape is hidden (Selection Pane → hidden).
- Find "OFFSLIDE" → the same for a box outside the slide.
- In the default ACME run, slide 1's "13 matches" include both. Only the first 3 examples per slide are shown, so the user never sees them.
- Hidden **slides** are handled well: "2 matches · hidden slide", and the slide can be unticked.

**Severity:** P2. Nothing is exposed to anyone else: the hidden shape stays hidden and the text shown is the user's own file. Replacing in hidden shapes is usually wanted in a rename. The gap is honest reporting.
**Fix:** mark examples "(hidden shape)" / "(off-slide)", count them in the summary ("2 of them are in hidden or off-slide shapes"), and add a tick "Leave hidden and off-slide shapes alone". Use the same detector as Extract from PowerPoint (#136 F1).
