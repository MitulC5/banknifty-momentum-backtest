# Bank Nifty — 5-Day Momentum Backtest
A systematic momentum strategy backtested on Bank Nifty daily OHLCV data (2018–2024).

## Key Concepts:
Momentum: Assets with positive recent returns tend to continue short-term

Look-Ahead Bias: Avoided via signal.shift(1) — today's signal trades tomorrow

Sharpe Ratio: Annualized excess return ÷ annualized volatility (× √252)

CAGR: Compound Annual Growth Rate from cumulative product of daily returns

Max Drawdown: Largest peak-to-trough loss in the equity curve

## Results

| Metric        | Value   |
|---------------|---------|
| Sharpe Ratio  | *0.32* |
| CAGR          | *10.72%* |
| Max Drawdown  | *-16.63%* |
| Data Period   | Jan 2018 – Dec 2024 |
| Universe      | Bank Nifty (`^NSEBANK`) via yfinance |
| Risk-Free Rate| 6.5% p.a. (India T-bill) |


## Equity Curve

![Equity Curve](equity_curve.png)