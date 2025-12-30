import yfinance as yf
import pandas as pd
from datetime import datetime
from typing import Optional

from config import START_DATE, MOVING_AVERAGE_SHORT, MOVING_AVERAGE_LONG


def fetch_market_data(ticker: str) -> pd.DataFrame:
    """
    Fetch historical market data and compute technical indicators.

    Args:
        ticker (str): Stock ticker symbol

    Returns:
        pd.DataFrame: Cleaned dataframe with indicators and signals
    """

    end_date = datetime.today().strftime("%Y-%m-%d")

    df: Optional[pd.DataFrame] = yf.download(
        ticker,
        start=START_DATE,
        end=end_date,
        progress=False
    )

    if df is None or df.empty:
        raise ValueError(f"No data returned for ticker {ticker}")

    assert isinstance(df, pd.DataFrame)

    # Use adjusted close if available
    price_col = "Adj Close" if "Adj Close" in df.columns else "Close"

    # Compute moving averages
    df["MA_short"] = df[price_col].rolling(MOVING_AVERAGE_SHORT).mean()
    df["MA_long"] = df[price_col].rolling(MOVING_AVERAGE_LONG).mean()

    # Generate signals
    df["Signal"] = 0
    df.loc[df["MA_short"] > df["MA_long"], "Signal"] = 1   # Buy
    df.loc[df["MA_short"] < df["MA_long"], "Signal"] = -1  # Sell

    # Drop incomplete rows
    df = df.dropna()

    # Ensure enough data remains
    if len(df) < MOVING_AVERAGE_LONG:
        raise ValueError(f"Insufficient data after cleaning for {ticker}")

    # Add pct returns for backtesting
    df["Returns"] = df[price_col].pct_change().fillna(0)

    return df
