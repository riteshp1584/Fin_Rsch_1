import warnings
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss

warnings.filterwarnings("ignore")  # Suppress KPSS p-value boundary warnings

# 1. Generate Capital Markets Archetypes (n = 1,000 trading days)
np.random.seed(101)
n = 1000
t = np.arange(n)

# Scenario A: Daily Log Returns (White Noise / Stationary)
log_returns = np.random.normal(loc=0.0004, scale=0.012, size=n)

# Scenario B: Equity Price Series (Geometric Random Walk with Drift)
equity_price = 100 * np.exp(np.cumsum(log_returns))

# Scenario C: Log Index Price with Deterministic Growth + Mean-Reverting Cycle
cycle = np.zeros(n)
for i in range(1, n):
  cycle[i] = 0.75 * cycle[i - 1] + np.random.normal(0, 0.5)
trend_stationary_log_price = np.log(100) + 0.002 * t + cycle

# Scenario D: Pairs Trading Spread with High Persistence (AR(1) phi = 0.985)
pairs_spread = np.zeros(n)
for i in range(1, n):
  pairs_spread[i] = 0.985 * pairs_spread[i - 1] + np.random.normal(0, 0.2)


# 2. Joint Diagnostic Engine
def run_stationarity_diagnostics(name, series, regression_mode="c"):
  """
    regression_mode:
      'c'  -> constant only (tests level stationarity)
      'ct' -> constant + linear trend (tests trend stationarity)
    """
  # ADF Test (H0: Unit Root / Non-Stationary)
  adf_stat, adf_pval, _, _, _, _ = adfuller(
      series, regression=regression_mode, autolag="AIC"
  )

  # KPSS Test (H0: Stationary)
  kpss_stat, kpss_pval, _, _ = kpss(
      series, regression=regression_mode, nlags="auto"
  )

  adf_is_stat = adf_pval < 0.05
  kpss_is_stat = kpss_pval >= 0.05

  if adf_is_stat and kpss_is_stat:
    verdict = "Strictly Stationary"
  elif not adf_is_stat and not kpss_is_stat:
    verdict = "Non-Stationary (Unit Root)"
  elif not adf_is_stat and kpss_is_stat:
    verdict = "Trend-Stationary / Low Power"
  else:
    verdict = "Conflict (Slow Mean Reversion / Break)"

  return {
      "Series": name,
      "Mode": regression_mode,
      "ADF Stat": round(adf_stat, 3),
      "ADF p-val": round(adf_pval, 4),
      "KPSS Stat": round(kpss_stat, 3),
      "KPSS p-val": round(kpss_pval, 4),
      "Statistical Verdict": verdict,
  }


# 3. Execute Pipeline
scenarios = [
    ("1. Daily Log Returns", log_returns, "c"),
    ("2. Equity Price (Random Walk)", equity_price, "c"),
    ("3. Log Price (Trend-Stationary)", trend_stationary_log_price, "ct"),
    ("4. Slow Pairs Spread (AR=0.985)", pairs_spread, "c"),
]

results_df = pd.DataFrame(
    [run_stationarity_diagnostics(name, data, mode) for name, data, mode in scenarios]
)

print(results_df.to_string(index=False))
