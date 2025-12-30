import pandas as pd
from typing import List
from model import load_model
from data_fetcher import fetch_market_data
from config import TICKERS

# ---------------------------
# Transaction Costs / Slippage
# ---------------------------
SLIPPAGE = 0.0005    # 0.05% per trade
COMMISSION = 0.0005  # 0.05% per trade


def backtest_ticker(ticker: str, verbose: bool = True) -> pd.DataFrame:
    """
    Backtest strategy for a single ticker.

    Args:
        ticker (str): Stock ticker symbol
        verbose (bool): Whether to print cumulative return

    Returns:
        pd.DataFrame: DataFrame with signals, strategy returns, and cumulative returns
    """
    df = fetch_market_data(ticker)
    model = load_model(ticker)
    features: List[str] = ["MA_short", "MA_long"]

    # Generate predicted signals
    df["Predicted_Signal"] = model.predict(df[features])

    # Determine which price to use
    price_col = "Adj Close" if "Adj Close" in df.columns else "Close"

    # Compute returns
    df["Returns"] = df[price_col].pct_change().shift(-1).fillna(0)

    # Strategy returns with transaction costs / slippage
    df["Strategy_Returns"] = df["Predicted_Signal"] * df["Returns"]
    df["Strategy_Returns"] -= abs(df["Predicted_Signal"].diff()) * (SLIPPAGE + COMMISSION)

    # Cumulative returns
    df["Cumulative"] = (1 + df["Strategy_Returns"]).cumprod()

    cumulative_return = df["Cumulative"].iloc[-1]
    if verbose:
        print(f"[{ticker}] Cumulative Strategy Return: {cumulative_return:.4f}")

    return df


def backtest_all(tickers: List[str] = TICKERS, verbose: bool = True) -> None:
    """
    Backtest strategy for all tickers in the universe.

    Args:
        tickers (List[str]): List of tickers to backtest
        verbose (bool): Whether to print cumulative returns per ticker
    """
    for ticker in tickers:
        backtest_ticker(ticker, verbose=verbose)
