<img width="883" height="533" alt="image" src="https://github.com/user-attachments/assets/670af6ff-a250-4dd1-b681-079c12fd8416" />

**Why Each Scenario Behaves This Way:**

1. Daily Log Returns (mode='c'): Both tests agree. Shocks dissipate immediately, mean and variance remain constant over time, and no further transformation is required.

2. Equity Price (mode='c'): Both tests agree the series is non-stationary. ADF fails to reject the unit root (\(p = 0.7348\)), and KPSS strongly rejects level stationarity (\(p = 0.0100\)). Using raw prices in linear regressions will cause spurious correlations.

3. Log Price with Deterministic Growth (mode='ct'): If tested with mode='c', both tests flag this series as non-stationary simply because its mean rises steadily over time. Switching to mode='ct' includes a deterministic time trend (\(t\)) in the regression; once that slope is accounted for, ADF (\(p = 0.0000\)) and KPSS (\(p = 0.1000\)) confirm the residuals are stationary around the trend line.

4. Slow Pairs Spread (mode='c'): A classic quantitative finance edge case. With an autoregressive parameter of \(\phi = 0.985\), the spread has a half-life of roughly 46 days. Over 1,000 days, ADF has enough data to detect that \(\phi < 1\) (\(p = 0.0012\), rejecting a pure unit root), but KPSS rejects stationarity (\(p = 0.0157\)) because long excursions away from zero look like local non-stationary trends. In practice, this signals fractionally integrated behavior or regime shifts that require careful risk sizing. 



