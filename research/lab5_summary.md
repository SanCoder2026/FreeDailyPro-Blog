# Lab 5 — volume / money-flow / MACD (walk-forward out-of-sample)

## A) 2004–2026 (synthetic 3x before 2010)

| Strategy | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|
| family:macd | -11.2% | -99% | -0.00 | -70% | -36% | -11.7% |
| family:obv | -7.4% | -97% | 0.16 | -80% | -44% | +0.9% |
| family:cmf | -21.9% | -100% | 0.06 | -83% | -92% | -42.9% |
| family:ad | -10.4% | -98% | 0.10 | -77% | -64% | +5.9% |
| family:mfi_dip | +1.6% | -74% | 0.18 | +0% | -45% | +13.7% |
| family:vol_breakout | +31.0% | -44% | 0.83 | +13% | +17% | +165.5% |
| TOP-3 price families only (current) | +17.1% | -68% | 0.55 | -15% | -33% | +38.2% |
| TOP-3 incl. volume families | +14.0% | -54% | 0.50 | -9% | -33% | +38.2% |
| SOXL buy & hold | +3.4% | -99% | 0.50 | -89% | -86% | +6.0% |

Latest picks with volume families: {'year': '2026-01-01', 'chosen': ['voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=5']}

## B) 2013–2026 real SOXL, incl. overnight family

| Strategy | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|
| family:macd | +3.1% | -86% | 0.33 | +nan% | -76% | -28.6% |
| family:obv | +8.9% | -86% | 0.44 | +nan% | -55% | -12.0% |
| family:cmf | -2.0% | -99% | 0.36 | +nan% | -92% | -36.0% |
| family:ad | +0.3% | -96% | 0.34 | +nan% | -82% | -17.7% |
| family:mfi_dip | +5.2% | -47% | 0.26 | +nan% | +2% | +4.4% |
| family:vol_breakout | +54.8% | -44% | 1.09 | +nan% | +17% | +165.5% |
| vol_breakout lag=0 only | +51.5% | -44% | 1.05 | +nan% | +17% | +165.5% |
| vol_breakout lag=1 only | +42.3% | -48% | 0.92 | +nan% | -5% | +104.2% |
| TOP-3 current library | +15.4% | -72% | 0.51 | +nan% | -67% | +25.5% |
| TOP-3 incl. volume families | +21.0% | -47% | 0.75 | +nan% | -33% | +48.5% |

Latest picks with volume families: {'year': '2026-01-01', 'chosen': ['mfi_dip|n=14,lo=10,trend=100,hold=5', 'vol_breakout|n=20,surge=1.2,hold=20,trend=0,lag=0', 'overnight|n=200,vmax=0.85,size=0.5']}
