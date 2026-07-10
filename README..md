# Pairs Trader with Random Forest Risk Filter

## Overview
This project outlines the architecture and methodology of an autonomous pairs-trading execution node. The system is designed to identify statistical anomalies between highly correlated equities, compute real-time mean-reversion probabilities, and execute trades programmatically. 

To prevent capital destruction during fundamental market regime shifts, the statistical core is gated by a **Machine Learning (Random Forest) classification model** that evaluates the toxicity of price divergence before allowing execution.

---

## System Architecture

The engine is built on four foundational pillars, prioritizing risk management and stateless execution over complex local dependencies.

### 1. Market Data Ingestion & Asset Selection
* **Target Pair:** PepsiCo (PEP) and Coca-Cola (KO). Chosen for their historic macroeconomic correlation, shared sector exposure, and similar geopolitical supply-chain risks.
* **Data Pipeline:** Historical and real-time market data fetched to compute rolling correlations and establish a baseline for normal pricing behavior.

### 2. The Statistical Core (Cointegration & OLS)
Instead of relying on simple price ratios, the system uses **Ordinary Least Squares (OLS) regression** to calculate the dynamic spread between the two assets. 
* **Z-Score Tracking:** The spread is normalized into a rolling Z-score to quantify standard deviations from the historical mean. 
* **Execution Threshold:** A Z-score threshold of ±2.0 is utilized as the primary signal for a statistically significant divergence, triggering the evaluation phase.

### 3. Machine Learning Risk Filter
A fundamental flaw in pure statistical arbitrage is the assumption that all divergences will revert. To solve this, execution is gated by a Machine Learning model.
* **Model:** Random Forest Classifier.
* **Function:** When a ±2.0 Z-score is breached, the model evaluates underlying market metrics (e.g., tick velocity, volume spikes) to determine if the divergence is a temporary market inefficiency (Safe) or a fundamental regime shift (Toxic).
* **Action:** The engine strictly holds cash unless the ML model clears the trade.

### 4. Stateless REST Execution
To eliminate package dependency conflicts and reduce latency, the execution module bypasses heavy brokerage SDKs. Orders are constructed mathematically (applying calculated hedge ratios) and routed directly to the brokerage servers via raw HTTP POST requests.

---

## Strategic Takeaways
This architecture demonstrates that successful quantitative systems require more than just identifying mathematical anomalies; they require layered, dynamic risk management frameworks to survive structural market shifts.
