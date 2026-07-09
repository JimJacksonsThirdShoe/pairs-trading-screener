import yfinance as yf
import pandas as pd

def fetch_data(tickers, start_date, end_date):
    print(f"Downloading market data for {tickers}...")
    
    # yfinance pulls the data straight from Yahoo Finance
    data = yf.download(tickers, start=start_date, end=end_date)['Close']
    
    # Financial data often has gaps (weekends, holidays). 
    # 'ffill' forward-fills the last known price to plug those holes.
    data = data.ffill()
    
    # Drop any remaining completely empty rows just to be safe
    data = data.dropna()
    
    return data

if __name__ == "__main__":
    # We will test this with a classic pair: Exxon (XOM) and Chevron (CVX)
    target_tickers = ['XOM', 'CVX']
    
    # Pull 2 years of daily data
    historical_prices = fetch_data(target_tickers, '2024-01-01', '2026-01-01')
    
    print("\nSuccess! Here are the first 5 days of closing prices:")
    print(historical_prices.head())