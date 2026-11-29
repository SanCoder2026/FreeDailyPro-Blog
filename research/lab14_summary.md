# Lab 14 — which leveraged ETF? (live method, walk-forward)

## SOXL (semis) — signals ^SOX, ETF since 2010-03-11, synthetic-vs-real corr 0.996

| Period | Method CAGR | MaxDD | Sharpe | Buy&hold 3x CAGR | B&H MaxDD | 1x index CAGR | 1x MaxDD |
|---|---|---|---|---|---|---|---|
| 2004–2026 | +17.1% | -66% | 0.56 | +3.4% | -99% | +13.5% | -69% |
| 2013–2026 real | +22.4% | -59% | 0.72 | +38.3% | -90% | +25.7% | -46% |

2026 picks: ['vol_breakout|n=20,surge=1.2,hold=20,trend=0,lag=1', 'overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']

## TQQQ (Nasdaq-100) — signals ^NDX, ETF since 2010-02-11, synthetic-vs-real corr 0.999

| Period | Method CAGR | MaxDD | Sharpe | Buy&hold 3x CAGR | B&H MaxDD | 1x index CAGR | 1x MaxDD |
|---|---|---|---|---|---|---|---|
| 2004–2026 | +14.2% | -53% | 0.54 | +22.1% | -95% | +13.5% | -54% |
| 2013–2026 real | +19.6% | -62% | 0.61 | +38.9% | -82% | +18.1% | -36% |

2026 picks: ['voltarget|n=200,target=0.6,short=0.0', 'trend_vol|n=200,vmax=0.85,short=0.0', 'mom|n=20,short=0.0']

## UPRO (S&P 500) — signals ^GSPC, ETF since 2009-06-25, synthetic-vs-real corr 0.998

| Period | Method CAGR | MaxDD | Sharpe | Buy&hold 3x CAGR | B&H MaxDD | 1x index CAGR | 1x MaxDD |
|---|---|---|---|---|---|---|---|
| 2004–2026 | +9.1% | -54% | 0.41 | +13.5% | -96% | +8.6% | -57% |
| 2013–2026 real | +11.3% | -51% | 0.46 | +29.3% | -77% | +12.5% | -34% |

2026 picks: ['voltarget|n=200,target=0.4,short=0.0', 'mom|n=60,short=0.0', 'cross|a=10,b=200,short=0.0']

## TECL (tech) — signals XLK, ETF since 2008-12-30, synthetic-vs-real corr 0.995

| Period | Method CAGR | MaxDD | Sharpe | Buy&hold 3x CAGR | B&H MaxDD | 1x index CAGR | 1x MaxDD |
|---|---|---|---|---|---|---|---|
| 2004–2026 | +8.8% | -65% | 0.37 | +20.7% | -94% | +14.2% | -53% |
| 2013–2026 real | +14.3% | -69% | 0.49 | +39.4% | -78% | +20.4% | -34% |

2026 picks: ['voltarget|n=200,target=0.4,short=0.0', 'trend_vol|n=200,vmax=0.85,short=0.0', 'sma|n=200,short=0.0']

## TNA (small caps) — signals ^RUT, ETF since 2008-11-19, synthetic-vs-real corr 0.995

| Period | Method CAGR | MaxDD | Sharpe | Buy&hold 3x CAGR | B&H MaxDD | 1x index CAGR | 1x MaxDD |
|---|---|---|---|---|---|---|---|
| 2004–2026 | +2.0% | -67% | 0.13 | +1.0% | -98% | +7.2% | -60% |
| 2013–2026 real | +0.6% | -50% | -0.02 | +9.6% | -88% | +8.8% | -43% |

2026 picks: ['rsi_dip|lo=5,n_trend=200,hold=5', 'vol_breakout|n=20,surge=2.0,hold=5,trend=200,lag=1', 'overnight|n=50,vmax=1.0,size=0.5']

## FAS (financials) — signals XLF, ETF since 2008-11-19, synthetic-vs-real corr 0.989

| Period | Method CAGR | MaxDD | Sharpe | Buy&hold 3x CAGR | B&H MaxDD | 1x index CAGR | 1x MaxDD |
|---|---|---|---|---|---|---|---|
| 2004–2026 | +4.4% | -54% | 0.23 | -7.7% | -100% | +6.2% | -83% |
| 2013–2026 real | +7.5% | -48% | 0.33 | +24.1% | -86% | +13.1% | -43% |

2026 picks: ['cross|a=20,b=100,short=0.0', 'rsi_dip|lo=10,n_trend=200,hold=5', 'voltarget|n=150,target=0.8,short=0.0']

## Ranking (method, out-of-sample)

| ETF | 2004–26 CAGR | MaxDD | Sharpe | 2013–26 CAGR | MaxDD | Sharpe |
|---|---|---|---|---|---|---|
| SOXL (semis) | +17.1% | -66% | 0.56 | +22.4% | -59% | 0.72 |
| TQQQ (Nasdaq-100) | +14.2% | -53% | 0.54 | +19.6% | -62% | 0.61 |
| UPRO (S&P 500) | +9.1% | -54% | 0.41 | +11.3% | -51% | 0.46 |
| TECL (tech) | +8.8% | -65% | 0.37 | +14.3% | -69% | 0.49 |
| FAS (financials) | +4.4% | -54% | 0.23 | +7.5% | -48% | 0.33 |
| TNA (small caps) | +2.0% | -67% | 0.13 | +0.6% | -50% | -0.02 |
