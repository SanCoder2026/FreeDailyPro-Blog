# Lab 16 — scheduled events & overnight gaps

Events found: earnings 1149, jobs 367, fomc 145

## SOXL overnight (close→open) move on event gap-days vs normal days, 2010–2026

| Gap-day type | days | mean | median | % up | worst 5% | std |
|---|---|---|---|---|---|---|
| chip earnings (all 12) | 691 | +0.38% | +0.34% | 55% | -5.5% | 4.0% |
| NVDA/AVGO/AMD/MU/TSM earnings | 327 | +0.80% | +0.49% | 57% | -5.0% | 4.0% |
| jobs report | 187 | +0.16% | +0.49% | 58% | -6.3% | 3.8% |
| FOMC day (open) | 128 | +1.08% | +0.80% | 69% | -2.9% | 2.9% |
| normal days (no event) | 3261 | +0.21% | +0.30% | 56% | -5.0% | 3.5% |

FOMC days intraday (open→close): mean +0.04%, std 4.5%, n=128

## 2004–2026 — current bot: CAGR +17.1%, MaxDD -66%, Sharpe 0.56

| Rule | CAGR | MaxDD | Sharpe | 2020 | 2022 | events/gaps acted on |
|---|---|---|---|---|---|---|
| chip earnings: skip overnight leg only | +17.1% ✅ | -66% | 0.56 | +29% | -32% | 0 |
| chip earnings: cut 50%, restore at open | +10.9% | -67% | 0.42 | +22% | -36% | 683 |
| chip earnings: cut 50%, restore at close | +16.4% | -61% | 0.56 | +8% | -24% | 683 |
| chip earnings: cut 100%, restore at open | +5.5% | -68% | 0.28 | +3% | -38% | 683 |
| chip earnings: cut 100%, restore at close | +15.4% | -61% | 0.54 | -13% | -17% | 683 |
| big-5 chip earnings: skip overnight leg only | +17.1% ✅ | -66% | 0.56 | +29% | -32% | 0 |
| big-5 chip earnings: cut 50%, restore at open | +12.3% | -67% | 0.45 | +26% | -34% | 320 |
| big-5 chip earnings: cut 50%, restore at close | +14.5% | -64% | 0.50 | +22% | -31% | 320 |
| big-5 chip earnings: cut 100%, restore at open | +8.1% | -67% | 0.35 | +15% | -35% | 320 |
| big-5 chip earnings: cut 100%, restore at close | +12.0% | -63% | 0.45 | +4% | -28% | 320 |
| jobs report: skip overnight leg only | +17.1% ✅ | -66% | 0.56 | +29% | -32% | 0 |
| jobs report: cut 50%, restore at open | +15.4% | -67% | 0.52 | +34% | -32% | 185 |
| jobs report: cut 50%, restore at close | +14.1% | -66% | 0.49 | +41% | -31% | 185 |
| jobs report: cut 100%, restore at open | +13.1% | -67% | 0.47 | +38% | -31% | 185 |
| jobs report: cut 100%, restore at close | +12.6% | -65% | 0.46 | +43% | -28% | 185 |
| all scheduled (earnings+jobs+FOMC): skip overnight leg only | +17.1% ✅ | -66% | 0.56 | +29% | -32% | 0 |
| all scheduled (earnings+jobs+FOMC): cut 50%, restore at open | +8.8% | -69% | 0.37 | +32% | -36% | 928 |
| all scheduled (earnings+jobs+FOMC): cut 50%, restore at close | +12.7% | -62% | 0.47 | +16% | -24% | 928 |
| all scheduled (earnings+jobs+FOMC): cut 100%, restore at open | +1.7% | -71% | 0.19 | +16% | -37% | 928 |
| all scheduled (earnings+jobs+FOMC): cut 100%, restore at close | +8.4% | -60% | 0.36 | +0% | -11% | 928 |
| gap rule: sell at open if down ≥5% | +14.2% | -66% | 0.50 | +30% | -31% | 154 |
| gap rule: sell at open if down ≥8% | +16.0% | -66% | 0.54 | +37% | -29% | 52 |
| gap rule: sell at open if down ≥10% | +16.5% | -66% | 0.55 | +21% | -32% | 29 |
| gap rule: sell at open if down ≥15% | +17.1% | -66% | 0.56 | +43% | -32% | 10 |

## 2013–2026 real — current bot: CAGR +22.4%, MaxDD -59%, Sharpe 0.72

| Rule | CAGR | MaxDD | Sharpe | 2020 | 2022 | events/gaps acted on |
|---|---|---|---|---|---|---|
| chip earnings: skip overnight leg only | +21.7% | -59% | 0.72 | +75% | -48% | 0 |
| chip earnings: cut 50%, restore at open | +14.0% | -64% | 0.51 | +57% | -48% | 337 |
| chip earnings: cut 50%, restore at close | +18.6% | -67% | 0.65 | +51% | -48% | 337 |
| chip earnings: cut 100%, restore at open | +7.4% | -75% | 0.33 | +39% | -48% | 337 |
| chip earnings: cut 100%, restore at close | +14.2% | -72% | 0.53 | +22% | -46% | 337 |
| big-5 chip earnings: skip overnight leg only | +21.0% | -59% | 0.70 | +79% | -46% | 0 |
| big-5 chip earnings: cut 50%, restore at open | +14.4% | -66% | 0.52 | +69% | -46% | 159 |
| big-5 chip earnings: cut 50%, restore at close | +16.7% | -65% | 0.59 | +67% | -46% | 159 |
| big-5 chip earnings: cut 100%, restore at open | +9.2% | -74% | 0.38 | +64% | -45% | 159 |
| big-5 chip earnings: cut 100%, restore at close | +12.1% | -69% | 0.46 | +50% | -44% | 159 |
| jobs report: skip overnight leg only | +22.9% ✅ | -59% | 0.74 | +97% | -47% | 0 |
| jobs report: cut 50%, restore at open | +21.0% | -59% | 0.68 | +103% | -46% | 87 |
| jobs report: cut 50%, restore at close | +20.5% | -61% | 0.67 | +115% | -46% | 87 |
| jobs report: cut 100%, restore at open | +18.7% | -62% | 0.62 | +114% | -44% | 87 |
| jobs report: cut 100%, restore at close | +17.7% | -61% | 0.60 | +129% | -44% | 87 |
| all scheduled (earnings+jobs+FOMC): skip overnight leg only | +21.4% | -59% | 0.71 | +83% | -45% | 0 |
| all scheduled (earnings+jobs+FOMC): cut 50%, restore at open | +12.7% | -68% | 0.47 | +75% | -44% | 456 |
| all scheduled (earnings+jobs+FOMC): cut 50%, restore at close | +15.4% | -68% | 0.57 | +72% | -43% | 456 |
| all scheduled (earnings+jobs+FOMC): cut 100%, restore at open | +4.5% | -81% | 0.24 | +61% | -42% | 456 |
| all scheduled (earnings+jobs+FOMC): cut 100%, restore at close | +8.9% | -74% | 0.38 | +52% | -39% | 456 |
| gap rule: sell at open if down ≥5% | +23.4% ✅ | -57% | 0.74 | +97% | -48% | 115 |
| gap rule: sell at open if down ≥8% | +23.6% ✅ | -57% | 0.75 | +94% | -51% | 33 |
| gap rule: sell at open if down ≥10% | +24.0% ✅ | -57% | 0.76 | +94% | -51% | 21 |
| gap rule: sell at open if down ≥15% | +22.6% ✅ | -57% | 0.73 | +89% | -51% | 6 |

✅ = CAGR, Sharpe and drawdown all at least as good as the current bot.
