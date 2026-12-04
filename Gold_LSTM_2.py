"""Educational gold-futures next-day return model using an LSTM.

Uses Yahoo Finance daily OHLCV data. This experimental example is not
investment advice and is not intended for live trading.
"""

import argparse
import random

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.preprocessing import StandardScaler
from tensorflow.keras import Sequential
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.layers import Dense, Dropout, Input, LSTM


def download_ohlcv(ticker: str, start: str) -> pd.DataFrame:
    """Download adjusted daily OHLCV data and normalize yfinance columns."""
    data = yf.download(ticker, start=start, auto_adjust=True, progress=False)
    if data.empty:
        raise ValueError(f"No price data returned for {ticker!r}.")

    # yfinance may return a MultiIndex even for a single ticker.
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    required = ["Open", "High", "Low", "Close", "Volume"]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Yahoo Finance data is missing columns: {', '.join(missing)}")

    data = data[required].apply(pd.to_numeric, errors="coerce").dropna()
    if len(data) < 150:
        raise ValueError("Not enough historical observations; use a longer date range.")
    return data


def make_features(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Create causal, scale-friendly features and next-day log-return targets."""
    previous_close = data["Close"].shift(1)
    daily_return = np.log(data["Close"] / previous_close)

    features = pd.DataFrame(index=data.index)
    # Relative OHLC levels avoid relying on the absolute price scale.
    for column in ("Open", "High", "Low", "Close"):
        features[f"{column.lower()}_to_previous_close"] = np.log(data[column] / previous_close)
    features["log_volume"] = np.log1p(data["Volume"].clip(lower=0))
    features["return_5d_volatility"] = daily_return.rolling(5).std()
    features["return_20d_volatility"] = daily_return.rolling(20).std()

    # At target date t, the model only receives rows before t; all features
    # are computed from that row and earlier observations (no future inputs).
    target = daily_return.rename("next_day_log_return")
    valid = features.notna().all(axis=1) & target.notna()
    return features.loc[valid], target.loc[valid]


def make_windows(
    features: np.ndarray,
    targets: np.ndarray,
    first_target: int,
    end_target: int,
    window: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Build windows ending before each target index in [first_target, end_target)."""
    indices = range(max(first_target, window), end_target)
    X = np.array([features[i - window : i] for i in indices], dtype=np.float32)
    y = np.array([targets[i] for i in indices], dtype=np.float32)
    if len(X) == 0:
        return np.empty((0, window, features.shape[1]), dtype=np.float32), y
    return X, y


def train_and_evaluate(
    data: pd.DataFrame,
    ticker: str,
    window: int = 60,
    epochs: int = 100,
    show_plot: bool = True,
) -> None:
    if window < 5:
        raise ValueError("Window size must be at least 5 trading days.")
    if epochs < 1:
        raise ValueError("Epochs must be at least 1.")

    features, targets = make_features(data)
    n_rows = len(features)
    train_end = int(n_rows * 0.70)
    validation_end = int(n_rows * 0.85)
    if train_end <= window + 10 or validation_end <= train_end or n_rows <= validation_end:
        raise ValueError("Not enough data for the requested window and chronological splits.")

    # Fit preprocessing only on the training period. Validation/test windows may
    # use earlier historical inputs, as they would in real one-step forecasting.
    feature_scaler = StandardScaler().fit(features.iloc[:train_end])
    target_scaler = StandardScaler().fit(targets.iloc[window:train_end].to_numpy().reshape(-1, 1))
    scaled_features = feature_scaler.transform(features).astype(np.float32)
    scaled_targets = target_scaler.transform(targets.to_numpy().reshape(-1, 1)).ravel().astype(np.float32)

    X_train, y_train = make_windows(scaled_features, scaled_targets, window, train_end, window)
    X_validation, y_validation = make_windows(
        scaled_features, scaled_targets, train_end, validation_end, window
    )
    X_test, y_test = make_windows(
        scaled_features, scaled_targets, validation_end, n_rows, window
    )
    if not len(X_train) or not len(X_validation) or not len(X_test):
        raise ValueError("A data split produced no windows; reduce --window or use more data.")

    model = Sequential(
        [
            Input(shape=(window, features.shape[1])),
            LSTM(32),
            Dropout(0.2),
            Dense(16, activation="relu"),
            Dense(1),
        ]
    )
    model.compile(optimizer="adam", loss="mean_squared_error")
    early_stopping = EarlyStopping(
        monitor="val_loss", patience=10, restore_best_weights=True
    )
    history = model.fit(
        X_train,
        y_train,
        validation_data=(X_validation, y_validation),
        epochs=epochs,
        batch_size=32,
        shuffle=False,
        callbacks=[early_stopping],
        verbose=1,
    )

    predicted_scaled = model.predict(X_test, verbose=0)
    predicted_returns = target_scaler.inverse_transform(predicted_scaled).ravel()
    actual_returns = target_scaler.inverse_transform(y_test.reshape(-1, 1)).ravel()

    # Convert the predicted next-day return into a price for readable error metrics.
    test_positions = np.arange(max(validation_end, window), n_rows)
    test_dates = features.index[test_positions]
    previous_close = data.loc[test_dates, "Close"].to_numpy(dtype=float) / np.exp(
        targets.loc[test_dates].to_numpy(dtype=float)
    )
    actual_prices = data.loc[test_dates, "Close"].to_numpy(dtype=float)
    predicted_prices = previous_close * np.exp(predicted_returns)
    baseline_prices = previous_close  # zero-return / unchanged-price baseline

    mae = mean_absolute_error(actual_prices, predicted_prices)
    rmse = np.sqrt(mean_squared_error(actual_prices, predicted_prices))
    baseline_mae = mean_absolute_error(actual_prices, baseline_prices)
    baseline_rmse = np.sqrt(mean_squared_error(actual_prices, baseline_prices))
    directional_accuracy = np.mean(np.sign(predicted_returns) == np.sign(actual_returns))

    print(f"\nChronological test period: {test_dates[0].date()} to {test_dates[-1].date()}")
    print(f"LSTM test MAE:       ${mae:,.2f} per troy ounce")
    print(f"LSTM test RMSE:      ${rmse:,.2f} per troy ounce")
    print(f"Unchanged-price MAE: ${baseline_mae:,.2f} per troy ounce")
    print(f"Unchanged-price RMSE:${baseline_rmse:,.2f} per troy ounce")
    print(f"Return direction accuracy: {directional_accuracy:.1%}")

    latest_window = scaled_features[-window:].reshape(1, window, features.shape[1])
    next_return_scaled = model.predict(latest_window, verbose=0)
    next_log_return = target_scaler.inverse_transform(next_return_scaled)[0, 0]
    latest_close = float(data["Close"].iloc[-1])
    next_price = latest_close * np.exp(next_log_return)
    next_date = data.index[-1] + pd.offsets.BDay(1)
    print(f"Estimated next-session price ({next_date.date()}): ${next_price:,.2f}")
    print("Experimental model output only; not a reliable forecast or investment advice.")

    if show_plot:
        fig, axes = plt.subplots(2, 1, figsize=(12, 9), constrained_layout=True)
        axes[0].plot(test_dates, actual_prices, label="Actual")
        axes[0].plot(test_dates, predicted_prices, label="LSTM prediction")
        axes[0].plot(test_dates, baseline_prices, label="Unchanged-price baseline", alpha=0.7)
        axes[0].set_title(f"{ticker}: Next-session Gold Futures Price")
        axes[0].set_ylabel("USD per troy ounce")
        axes[0].legend()
        axes[0].grid(alpha=0.3)

        axes[1].plot(history.history["loss"], label="Training loss")
        axes[1].plot(history.history["val_loss"], label="Validation loss")
        axes[1].set_title("Training History")
        axes[1].set_xlabel("Epoch")
        axes[1].set_ylabel("Mean squared error (standardized return)")
        axes[1].legend()
        axes[1].grid(alpha=0.3)
        plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Train an experimental LSTM gold-futures return model."
    )
    parser.add_argument("--ticker", default="GC=F", help="Yahoo Finance ticker (default: GC=F)")
    parser.add_argument("--start", default="2015-01-01", help="History start date (YYYY-MM-DD)")
    parser.add_argument("--window", type=int, default=60, help="Lookback window in trading days")
    parser.add_argument("--epochs", type=int, default=100, help="Maximum training epochs")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--no-plot", action="store_true", help="Skip the plots")
    args = parser.parse_args()

    random.seed(args.seed)
    np.random.seed(args.seed)

    data = download_ohlcv(args.ticker, args.start)
    print(
        f"Loaded {len(data)} daily observations for {args.ticker} "
        f"from {data.index.min().date()} to {data.index.max().date()}."
    )
    train_and_evaluate(
        data,
        ticker=args.ticker,
        window=args.window,
        epochs=args.epochs,
        show_plot=not args.no_plot,
    )


if __name__ == "__main__":
    main()
