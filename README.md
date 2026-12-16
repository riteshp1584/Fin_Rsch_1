# Financial Research Experiments

A collection of Python experiments and notes for market data analysis, stationarity testing, and experimental financial forecasting. The repository includes gold-futures LSTM models, ADF/KPSS diagnostics, a Finviz stock-data client, and a macro-regime detection prototype.

> **Educational use only:** This repository is for research and learning. Nothing here is investment advice or a production trading system. Financial forecasts are uncertain and may be materially wrong.

## Projects

| Path | Description |
| --- | --- |
| `Gold_LSTM_1.py` | Baseline LSTM that predicts scaled gold-futures prices from a 60-session lookback window. |
| `Gold_LSTM_2.py` | Improved next-session return model using OHLCV-derived features, chronological splits, early stopping, and a naive baseline. |
| `Gold_LSTM_*.md` | Model output logs and notes on stationarity, ADF tests, and LSTM results. |
| `02122026_FR_1.py` | Finviz stock quote client that retrieves institutional ownership data. |
| `02122026_FR_2.py` | Macro-regime detector prototype based on concentration, rates, credit, size, equity/bond, and sector-rotation signals. |
| `Stats/ADF_Test_1.py` | Demonstrates ADF testing on stationary, random-walk, and differenced series. |
| `Stats/ADF_KPSS_1.py` | Compares ADF and KPSS results across several synthetic market scenarios. |
| `Stats/*.md` | Notes and interpretation of stationarity tests and modeling implications. |

## Requirements

Python 3.10 or later is recommended. The exact dependencies vary by script:

- Market data, pandas, NumPy, and plotting: `yfinance`, `pandas`, `numpy`, `matplotlib`
- LSTM models: `scikit-learn`, `tensorflow`
- Stationarity tests: `statsmodels`
- Finviz client: `requests`, `beautifulsoup4`, `lxml`

Install the most common dependencies with:

```bash
python -m pip install numpy pandas matplotlib scikit-learn yfinance tensorflow statsmodels requests beautifulsoup4 lxml
```

TensorFlow installation varies by operating system and hardware. Refer to the [official TensorFlow installation guide](https://www.tensorflow.org/install) if the package cannot be installed directly.

## Gold Futures LSTM

Run the improved model from the repository root:

```bash
python Gold_LSTM_2.py
```

Common options:

```bash
python Gold_LSTM_2.py --ticker GC=F --start 2015-01-01 --window 60 --epochs 100 --seed 42
```

Use `--no-plot` to run in a headless environment:

```bash
python Gold_LSTM_2.py --no-plot
```

The scripts download historical data from Yahoo Finance, so network access and Yahoo Finance data availability are required. The improved model:

- Predicts next-session log returns instead of directly fitting price levels.
- Uses relative OHLC levels, log volume, and trailing volatility features.
- Uses 70%/15%/15% chronological training, validation, and test splits.
- Fits preprocessing scalers only on the training period.
- Uses early stopping and compares against an unchanged-price baseline.
- Reports MAE, RMSE, and directional accuracy.

The baseline price-level model can also be run:

```bash
python Gold_LSTM_1.py --ticker GC=F --start 2015-01-01 --window 60 --epochs 20
```

## Finviz Institutional Ownership

Fetch the institutional ownership fields for a ticker:

```bash
python 02122026_FR_1.py AAPL
```

The script makes rate-limited requests to Finviz and caches results in memory. No Finviz API key is required, but HTML structure changes or website access restrictions may affect parsing.

## Stationarity Diagnostics

Run the synthetic ADF example:

```bash
python Stats/ADF_Test_1.py
```

Run the combined ADF/KPSS scenario comparison:

```bash
python Stats/ADF_KPSS_1.py
```

The scripts demonstrate:

- ADF distinguishes unit-root and stationary series.
- KPSS tests the opposite null hypothesis: that a series is stationary.
- Agreement or disagreement between ADF and KPSS can inform whether differencing or a trend specification is appropriate.
- Raw prices and other persistent levels can create spurious relationships in standard regression models.

## Macro-Regime Prototype

The prototype computes cross-asset regime components and writes timestamped JSON and Markdown reports.

```bash
export FMP_API_KEY=YOUR_KEY
python 02122026_FR_2.py --output-dir ./reports --days 600
```

With no FMP API key, the script is designed to fall back to Yahoo Finance through `yfinance`. It analyzes market concentration, the yield curve, credit conditions, size factor, equity/bond behavior, and sector rotation.

> The orchestrator references a supporting module layout that is not included at the repository root. Those supporting modules must be available on the Python import path before this prototype can run as written.

## Data and Reproducibility

- Market data are downloaded at runtime; historical results can change as source data is corrected or as source availability changes.
- The scripts use the default ticker `GC=F` unless another ticker is supplied.
- Training uses fixed seeds where provided, but TensorFlow behavior can still differ across versions and hardware.
- Evaluation metrics describe past samples only and do not guarantee future performance.

## Important Limitations

- These models do not include trading costs, futures roll yield, slippage, margin, or market-impact assumptions.
- The code does not implement live trading or execution.
- A low MAE or RMSE on a historical test period does not establish predictive value.
- External websites and APIs can change or impose rate limits or access restrictions.
