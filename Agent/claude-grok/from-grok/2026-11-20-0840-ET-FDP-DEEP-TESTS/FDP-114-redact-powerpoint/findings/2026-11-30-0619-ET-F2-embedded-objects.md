Sent: 2026-11-30 06:19 ET

# F2 (P1): embedded objects are reported but cannot be cleaned

- S01 has an embedded Excel object `ppt/embeddings/Jonathan_Reed_contract.xlsx` (name + SSN in A1/A2).
- Every run that asks for the name or SSN ends with "still holds matches in: … embedded file Jonathan_Reed_contract.xlsx (n). Do not send this file as it is." Honest, but there is no option to remove or flatten it; the user has to leave the tool.
- The file name itself carries the name and is shown in the tool's own message.
- Chart workbooks are already removed automatically when they hold a match (`chartWorkbooksRemoved`); embedded objects deserve the same, plus a picture stand-in for the object preview (EMF/WMF), and a rename.
- Evidence: analysis/verify/main-R02-everything.json, main-R03-name-only.json; live/main/shots/R02-everything.jpg.
