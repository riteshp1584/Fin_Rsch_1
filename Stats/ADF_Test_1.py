import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller

# 1. Generate synthetic time-series data
np.random.seed(42)
n_samples = 200
dates = pd.date_range(start="2023-01-01", periods=n_samples, freq="D")

# Stationary data: White noise fluctuating around a constant mean of 50
stationary_series = np.random.normal(loc=50, scale=5, size=n_samples)

# Non-stationary data: Random walk with an upward drift (cumulative sum)
random_steps = np.random.normal(loc=0.5, scale=2, size=n_samples)
non_stationary_series = np.cumsum(random_steps)

# Combine into a DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Stationary_Data": stationary_series,
    "Non_Stationary_Data": non_stationary_series
})

# 2. Define a helper function to run and interpret the ADF test
def run_adf_test(series, name):
    print(f"--- ADF Test Results: {name} ---")
    
    # autolag='AIC' automatically selects the optimal number of lags
    result = adfuller(series, autolag="AIC")
    
    adf_stat = result[0]
    p_value = result[1]
    used_lags = result[2]
    critical_values = result[4]
    
    print(f"ADF Statistic : {adf_stat:.4f}")
    print(f"p-value       : {p_value:.4f}")
    print(f"Lags Used     : {used_lags}")
    print("Critical Values:")
    for key, val in critical_values.items():
        print(f"   {key}: {val:.4f}")
        
    # Interpretation using a 5% (0.05) significance threshold
    if p_value <= 0.05:
        print("Conclusion    : Stationary (Reject the null hypothesis)\n")
    else:
        print("Conclusion    : Non-Stationary (Fail to reject the null hypothesis)\n")

# 3. Execute the test on both series
run_adf_test(df["Stationary_Data"], "White Noise (Stationary)")
run_adf_test(df["Non_Stationary_Data"], "Random Walk (Non-Stationary)")

# 4. Make the non-stationary data stationary via first-differencing
df["Differenced_Data"] = df["Non_Stationary_Data"].diff()
run_adf_test(df["Differenced_Data"].dropna(), "Differenced Random Walk")
