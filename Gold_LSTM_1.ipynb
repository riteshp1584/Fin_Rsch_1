# Saved in Google Colab at 0212026_FR_1.ipynb

"""Educational gold-futures price prediction example using an LSTM.

Uses Yahoo Finance's GC=F continuous gold futures data. Predictions are
experimental and are not investment advice.
"""

import argparse
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense, Dropout, Input, LSTM


def download_close_prices(ticker: str, start: str) -> pd.Series:
    """Download adjusted daily close prices and normalize yfinance's columns."""
    data = yf.download(
        ticker,
        start=start,
        auto_adjust=True,
        progress=False,
    )
    if data.empty:
        raise ValueError(f"No price data returned for {ticker!r}.")

    close = data["Close"]
    # Recent yfinance versions may return a DataFrame with ticker columns.
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]

    close = close.dropna().astype(float)
    close.name = "Close"

    if len(close) < 100:
        raise ValueError("Not enough historical data to train and evaluate the model.")
    return close


def make_windows(
    values: np.ndarray,
    first_target: int,
    end_target: int,
    window: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Build lookback windows for target indices in [first_target, end_target)."""
    X = np.array([values[i - window : i, 0] for i in range(first_target, end_target)])
    y = np.array([values[i, 0] for i in range(first_target, end_target)])
    return X.reshape(-1, window, 1), y


def train_and_evaluate(
    prices: pd.Series,
    window: int = 60,
    epochs: int = 20,
) -> None:
    if len(prices) <= window + 10:
        raise ValueError(f"Need more than {window + 10} observations for this window size.")

    # Split chronologically. Fit the scaler only on training data to avoid leakage.
    split_at = int(len(prices) * 0.8)
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaler.fit(prices.iloc[:split_at].to_numpy().reshape(-1, 1))
    scaled = scaler.transform(prices.to_numpy().reshape(-1, 1))

    X_train, y_train = make_windows(scaled, window, split_at, window)
    X_test, y_test = make_windows(scaled, split_at, len(scaled), window)

    model = Sequential(
        [
            Input(shape=(window, 1)),
            LSTM(50, return_sequences=True),
            Dropout(0.2),
            LSTM(50),
            Dropout(0.2),
            Dense(25, activation="relu"),
            Dense(1),
        ]
    )
    model.compile(optimizer="adam", loss="mean_squared_error")
    history = model.fit(
        X_train,
        y_train,
        epochs=epochs,
        batch_size=32,
        validation_split=0.1,
        shuffle=False,
        verbose=1,
    )

    predicted_scaled = model.predict(X_test, verbose=0)
    predicted = scaler.inverse_transform(predicted_scaled).ravel()
    actual = scaler.inverse_transform(y_test.reshape(-1, 1)).ravel()
    test_dates = prices.index[split_at:]

    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    print(f"\nTest MAE:  ${mae:,.2f} per troy ounce")
    print(f"Test RMSE: ${rmse:,.2f} per troy ounce")

    # One-step estimate from the latest available lookback window.
    latest_window = scaled[-window:].reshape(1, window, 1)
    next_scaled = model.predict(latest_window, verbose=0)
    next_price = scaler.inverse_transform(next_scaled)[0, 0]
    print(f"Estimated next-session price: ${next_price:,.2f} per troy ounce")
    print("This is an experimental model output, not a reliable forecast or advice.")

    fig, axes = plt.subplots(2, 1, figsize=(12, 9), constrained_layout=True)

    axes[0].plot(test_dates, actual, label="Actual")
    axes[0].plot(test_dates, predicted, label="Predicted")
    axes[0].set_title("Gold Futures: Actual vs. LSTM Predictions")
    axes[0].set_ylabel("USD per troy ounce")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    axes[1].plot(history.history["loss"], label="Training loss")
    axes[1].plot(history.history["val_loss"], label="Validation loss")
    axes[1].set_title("Training History")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Mean squared error")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description="Train an LSTM gold-futures price predictor.")
    parser.add_argument("--ticker", default="GC=F", help="Yahoo Finance ticker (default: GC=F)")
    parser.add_argument("--start", default="2015-01-01", help="History start date (YYYY-MM-DD)")
    parser.add_argument("--window", type=int, default=60, help="Lookback window in trading days")
    parser.add_argument("--epochs", type=int, default=20, help="Training epochs")
    
    # Safely handle execution inside interactive notebooks where sys.argv has Jupyter arguments
    if "ipykernel" in sys.modules:
        args = parser.parse_args([])
    else:
        args = parser.parse_args()

    prices = download_close_prices(args.ticker, args.start)
    print(
        f"Loaded {len(prices)} daily observations for {args.ticker} "
        f"from {prices.index.min().date()} to {prices.index.max().date()}."
    )
    train_and_evaluate(prices, window=args.window, epochs=args.epochs)


if __name__ == "__main__":
    main()

