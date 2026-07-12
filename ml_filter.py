import pandas as pd
import numpy as np
import warnings
from sklearn.ensemble import RandomForestClassifier

# Suppress minor warnings for clean terminal output
warnings.filterwarnings("ignore", category=UserWarning)

def train_ml_filter():
    print("Training Machine Learning Filter (Random Forest)...")
    
    # 1. Generate historical training data to teach the model
    # We are simulating 1,000 past trading scenarios
    np.random.seed(42)
    n_samples = 1000
    
    # Features: Z-Score, Spread Velocity, Volume Ratio
    z_scores = np.random.uniform(1.5, 3.5, n_samples)
    velocities = np.random.uniform(0, 5, n_samples)
    volume_ratios = np.random.uniform(0.5, 4.0, n_samples)
    
    X = pd.DataFrame({
        'z_score': z_scores,
        'velocity': velocities,
        'volume_ratio': volume_ratios
    })
    
    # Logic: If price is moving too fast AND volume is spiking, it's a toxic divergence (0).
    # Otherwise, it's a normal mean-reversion, safe to trade (1).
    y = np.where((velocities > 3.0) & (volume_ratios > 2.5), 0, 1)
    
    # 2. Train the model
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    
    print("Model successfully trained! Security guard is online.\n")
    return model

def predict_trade_safety(model, z, velocity, volume):
    """Feeds current market conditions to the ML model to get a Go/No-Go decision."""
    prediction = model.predict([[z, velocity, volume]])
    return prediction[0] == 1

if __name__ == "__main__":
    # Boot up the AI
    model = train_ml_filter()
    
    print("--- Live Market Simulation ---")
    
    # Scenario A: Normal market behavior
    print("\nScenario A: Normal Market (Z=2.1, low velocity, normal volume)")
    safe = predict_trade_safety(model, 2.1, 1.2, 1.0)
    print(f"ML Decision: {'🟢 EXECUTE PAPER TRADE' if safe else '🔴 BLOCK - TOXIC DIVERGENCE'}")
    
    # Scenario B: A company just reported terrible earnings
    print("\nScenario B: Structural Break (Z=2.5, price crashing, massive volume spike)")
    safe = predict_trade_safety(model, 2.5, 4.1, 3.2)
    print(f"ML Decision: {'🟢 EXECUTE PAPER TRADE' if safe else '🔴 BLOCK - TOXIC DIVERGENCE'}")