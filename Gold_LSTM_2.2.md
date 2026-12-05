**Statistical Notes on Gold Prices Analysis using LSTM**

Three Major Problems Without Stationarity

1. Spurious Regressions (Fake Correlations):\
	
	&ensp;• Two completely unrelated series that trend upward over time (for example, Gold prices and SP500 prices, or global sea levels) will show an artificially high R² and significant p-values simply because both drift upward together.\
	&ensp;• Transforming prices into returns (Gold_Ret, SP500_Ret) strips away the trend so you measure true day-to-day economic co-movement.
  
2. Invalid Statistical Tests (Broken t-stats & p-values):\
	
	&ensp;• When a series has a unit root (like Gold with p = 0.94834), its variance grows infinitely over time instead of settling around a fixed average.\
	&ensp;• Standard t-statistics and F-tests no longer follow normal distributions, causing you to falsely conclude a relationship exists when it is just random drift.
  
3. Unreliable Forecasting & Risk Estimates:\
	
	&ensp;• Models trained on non-stationary levels anchor to past price ranges (e.g., Gold at $1,200) and fail badly when the market drifts into a new price regime (e.g., Gold above $2,500+).\
	&ensp;• Stationary series (Gold_Ret, GVZ, VIX) revert to stable statistical properties, making volatility, correlation, and tail-risk estimates valid across different eras.
