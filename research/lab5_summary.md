# Lab 5 — volume / money-flow / MACD (walk-forward out-of-sample)

## A) 2004–2026 (synthetic 3x before 2010)

| Strategy | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|
| family:macd | -4.4% | -95% | 0.14 | -23% | -36% | -11.7% |
| family:obv | -4.6% | -96% | 0.24 | -73% | -44% | +0.9% |
| family:cmf | -25.6% | -100% | -0.03 | -83% | -92% | -41.0% |
| family:ad | -9.8% | -97% | 0.13 | -77% | -64% | +5.9% |
| family:mfi_dip | +0.8% | -20% | 0.22 | +2% | -19% | +4.4% |
| family:vol_breakout | +18.7% | -48% | 0.67 | +2% | +17% | +165.5% |
| TOP-3 price families only (current) | +16.3% | -57% | 0.60 | -10% | -30% | +35.7% |
| TOP-3 incl. volume families | +7.1% | -26% | 0.54 | -3% | -19% | +15.1% |
| SOXL buy & hold | +3.4% | -99% | 0.51 | -89% | -86% | +6.0% |

Latest picks with volume families: {'year': '2026-01-01', 'chosen': ['mfi_dip|n=14,lo=10,trend=100,hold=3', 'voltarget|n=200,target=0.4,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=5']}

## B) 2013–2026 real SOXL, incl. overnight family

| Strategy | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|
| family:macd | +3.1% | -86% | 0.36 | +nan% | -76% | -28.6% |
| family:obv | +8.0% | -86% | 0.46 | +nan% | -55% | -12.0% |
| family:cmf | -2.0% | -99% | 0.38 | +nan% | -92% | -36.0% |
| family:ad | +0.3% | -96% | 0.37 | +nan% | -82% | -17.7% |
| family:mfi_dip | +1.8% | -0% | 15.14 | +nan% | +2% | +4.4% |
| family:vol_breakout | +51.5% | -44% | 1.09 | +nan% | +17% | +165.5% |
| TOP-3 current library | +17.1% | -67% | 0.58 | +nan% | -54% | +21.4% |
| TOP-3 incl. volume families | +20.0% | -28% | 0.94 | +nan% | -7% | +48.1% |

Latest picks with volume families: {'year': '2026-01-01', 'chosen': ['mfi_dip|n=14,lo=10,trend=100,hold=5', 'vol_breakout|n=20,surge=1.2,hold=20,trend=0', 'overnight|n=200,vmax=0.85,size=0.5']}
