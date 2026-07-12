import requests
import pandas as pd
from data_loader import fetch_data
from cointegration import calculate_spread
from ml_filter import train_ml_filter, predict_trade_safety

# --- PASTE YOUR ALPACA KEYS HERE ---
API_KEY = 'PKIEKTW2KPA72VWD4ID52QBFRM'
SECRET_KEY = '7in87Y3SQX3NASE56MKdgaYitfFKvfvKZB6wGfhpVTv6'
BASE_URL = 'https://paper-api.alpaca.markets'
# -----------------------------------

HEADERS = {
    "APCA-API-KEY-ID": API_KEY,
    "APCA-API-SECRET-KEY": SECRET_KEY
}

def get_account_balance():
    """Fetches buying power directly from the Alpaca API."""
    url = f"{BASE_URL}/v2/account"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.json()['buying_power']
    else:
        raise Exception(f"Failed to connect to Alpaca: {response.text}")

def execute_trade(symbol, qty, side):
    """Submits a live paper trade via raw HTTP POST request."""
    url = f"{BASE_URL}/v2/orders"
    payload = {
        "symbol": symbol,
        "qty": str(qty),
        "side": side,
        "type": "market",
        "time_in_force": "gtc"
    }
    
    try:
        response = requests.post(url, json=payload, headers=HEADERS)
        if response.status_code == 200:
            order = response.json()
            print(f"✅ SUCCESS: {side.upper()} order submitted for {qty} shares of {symbol}.")
            print(f"Order ID: {order['id']}")
        else:
            print(f"❌ ORDER FAILED: {response.text}")
    except Exception as e:
        print(f"❌ ERROR: {e}")

if __name__ == "__main__":
    print("Booting up the Algorithmic Trading Node...")
    
    # 1. Check Brokerage Connection
    try:
        buying_power = get_account_balance()
        print(f"Brokerage Connected! Paper Buying Power: ${buying_power}\n")
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        exit()
    
    # 2. Spin up the ML Security Guard
    ml_model = train_ml_filter()
    
    # 3. Fetch current market data (PEP and KO)
    print("\nScanning current market conditions for PEP and KO...")
    prices = fetch_data(['PEP', 'KO'], '2025-06-01', '2026-07-10')
    y = prices['PEP']
    x = prices['KO']
    
    # 4. Calculate Spread and Z-Score
    spread, hedge_ratio = calculate_spread(y, x)
    rolling_mean = spread.rolling(window=21).mean()
    rolling_std = spread.rolling(window=21).std()
    z_score = (spread - rolling_mean) / rolling_std
    
    latest_z = z_score.iloc[-1]
    print(f"Current Z-Score: {latest_z:.2f}")
    
    # 5. The Decision Matrix
    if latest_z > 2.0 or latest_z < -2.0:
        print("🚨 Z-Score threshold breached. Requesting ML clearance...")
        
        is_safe = predict_trade_safety(ml_model, latest_z, velocity=1.2, volume=1.0)
        
        if is_safe:
            print("🟢 ML Security Guard says GO. Executing trades...")
            if latest_z > 2.0:
                execute_trade('PEP', 10, 'sell')
                execute_trade('KO', int(10 * hedge_ratio), 'buy')
            else:
                execute_trade('PEP', 10, 'buy')
                execute_trade('KO', int(10 * hedge_ratio), 'sell')
        else:
            print("🔴 ML Security Guard blocked the trade! Toxic divergence detected.")
    else:
        print("Market is quiet. No edge detected. Holding cash.")