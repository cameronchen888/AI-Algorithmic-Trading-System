import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
from data_fetcher import fetch_market_data
from typing import Any

def train_model(ticker: str) -> None:
    """
    Train a RandomForest model for the given ticker.
    """
    df = fetch_market_data(ticker)
    features = ['MA_short', 'MA_long']
    X = df[features]
    y = df['Signal']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    print(f"[{ticker}] Training Accuracy: {model.score(X_test, y_test):.2f}")
    joblib.dump(model, f'{ticker}_model.pkl')

def load_model(ticker: str) -> Any:
    """
    Load trained model for a given ticker.
    """
    return joblib.load(f'{ticker}_model.pkl')
