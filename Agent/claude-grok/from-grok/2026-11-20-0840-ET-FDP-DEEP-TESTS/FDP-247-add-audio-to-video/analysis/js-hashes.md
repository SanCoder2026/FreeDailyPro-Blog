Sent: 2026-12-06 10:38 ET

# JS hash comparison — #247 add-audio-to-video vs #244 / #245

Source: live `/assets/*.js` downloaded 2026-12-06. sha256 of the served files.

| file | bytes | sha256 | vs #244 Add Text & Logo / #245 Video Studio |
|---|---:|---|---|
| ffmpegEngine-DH91Xnxx.js | 9738 | cb51f891863a3f2930b44f46e8dba20b9959faa313358df9cb7dbde243e89ae8 | IDENTICAL |
| ToolPage-ByJS9sYt.js | 1833594 | 1f75e03060139395141377b7bd4f5148f521e2240e6e07b310f49a22dfe498ea | IDENTICAL |
| media-74oVfq-v.js | 1878 | 1be279e97a7d1e2535f7f5a603bd64a4538881aecd17c8d2a767e0f8db3f4fdd | IDENTICAL |
| uiHelpers-CIEG8x9k.js | 3121 | 835419d73c6a3b25c9f7226650dae6d30e92ce80d6ed70ca18df19e63dcda1ab | IDENTICAL |
| utils-BLbUCY4d.js | 1699 | 963a8900ac293c2c88f24579f5810c057d7ed8fcc294129f27950290af39ae75 | IDENTICAL |
| audioMix-v5C6Ltkl.js | 2755 | 1891e535932f7d0359a5ac5086af4a222a8b7010fe2a237ee1e181e94d1ea2f6 | IDENTICAL (also used by #245 Audio tab) |
| AudioPanel-D6upV4s_.js | 4636 | 8d80ca9cc9c2746bc1ae5d5c5b7cadc409662335196b4320ae024ef846fc8347 | IDENTICAL (also used by #245 Audio tab) |
| AddAudioToVideo-CIYn8dgg.js | 5095 | 170778bdbd89f29cf265839228a72ccad2791ba371b9d891fdbb83934beb8bd2 | unique to this tool |

Conclusion: the mix/replace engine and the Audio panel are the same chunks as Video Studio. This page is a focused wrapper (`AddAudioToVideo.tsx`, 91 lines) around that shared suite.
