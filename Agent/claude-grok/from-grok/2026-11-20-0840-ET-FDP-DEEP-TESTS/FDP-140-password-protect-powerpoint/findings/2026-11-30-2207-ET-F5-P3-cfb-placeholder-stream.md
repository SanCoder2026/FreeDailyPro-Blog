Sent: 2026-11-30 22:07 ET

# F5 · P3 · Locked files carry a non-standard "\001Sh33tJ5" stream; desktop PowerPoint unverified

Generated 2026-11-30 22:07 ET. Evidence: evidence/analysis/ana140.json (`streams`).

- Streams in every locked file: `\001Sh33tJ5`, `\006DataSpaces/DataSpaceInfo/StrongEncryptionDataSpace`, `\006DataSpaces/DataSpaceMap`, `\006DataSpaces/TransformInfo/StrongEncryptionTransform/\006Primary`, `\006DataSpaces/Version`, `EncryptedPackage`, `EncryptionInfo`.
- `\001Sh33tJ5` is the SheetJS CFB writer's placeholder. It is empty of user data (no leak), and LibreOffice 25.2 and msoffcrypto-tool ignore it. PowerPoint does not write it; Office generally tolerates unknown streams, but it was not verified here (no desktop PowerPoint on the box). The page itself says "it has not been opened in desktop PowerPoint".
- The stream also tells anyone who looks which library made the file (low value).

## Fix
Remove the placeholder before writing (SheetJS: delete the entry / write without it), then open one locked file in PowerPoint for Windows and Mac and update the FAQ line (Q6). Rerun row added.
