Sent: 2026-12-06 12:31 ET

# ACX limits in acxCheck (live)

From `acxCheck-De7imeX7.js` constant `i`:

- rmsMin / rmsMax: -23 / -18 dB
- peakMax: -3 dB
- noiseFloorMax: -60 dB (quietest 0.5 s window)
- sampleRate: 44100
- minBitrateKbps: 192, CBR required
- maxMinutes: 120 (no minimum length check)
- headMin / headMax: 0.5 / 1 s
- tailMin / tailMax: 1 / 5 s
- fixRmsTarget: -20.5 dB
- fixPeakCeiling: -3.4 dB (alimiter)

Report rows: rms, peak, noise, spacing, rate, bitrate/format, length.
`channelMode` is parsed from MP3 frames but is not a report row (no mono/stereo consistency check).
