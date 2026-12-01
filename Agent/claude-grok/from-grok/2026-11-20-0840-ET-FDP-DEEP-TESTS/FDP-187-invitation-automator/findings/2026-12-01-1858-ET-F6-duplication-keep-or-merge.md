Sent: 2026-12-01 18:59 ET

# F6 — Keep the Premium pack; do not merge

`invitation-automator` is a 1,920-byte ConnectedApp shell (`InvitationAutomator-C7-AmokA.js`, sha256 `e204e6688fc06bf8a4100f3106b8892836720d2819657eaf6144eeaefe8e97d4`) titled Event Invitation Pack Maker. It embeds five sibling engines on one Event project:

- Guests: `GuestListTracker-CeWORCxi.js` + `guestImport-DkqUCJzZ.js` — identical to #168 / #177.
- Invitation card: `InvitationCardMaker-C4JpcQr2.js` (standalone #214, not yet tested).
- Calendar invite: `CalendarInviteMaker-BCYFyFJt.js` + `icsOps-BIR53ISv.js` — `icsOps` byte-identical to #186 / live #185 CDN (`6e3a5f77…`). #185 work-tree copies were later Prettier-mutated; compare CDN bytes only.
- Event page: `EventLandingPageGenerator-B6ET2aIE.js` — byte-identical to #186 (`57a22f3e…`). Official pack `index.html` equals the #186 sample except `DTSTAMP`.
- QR: `BulkQr-DmEr_seS.js` + `qrHelpers-CGaRk75y.js` (`qrHelpers` shared with other packs).

ConnectedApp hash `1088ccf3…` matches the other Event Planning packs.

This is not a mail-merge or invitation-sending tool: nothing is emailed from the page (disclosed: “Send them together”; CAN-SPAM is guidance for the user). The site-map `DUPLICATES.md` line that treats this slug as “sending/RSVP” is outdated.

Keep as the Premium C03 pack. Do not merge with Guest Manager #177, Calendar Invite Maker #185, Event Landing Page Generator #186, Invitation Card Maker #214, Bulk QR #8, or Event Suite #182. The pack’s job is the five-step walkthrough on one project, with prices and a 2-use Premium pool of its own.
