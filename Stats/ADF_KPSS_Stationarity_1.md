Ritesh: So it is preferred to run X and Y data on ADF statistic and then KPSS statistic before considering them as inputs for correlation, regression and causality modeling tests?

Yes—running ADF and KPSS on both $X$ and $Y$ before correlation, regression, or Granger causality modeling is strong econometric practice. It prevents spurious regressions (when non-stationary levels trend together artificially), invalid test statistics, and mis-specified VAR/Granger causality models (standard Granger causality tests assume stationary series).

1. Why Test Both $X$ and $Y$ Before Modeling

- Correlation & OLS Regression: Correlating or regressing two non-stationary (I(1)) series can produce high $R^2$ and significant $t$-statistics even when $X$ and $Y$ are independent. Converting non-stationary series to stationary returns or changes makes standard inference reliable.

- Granger Causality & VAR: Standard Granger causality $F$-tests rely on asymptotic distributions that require stationary series (I(0)). If series are non-stationary I(1) without cointegration, standard Granger tests can be distorted.

- Asymmetric Integration Orders: In your workflow, $X$ (such as ^GVZ or ^VIX shocks) and $Y$ (such as gold returns) can behave differently—one might be stationary in changes while levels remain persistent. Testing each series separately avoids forcing a single transformation blindly.

2. Recommended Pre-Modeling Sequence

- Test levels first: Run ADF and KPSS on raw levels (or log levels for prices like gold) using 'c' and, where a drift is plausible, 'ct'.

- Apply the joint ADF + KPSS decision:

  - Both agree stationary (I(0)): Keep in levels (or log levels).
 
  - ADF fails to reject + KPSS rejects (I(1)): Use first differences or log returns (Gold_Ret, dln_GVZ, dln_VIX) for standard correlation, OLS, and Granger causality.
 
  - Mixed / conflicting signals: Check for structural breaks or regime shifts (e.g., volatility spikes or monetary shifts) before choosing a specification.
 
3. Re-verify transformed series: Run ADF and KPSS on the differenced or log-return series to confirm stationarity before fitting regressions or causality tests.

4. When You Might Deviate From Differencing

- Cointegration / VECM: If two price or level series share a long-run equilibrium relationship (I(1) series that are cointegrated), a Vector Error Correction Model (VECM) uses level cointegrating terms alongside differences rather than discarding long-run information completely.

- Regime indicators: Thresholds or regime dummies (such as high vs. low ^VIX states) are often defined from volatility levels even when return regressions use stationary changes.

Here is a workflow diagram illustrating the step-by-step sequence of stationarity diagnostics and econometric tests for your gold price, ^GVZ, and ^VIX analysis:

<img width="1344" height="756" alt="image" src="https://github.com/user-attachments/assets/dc4753d6-efc8-4606-a174-ec9726a61ae5" />

**Sequence of Steps in the Workflow**

1. Data Ingestion & Alignment: Pull daily market series (GC=F or GLD, ^GVZ, ^VIX, and ^GSPC) from Yahoo Finance and align trading dates without missing values.
   
2. Level Stationarity Testing (ADF + KPSS): Run both ADF (unit-root null) and KPSS (stationarity null) across both $X$ (volatility series) and $Y$ (gold series), choosing 'c' or 'ct' based on whether a deterministic trend is plausible.

3. Classification & Transformation:

- Keep series in levels if both tests indicate stationary I(0) behavior.
  
- Compute log returns or first/log differences (Gold_Ret, dln_GVZ, dln_VIX) if non-stationary (I(1)) or difference-stationary.

- Flag mixed/conflicting outcomes to check for structural breaks or volatility regimes.

4. Post-Transformation Re-Verification: Re-run ADF and KPSS on the transformed series to confirm I(0) stationarity before fitting linear or lag-based models.

5. Statistical & Econometric Modeling: Proceed to Pearson/Spearman and rolling correlations, Newey-West HAC OLS regression, quantile regression across return tails, and VAR lag selection with Granger causality testing.


