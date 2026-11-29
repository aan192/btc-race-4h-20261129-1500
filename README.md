[![make.fun · btc-race-4h-20261129-1500](https://make.fun/badge/btc-race-4h-20261129-1500.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)
[![rank](https://make.fun/badge/btc-race-4h-20261129-1500/aan192/btc-race-4h-20261129-1500/rank.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)
[![reward](https://make.fun/badge/btc-race-4h-20261129-1500/aan192/btc-race-4h-20261129-1500/reward.svg)](https://make.fun/bounty/btc-race-4h-20261129-1500?utm_source=github&utm_medium=readme&utm_campaign=btc-race-4h-20261129-1500)

# BTC Scalp Race 4H Entry: btc-race-4h-20261129-1500

## Strategy Summary
- **Type**: Trend Core + Simultaneous Multi-Leg Entry / Staggered Scale-Out Exit
- **Indicators**: EMA(20) and EMA(60) trend filter with 60-bar return momentum confirmation (> +50 bps).
- **Execution**: 8 simultaneous legs ($125 each, $1,000 total max notional) sent in a single reply to ensure identical fill prices at the next open.
- **Exits**: Staggered take-profit ladder (+50, +100, +150, +200 bps) and wide stop-loss (-100 bps) or trend reversal exit.
- **Determinism**: 100% deterministic (no wall-clock, no network, stdlib only).

## Performance (Dev Window)
- Net PnL: +$10.65 (USDC)
- Fills (Trades): 50
- Max Drawdown: 0.52%
