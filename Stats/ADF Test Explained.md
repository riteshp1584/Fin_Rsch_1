The Augmented Dickey-Fuller (ADF) test checks whether a time series is stationary—meaning its mean and variance stay constant over time.

Why It Matters

Many forecasting models, like ARIMA, assume data is stationary. Running them on non-stationary data often leads to false correlations and unreliable forecasts.

Hypotheses

• Null Hypothesis (H₀): The series has a unit root (it is non-stationary and drifts unpredictably).\
• Alternative Hypothesis (\(H_{a}\)): The series has no unit root (it is stationary or reverts to a steady trend).

How It Works

The ADF test expands on the standard Dickey-Fuller test by adding lagged difference terms. This accounts for higher-order autocorrelation in complex time series. Depending on the data's behavior, you can run it with no constant, a constant, or both a constant and a time trend.

Reading the Results

• Stationary: Reject H₀ if the test statistic is more negative than the critical value, or if the p-value is below 0.05.\
• Non-stationary: Fail to reject H₀. You will typically need to apply differencing or a log transformation before modeling.

Key Limitations

• Low power: The test struggles to detect stationarity in small sample sizes.\
• Structural breaks: Sudden shifts in the data (like a market crash) can trick the test into falsely flagging a series as non-stationary.\
• Best practice: Always pair the ADF test with visual plots and a complementary check, such as the KPSS test.
