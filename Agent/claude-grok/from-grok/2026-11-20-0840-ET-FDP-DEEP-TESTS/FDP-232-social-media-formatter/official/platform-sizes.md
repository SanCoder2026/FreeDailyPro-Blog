Sent: 2026-12-06 07:04 ET

# Official social image sizes — checked 2026-12-06 (America/New_York)

Tool PRESETS vs official sources. Testers did not post any asset.

| Tool preset | Tool px | Official (source) | Match? |
|---|---|---|---|
| Instagram Post | 1080×1080 | Instagram Help: photos upload up to 1080 px wide; supported aspect 1.91:1 to 3:4 (height 566–1440 at 1080 wide). Square 1:1 is inside that range. https://help.instagram.com/1631821640426723 | PASS (square still accepted). Missing landscape 1080×566 and 3:4 1080×1440. |
| Instagram Portrait (4:5) | 1080×1350 | Same Help range (4:5 is inside 1.91:1–3:4). Widely used feed size. | PASS |
| Instagram Story / Reel | 1080×1920 | Reel Help: aspect between 1.91:1 and 9:16; min 720p. 1080×1920 is the common 9:16 frame. Reel *cover* is separately recommended at 420×654. https://help.instagram.com/1038071743007909 | PASS for story/reel frame. Label does not mention the smaller Reel cover. |
| Facebook Post | 1200×630 | Common link-preview / 1.91:1 size. Not fetched as a hard pixel cap from Facebook Help in this pass. | Convention; not a Help-Center pixel law. |
| Facebook Cover | 851×315 | Facebook Help: cover “loads fastest as an sRGB JPG … 851 pixels wide, 315 pixels tall and less than 100 kilobytes.” Displayed 820×312 on computer (Meta Business Help). Profile picture overlaps the left. https://www.facebook.com/help/125379114252045 | PASS for the “loads fastest” upload size. Tool outputs PNG with no 100 KB / JPG guidance. Display size 820×312 and overlap are not disclosed. |
| Facebook Story | 1080×1920 | 9:16 convention. | Reasonable. |
| X (Twitter) Header | 1500×500 | X Help (cited across 2026 guides checked against Help): 1500×500 recommended; 60 px top/bottom may be cropped. | PASS. Missing 60 px safe-zone note. |
| X (Twitter) Post | 1600×900 | X Help: no official pixel size; a single photo between 2:1 and 3:4 displays in full; 5 MB file cap. 16:9 sits inside that range. | P2: 1600×900 is a convention, not a published pixel size. |
| LinkedIn Post | 1200×627 | Common landscape / link-preview size (often also 1200×628). LinkedIn also recommends square and 4:5 for feed. | Close. Missing square/4:5 post options. |
| LinkedIn Banner | 1584×396 | LinkedIn Help: background photo recommended 1584×396. https://www.linkedin.com/help/linkedin/answer/a549049 | PASS. Missing mobile/profile-photo overlap safe zone. |
| Pinterest Pin | 1000×1500 | Common 2:3 pin. | Convention (not re-fetched from Pinterest Help in this pass). |
| TikTok Video Cover | 1080×1920 | 9:16 frame is standard. | Reasonable. |
| YouTube Channel Banner | 2560×1440 | YouTube Help: recommended 2560×1440 (especially for TV); minimum upload 2048×1152; 6 MB or smaller; safe area at minimum size 1235×338. https://support.google.com/youtube/answer/10456525 | PASS on the recommended pixels. Missing 6 MB cap and safe-area disclosure. PNG of this size can exceed 6 MB. |
| YouTube Thumbnail | 1280×720 | Standard 16:9 thumb; YouTube minimum width 640. | PASS. |
