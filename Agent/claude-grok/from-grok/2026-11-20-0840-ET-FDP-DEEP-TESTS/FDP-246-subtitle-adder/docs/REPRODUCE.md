Sent: 2026-12-06 10:25 ET

# REPRODUCE — #246 Video Subtitle Adder

Guest / fresh profile only. https://www.freedailypro.com/tool/subtitle-adder

## P1 — Print (a) and (b)
1. Confirm the trial line reads 2 uses/day and 0 remaining (or use up the 2 Premium trial uses first).
2. Print the page (Ctrl+P or page.pdf).
3. The page is replaced by: “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.”
4. On a Premium page the amount should be $3.

## P2 — Item (c) at remain 0
1. Drop a short MP4, paste a valid SRT, click Add Subtitles. Do not click Download.
2. Toast “Subtitles added!” appears. Download / New appear. The video on the page is still the source preview, not the result.
3. Click Download: the cap dialog quotes 2 Premium trial uses, $3 / $9.99; no file is saved; no usage.log. The ready toast can remain under the dialog.

## P2 — Reset
1. Drop a video, upload an SRT, set Size Large, Position Top, Colour Yellow, tick Dark box. Click Reset.
2. Drop the same video again. The SRT and style are still the previous values.
3. After a soft-track run, Reset and a later “burn” can stay on the track option.

## P2 — CJK
1. Isolated context. Load `你好世界` as SRT, leave burn-in selected, Add. The generic codec toast appears, not the fonts message.
2. Tick “Add as a subtitle track” and Add. A `mov_text` track with the CJK cue is produced.
