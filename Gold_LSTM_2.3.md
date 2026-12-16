The ADF test checks whether a time series has a unit root (meaning shocks persist permanently and the mean/variance can drift over time, as in a random walk).\

Null Hypothesis ($H_0$): The series has a unit root (it is non-stationary).\
Alternative Hypothesis ($H_1$): The series has no unit root (it is stationary around a constant or trend).\
Key rule: You only reject non-stationarity when the test statistic is more negative than the critical value (or when p-value < 0.05).

<img width="1158" height="450" alt="image" src="https://github.com/user-attachments/assets/7448ad60-c650-417e-96e9-36205832f084" />

How This Applies to Gold, ^GVZ, and ^VIXPrice & Index Levels (Gold / GC=F, ^GSPC, and often ^GVZ / ^VIX):

Price levels behave like non-stationary processes (I(1)), so regressing raw gold prices directly on raw volatility levels risks spurious correlation
(high $R^2$ or strong $t$-stats driven by shared trends/drifts rather than true relationships).

Implied volatility indexes (^GVZ and ^VIX) are bounded above zero and mean-reverting over long horizons,
yet over medium windows or sharp regimes they can still show high persistence—so testing both levels and changes/log-changes (dln_GVZ, dln_VIX) gives a much clearer picture.

Returns & Changes (Gold_Ret, SP500_Ret, dln_GVZ, dln_VIX):

Taking log differences or first differences converts I(1) series into stationary I(0) series, making standard correlations, HAC OLS regressions, quantile regressions, and VAR/Granger causality tests statistically reliable.

Deterministic Specification (regression parameter):

Use "c" (constant only) for stationary returns or mean-reverting volatility changes.

Use "ct" (constant + linear trend) when testing a series that has a clear upward or downward drift over the sample window (such as long-run gold prices).


