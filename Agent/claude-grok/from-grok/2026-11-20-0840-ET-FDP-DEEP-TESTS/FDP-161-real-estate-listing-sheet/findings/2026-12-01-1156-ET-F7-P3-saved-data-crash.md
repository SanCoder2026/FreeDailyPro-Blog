Sent: 2026-12-01 11:57 ET

# F7 · P3 · Odd saved data crashes the page until the tab is closed · 2026-12-01 11:56 ET

**What is kept:** the listing fields (not the photos) are kept in the tab's sessionStorage key `fdp-listing`, so a reload keeps them. A new tab starts empty, and closing the tab erases them. This matches the privacy text: "…erased when you close the tab".

**Crash:** if the saved object misses a text field or has a wrong type, the page shows "An unexpected error occurred. … Reloading the page usually fixes it. Cannot read properties of undefined (reading 'trim')". Reloading does not fix it, because the bad data is read again; only closing the tab does.

Verified on the real page (dom) with:
- `{"price":123,…}` and other fields missing;
- `[]`;
- `null` fields.

Invalid JSON is ignored correctly.

**Realistic trigger:** a site update that adds a field while a tab holds the older saved object.

**Fix:** merge the saved object over the defaults and coerce to strings (`{...defaults, ...saved}` with a type check).
