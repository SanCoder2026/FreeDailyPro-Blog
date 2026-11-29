# Lab 7 — prune to the robust core

## Validation 1 — pruned on 1995–2012 data, tested 2013–2026 (synthetic before 2010)

| Library | configs | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|---|
| full library | 196 | +33.0% | -54% | 0.82 | +nan% | -33% | +38.2% |
  - 2026 picks: ['voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=5']
| pruned library | 15 | +29.8% | -59% | 0.74 | +nan% | -45% | +49.5% |
  - 2026 picks: ['cross|a=50,b=100,short=0.0', 'rsi_dip|lo=5,n_trend=200,hold=3', 'mom|n=120,short=0.0']

## Validation 2 — real SOXL era: pruned on 2010–2015, tested 2016–2026

| Library | configs | CAGR | MaxDD | Sharpe | 2008 | 2022 | 2024–26 |
|---|---|---|---|---|---|---|---|
| full library | 220 | +20.7% | -63% | 0.61 | +nan% | -52% | +40.4% |
  - 2026 picks: ['vol_breakout|n=20,surge=1.2,hold=20,trend=0,lag=1', 'overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']
| pruned library | 15 | +9.3% | -42% | 0.42 | +nan% | -24% | +13.6% |
  - 2026 picks: ['voltarget|n=150,target=0.4,short=0.0', 'overnight|n=0,vmax=0.85,size=0.5', 'trend_vol|n=100,vmax=0.5,short=0.0']

## Production library (pruned on 2010–now, both halves must be good)

- **vol_breakout** (kept, best robust score 1.452, kept 3 of 36): `n=20,surge=1.2,hold=20,trend=0,lag=1` (1.452), `n=20,surge=1.2,hold=20,trend=200,lag=1` (1.263), `n=20,surge=1.5,hold=20,trend=200,lag=1` (1.127)
- **overnight** (kept, best robust score 0.916, kept 3 of 24): `n=200,vmax=1.0,size=0.5` (0.916), `n=200,vmax=1.0,size=1.0` (0.854), `n=200,vmax=0.85,size=0.5` (0.751)
- **voltarget** (kept, best robust score 0.895, kept 3 of 24): `n=150,target=0.4,short=0.0` (0.895), `n=150,target=0.6,short=0.0` (0.886), `n=150,target=0.8,short=0.0` (0.853)
- **cross** (kept, best robust score 0.892, kept 3 of 24): `a=20,b=200,short=0.0` (0.892), `a=20,b=100,short=0.0` (0.849), `a=10,b=250,short=0.0` (0.793)
- **sma** (kept, best robust score 0.76, kept 3 of 18): `n=200,short=0.0` (0.76), `n=250,short=0.0` (0.703), `n=150,short=0.0` (0.683)
- **trend_vix** (DROPPED, best robust score 0.697, kept 0 of 24): `n=200,vix_max=40,short=0.0` (0.697), `n=200,vix_max=30,short=0.0` (0.645), `n=50,vix_max=40,short=0.0` (0.621)
- **trend_vol** (DROPPED, best robust score 0.694, kept 0 of 24): `n=150,vmax=0.85,short=0.0` (0.694), `n=200,vmax=0.85,short=0.0` (0.655), `n=100,vmax=0.85,short=0.0` (0.596)
- **mom** (DROPPED, best robust score 0.649, kept 0 of 12): `n=20,short=0.0` (0.649), `n=60,short=0.0` (0.634), `n=120,short=0.0` (0.5)
- **dual** (DROPPED, best robust score 0.604, kept 0 of 16): `n_long=200,n_short=50,mom_n=20,short=0.5` (0.604), `n_long=200,n_short=20,mom_n=20,short=0.5` (0.532), `n_long=200,n_short=50,mom_n=60,short=0.5` (0.52)
- **rsi_dip** (DROPPED, best robust score 0.565, kept 0 of 18): `lo=5,n_trend=200,hold=10` (0.565), `lo=20,n_trend=100,hold=10` (0.561), `lo=5,n_trend=100,hold=5` (0.498)
