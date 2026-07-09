import pandas as pd
import statsmodels.api as sm
from statsmodels.tsa.stattools import coint
from data_loader import fetch_data

def calculate_spread(y, x):
    """Calculates the hedge ratio using OLS regression and returns the spread."""
    # Add a constant for the intercept
    x_with_constant = sm.add_constant(x)
    
    # Run the regression: y = beta * x + intercept
    model = sm.OLS(y, x_with_constant).fit()
    
    # Extract the beta (hedge ratio)
    hedge_ratio = model.params.iloc[1]
    
    # Calculate the spread
    spread = y - (hedge_ratio * x)
    return spread, hedge_ratio

def test_cointegration(y, x):
    """Runs the ADF test to check for cointegration."""
    score, p_value, _ = coint(y, x)
    return p_value

if __name__ == "__main__":
    print("Fetching data to test for cointegration...")
    tickers = ['XOM', 'CVX']
    
    # Notice how we reuse the function from your first script!
    prices = fetch_data(tickers, '2024-01-01', '2026-01-01')
    
    y = prices['CVX']
    x = prices['XOM']
    
    print("\nCalculating hedge ratio and spread...")
    spread, hedge_ratio = calculate_spread(y, x)
    
    print(f"Hedge Ratio (Beta): {hedge_ratio:.4f}")
    print(f"For every 1 share of CVX, we short {hedge_ratio:.4f} shares of XOM.")
    
    print("\nRunning Augmented Dickey-Fuller Test...")
    p_value = test_cointegration(y, x)
    
    print(f"P-Value: {p_value:.4f}")
    if p_value < 0.05:
        print("Result: STRONG COINTEGRATION (p < 0.05). These two are a great pair to trade!")
    else:
        print("Result: No cointegration. Do not trade this pair.")