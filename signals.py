import pandas as pd
from data_loader import fetch_data
from cointegration import calculate_spread

def generate_signals(spread, window=21):
    """Calculates the rolling Z-score to generate buy/sell signals."""
    rolling_mean = spread.rolling(window=window).mean()
    rolling_std = spread.rolling(window=window).std()
    
    # Z-Score Formula: (Current Value - Mean) / Standard Deviation
    z_score = (spread - rolling_mean) / rolling_std
    return z_score

if __name__ == "__main__":
    print("Generating trading signals...")
    
    # Let's test this on Pepsi (PEP) and Coca-Cola (KO)
    tickers = ['PEP', 'KO']
    prices = fetch_data(tickers, '2024-01-01', '2026-01-01')
    
    y = prices['PEP']
    x = prices['KO']
    
    # We reuse the spread calculator you just built!
    spread, hedge_ratio = calculate_spread(y, x)
    
    # Generate the rolling Z-Score
    z_score = generate_signals(spread)
    
    print("\nRecent Z-Scores (Standardized Signals):")
    print(z_score.tail())
    
    print("\nChecking for active trade triggers on the last day...")
    latest_z = z_score.iloc[-1]
    
    if latest_z > 2.0:
        print(f"Signal: SHORT the spread (Z = {latest_z:.2f}). Sell PEP, Buy KO.")
    elif latest_z < -2.0:
        print(f"Signal: BUY the spread (Z = {latest_z:.2f}). Buy PEP, Sell KO.")
    else:
        print(f"Signal: NO TRADE (Z = {latest_z:.2f}). Spread is normal, keep waiting.")