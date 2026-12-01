Sent: 2026-12-01 03:00 ET

# F6 · P3 · Output details (code / sim-module)

- Packet file name: `client-packet-${name.replace(/\W+/g,"-")}.zip`. "東京デザイン" → `client-packet--.zip`, and Müller loses the ü.
- Project file name: `[^\w.-]` is removed, so a non-Latin desk name falls back to "project". The default name is "freelancer".
- JPY: the PDF shows ¥123,456 (correct), but the ledger and year-end CSVs write "123456.00". Amount formatting ignores the currency's decimals.
- The ledger.csv in the packet lists void entries (the statement leaves them out); that is acceptable as a record.
- The year-end CSV mixes mileage $ amounts into the same Amount column as income, while "Income minus expenses" leaves mileage out. Correct, but label the mileage amount as a deduction estimate.
