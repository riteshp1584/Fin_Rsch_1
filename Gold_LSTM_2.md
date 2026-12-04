# Gold Futures LSTM (Return-Based)

An educational follow-up to [`Gold_LSTM_1.py`](Gold_LSTM_1.py). This script downloads Yahoo Finance daily data for gold futures (`GC=F` by default), trains a compact LSTM to estimate the next session's log return, and converts that estimate into a price for display.

> **Disclaimer:** This is an experimental learning example, not investment advice, a trading strategy, or a dependable forecast. Historical test results do not guarantee future performance.

## What changed from the original

- **Predicts next-session log returns** rather than fitting price levels directly. Returns are generally easier to model across different price levels; the output is converted back to a price for reporting.
- **Uses simple OHLCV-derived features:** open/high/low/close relative to the prior close, log volume, and trailing 5- and 20-session return volatility.
- **Uses chronological train/validation/test splits** (70% / 15% / 15%) rather than a single train/test split.
- **Avoids preprocessing leakage:** feature and target scalers are fitted only on the training period.
- **Uses early stopping** based on the separate validation period and restores the best validation weights.
- **Reports a naive baseline:** compares predictions with an unchanged-price (zero-return) forecast, alongside MAE, RMSE, and return-direction accuracy.
- **Sets a random seed** and can skip plots for headless execution.

The validation and test windows may use observations from before their target date as lookback inputs. That is intentional: those observations would be available when making a one-step-ahead prediction. No future target values are used as model inputs.

## Requirements

Python 3.10 or later is recommended. Install the dependencies with:

```bash
python -m pip install numpy pandas matplotlib scikit-learn yfinance tensorflow
```

TensorFlow installation options vary by operating system and hardware. If installation fails, follow the current [TensorFlow installation guide](https://www.tensorflow.org/install).

## Run

From the repository directory:

```bash
python Gold_LSTM_2.py
```

Optional arguments:

```bash
python Gold_LSTM_2.py --ticker GC=F --start 2015-01-01 --window 60 --epochs 100 --seed 42
```

To run without opening charts:

```bash
python Gold_LSTM_2.py --no-plot
```

- `--ticker`: Yahoo Finance symbol; defaults to `GC=F`.
- `--start`: first history date in `YYYY-MM-DD` format.
- `--window`: number of prior trading sessions supplied to the model.
- `--epochs`: maximum number of training epochs. Early stopping can end training sooner.
- `--seed`: NumPy/Python random seed.
- `--no-plot`: skip the prediction and training-history charts.

The script needs a network connection to download data. Yahoo Finance data availability, terms, and format may change. The displayed next-session date uses a business-day offset and does not account for exchange holidays.

## Output and interpretation

The script prints the held-out test period, LSTM MAE/RMSE, unchanged-price baseline MAE/RMSE, direction accuracy, and an estimated next-session price. It also plots test predictions against actual prices and training/validation loss unless `--no-plot` is supplied.

Use the baseline to put model errors in context. A lower test error on one historical period does not establish that the LSTM has predictive value. This example does not model transaction costs, futures contract rolls, slippage, or risk, and it should not be used to make financial decisions.
