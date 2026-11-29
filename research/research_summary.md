# Strategy research — walk-forward out-of-sample

160 configurations across 8 families. Each year the selector picks using only prior data.

| Strategy | 2000-26 CAGR | MaxDD | Sharpe | 2010-26 CAGR | MaxDD | 2024-26 CAGR |
|---|---|---|---|---|---|---|
| sma | +2.5% | -100% | 0.41 | +22.9% | -82% | +18.6% |
| cross | +7.6% | -99% | 0.48 | +28.9% | -86% | +30.8% |
| mom | -8.7% | -100% | 0.26 | +12.9% | -88% | -9.0% |
| trend_vol | +6.7% | -98% | 0.42 | +24.0% | -77% | +3.7% |
| trend_vix | +6.3% | -99% | 0.45 | +24.3% | -82% | +18.6% |
| rsi_dip | +2.8% | -52% | 0.24 | +2.3% | -52% | +6.9% |
| voltarget | +11.5% | -69% | 0.49 | +20.6% | -50% | +27.5% |
| dual | -7.5% | -100% | 0.32 | +8.8% | -89% | +5.3% |
| ALL_FAMILIES_selector | +3.6% | -58% | 0.27 | +3.0% | -58% | +27.5% |
| ALL_rolling8y_selector | +9.2% | -80% | 0.42 | +12.9% | -80% | +12.6% |
| ENSEMBLE_of_families | +8.8% | -97% | 0.43 | +23.8% | -72% | +25.4% |
| SOXL_buy_hold | -17.0% | -100% | 0.40 | +27.5% | -90% | +nan% |

```json
{
 "synthetic_check": {
  "corr_bull": 0.9965,
  "corr_bear": 0.9979,
  "annual_drift_bull": -0.0033,
  "annual_drift_bear": -0.0116
 },
 "overnight_vs_intraday_SOXL": {
  "overnight_close_to_open": {
   "cagr": 0.23321297286162257,
   "maxdd": -0.8637014921219917,
   "sharpe": 0.6540288513821633,
   "calmar": 0.2700157114336476,
   "final_x": 33.04514959943323
  },
  "intraday_open_to_close": {
   "cagr": -0.37255456496912787,
   "maxdd": -0.9997007324261034,
   "sharpe": -0.2679349867491638,
   "calmar": -0.3726660918463083,
   "final_x": 0.0004182601085670471
  },
  "overnight_in_uptrend_only": {
   "cagr": 0.21716613637333748,
   "maxdd": -0.6265308425404923,
   "sharpe": 0.6666174370295533,
   "calmar": 0.346616832928384,
   "final_x": 26.557741153198645
  }
 }
}
```
