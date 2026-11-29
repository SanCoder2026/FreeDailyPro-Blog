# Lab 2 — meta-rules & overnight (walk-forward OOS 2013–2026, training anchored at 2010)

| Rule / family | CAGR | MaxDD | Sharpe | 2022 | 2024–26 CAGR |
|---|---|---|---|---|---|
| best_single | +2.4% | -60% | 0.23 | -38% | +0.9% |
| family_ensemble | +26.5% | -72% | 0.71 | -50% | +26.3% |
| topk_families2 | +12.3% | -67% | 0.51 | -47% | +14.1% |
| topk_families3 | +17.1% | -67% | 0.58 | -54% | +21.4% |
| topk_families4 | +16.4% | -71% | 0.56 | -52% | +16.9% |
| topk_positive2 | +12.3% | -67% | 0.51 | -47% | +14.1% |
| topk_positive3 | +17.1% | -67% | 0.58 | -54% | +21.4% |
| topk_positive4 | +16.4% | -71% | 0.56 | -52% | +16.9% |
| family:cross | +32.4% | -86% | 0.76 | -49% | +30.8% |
| family:dual | +20.3% | -89% | 0.64 | -68% | +4.0% |
| family:mom | +14.0% | -88% | 0.54 | -69% | -9.0% |
| family:overnight | +8.4% | -55% | 0.45 | -38% | +16.5% |
| family:rsi_dip | +15.4% | -52% | 0.57 | -10% | +12.1% |
| family:sma | +29.6% | -82% | 0.73 | -59% | +18.6% |
| family:trend_vix | +13.7% | -82% | 0.54 | -59% | +18.6% |
| family:trend_vol | +18.3% | -79% | 0.58 | -43% | -0.0% |
| family:voltarget | +20.5% | -63% | 0.62 | -56% | +31.8% |
| SOXL_buy_hold | +38.3% | -90% | 0.83 | -86% | +6.0% |
| SOX_index_1x | +25.7% | -46% | 0.86 | -36% | +31.3% |

corr(overnight, voltarget) = 0.461
- best_single latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5']}]
- family_ensemble latest picks: [{'year': 2025, 'chosen': ['cross|a=20,b=200,short=0.0', 'dual|n_long=200,n_short=50,mom_n=20,short=0.5', 'mom|n=60,short=0.0', 'overnight|n=0,vmax=0.85,size=0.5', 'rsi_dip|lo=20,n_trend=100,hold=10', 'sma|n=200,short=0.0', 'trend_vix|n=200,vix_max=40,short=0.0', 'trend_vol|n=200,vmax=0.85,short=0.0', 'voltarget|n=200,target=0.6,short=0.0']}, {'year': 2026, 'chosen': ['cross|a=20,b=200,short=0.0', 'dual|n_long=200,n_short=50,mom_n=20,short=0.5', 'mom|n=60,short=0.0', 'overnight|n=200,vmax=0.85,size=0.5', 'rsi_dip|lo=20,n_trend=100,hold=10', 'sma|n=200,short=0.0', 'trend_vix|n=200,vix_max=40,short=0.0', 'trend_vol|n=150,vmax=0.85,short=0.0', 'voltarget|n=200,target=0.6,short=0.0']}]
- topk_families2 latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']}]
- topk_families3 latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'rsi_dip|lo=20,n_trend=100,hold=10']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0']}]
- topk_families4 latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'rsi_dip|lo=20,n_trend=100,hold=10', 'cross|a=20,b=200,short=0.0']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=20,n_trend=100,hold=10']}]
- topk_positive2 latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0']}]
- topk_positive3 latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'rsi_dip|lo=20,n_trend=100,hold=10']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0']}]
- topk_positive4 latest picks: [{'year': 2025, 'chosen': ['overnight|n=0,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'rsi_dip|lo=20,n_trend=100,hold=10', 'cross|a=20,b=200,short=0.0']}, {'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5', 'voltarget|n=200,target=0.6,short=0.0', 'cross|a=20,b=200,short=0.0', 'rsi_dip|lo=20,n_trend=100,hold=10']}]
- family:cross latest picks: [{'year': 2026, 'chosen': ['cross|a=20,b=200,short=0.0']}]
- family:dual latest picks: [{'year': 2026, 'chosen': ['dual|n_long=200,n_short=50,mom_n=20,short=0.5']}]
- family:mom latest picks: [{'year': 2026, 'chosen': ['mom|n=60,short=0.0']}]
- family:overnight latest picks: [{'year': 2026, 'chosen': ['overnight|n=200,vmax=0.85,size=0.5']}]
- family:rsi_dip latest picks: [{'year': 2026, 'chosen': ['rsi_dip|lo=20,n_trend=100,hold=10']}]
- family:sma latest picks: [{'year': 2026, 'chosen': ['sma|n=200,short=0.0']}]
- family:trend_vix latest picks: [{'year': 2026, 'chosen': ['trend_vix|n=200,vix_max=40,short=0.0']}]
- family:trend_vol latest picks: [{'year': 2026, 'chosen': ['trend_vol|n=150,vmax=0.85,short=0.0']}]
- family:voltarget latest picks: [{'year': 2026, 'chosen': ['voltarget|n=200,target=0.6,short=0.0']}]
