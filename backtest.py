import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ── 1. Download Data ──────────────────────────────────────────────────────────
print("Downloading Bank Nifty data...")
df = yf.download("^NSEBANK", start="2018-01-01", end="2024-12-31", auto_adjust=True)
df = df[['Close']].dropna()
df.columns = ['Close']

# ── 2. Returns & Signal ───────────────────────────────────────────────────────
df['daily_return'] = df['Close'].pct_change()
df['5d_return']    = df['Close'].pct_change(5)
df['signal']       = (df['5d_return'] > 0).astype(int)

# ── 3. Strategy Returns (shift to avoid look-ahead bias) ─────────────────────
df['strategy_return'] = df['signal'].shift(1) * df['daily_return']
df.dropna(inplace=True)

# ── 4. Metrics ────────────────────────────────────────────────────────────────
# Risk-free rate: India T-bill ~6.5% annualized → daily
risk_free_daily  = 0.065 / 252
excess_return    = df['strategy_return'] - risk_free_daily

sharpe = (excess_return.mean() * 252) / (excess_return.std() * np.sqrt(252))

total_return = (1 + df['strategy_return']).prod()
n_years      = len(df) / 252
cagr         = total_return ** (1 / n_years) - 1

cumulative   = (1 + df['strategy_return']).cumprod()
rolling_max  = cumulative.cummax()
drawdown     = (cumulative - rolling_max) / rolling_max
max_drawdown = drawdown.min()

print(f"\n{'='*40}")
print(f"  Bank Nifty 5-Day Momentum Backtest")
print(f"{'='*40}")
print(f"  Period       : 2018-01-01 → 2024-12-31")
print(f"  Sharpe Ratio : {sharpe:.2f}")
print(f"  CAGR         : {cagr*100:.2f}%")
print(f"  Max Drawdown : {max_drawdown*100:.2f}%")
print(f"{'='*40}\n")

# ── 5. Benchmark: Buy & Hold ──────────────────────────────────────────────────
bh_cumulative = (1 + df['daily_return']).cumprod()

# ── 6. Plot ───────────────────────────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8), gridspec_kw={'height_ratios': [3, 1]})
fig.suptitle('Bank Nifty — 5-Day Momentum Strategy', fontsize=14, fontweight='bold')

ax1.plot(cumulative.index, cumulative.values, label='Momentum Strategy', color='#2196F3', linewidth=1.5)
ax1.plot(bh_cumulative.index, bh_cumulative.values, label='Buy & Hold', color='#FF9800', linewidth=1.5, alpha=0.7)
ax1.set_ylabel('Portfolio Value (starting at 1)')
ax1.legend()
ax1.grid(alpha=0.3)
ax1.set_title(f'Sharpe: {sharpe:.2f}  |  CAGR: {cagr*100:.1f}%  |  Max DD: {max_drawdown*100:.1f}%', fontsize=10)

ax2.fill_between(drawdown.index, drawdown.values * 100, 0, color='#F44336', alpha=0.4, label='Drawdown %')
ax2.set_ylabel('Drawdown (%)')
ax2.set_xlabel('Date')
ax2.legend()
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig('equity_curve.png', dpi=150, bbox_inches='tight')
print("Chart saved → equity_curve.png")
