# Lab 6 — which strategy library for the live tournament (top-3, yearly, walk-forward)

## 2004–2026

| Library | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|
| price only | +17.1% | -68% | 0.55 | -15% | -33% | +38.2% |
  - 2026 picks: ['voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=5']
| price + vol_breakout(lag1) | +17.1% | -68% | 0.55 | -15% | -33% | +38.2% |
  - 2026 picks: ['voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=5']
| price + all volume | +13.0% | -54% | 0.47 | -9% | -45% | +38.2% |
  - 2026 picks: ['voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=5']

## 2013–2026 (real SOXL, incl. overnight)

| Library | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|
| price only | +15.4% | -72% | 0.51 | +nan% | -67% | +25.5% |
  - 2026 picks: ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0']
| price + vol_breakout(lag1) | +20.6% | -63% | 0.64 | +nan% | -52% | +40.4% |
  - 2026 picks: ['vol_breakout|n=20,surge=1.2,hold=20,trend=0,lag=1', 'overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']
| price + all volume | +21.0% | -47% | 0.75 | +nan% | -33% | +48.5% |
  - 2026 picks: ['mfi_dip|n=14,lo=10,trend=100,hold=5', 'vol_breakout|n=20,surge=1.2,hold=20,trend=0,lag=0', 'overnight|n=200,vmax=0.85,size=0.5']
