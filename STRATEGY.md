# Strategy & Sweep Design: BTC Scalp Race 4H (btc-race-4h-20261129-1500)

## Objectives & Constraints
1. **Dev Gate**: Net PnL > $0 on the full 24h dev window (1,440 bars).
2. **Race Guardrail**: $\ge 20$ trades on any 240-bar race window (4 hours) AND max drawdown $\le 25\%$.
3. **Cost Structure**: 4 bps fee + 2 bps slippage + constant-product price impact. $1,000 round-trip ~26 bps; $100 round-trip ~13 bps. To trade frequently ($\ge 20$ trades per 240 bars) without bleeding on costs, position size should be optimized ($100-$300) with disciplined take-profit ($\sim 30\text{--}50\text{ bps}$) and stop-loss ($\sim 20\text{--}30\text{ bps}$).
4. **Determinism**: Zero randomness (seeded if needed), no network, no wall clock, byte-identical action logs across runs.

## Prior Lessons (12 Nov Race vs 4H Race)
- 12 Nov winner made only 5 trades over 24h (EMA trend, high PnL +$9.19, low DD 0.30%). However, 5 trades fails the 4H race guardrail of $\ge 20$ trades per 240-bar block.
- Therefore, a pure low-turnover trend bot fails the trade count guardrail. A pure high-frequency scalper bleeds to death on 13–26 bps friction.
- **Solution**: A **Hybrid Trend-Filtered Micro-Scalper**. It only takes scalp entries in the direction of the medium-term trend (e.g. Price > EMA(50)), buying intraday pullbacks ($\sim 15\text{--}30\text{ bps}$ dip below EMA(10)) with small size ($200 USDC), quick take-profit (+35 bps), tight stop-loss (-25 bps), and a max holding time or trailing stop.

## 8-10 Variants to Sweep
1. **v1_trend_low**: EMA(20)/EMA(60) trend follower, full size ($1000), trail stop (5 trades target — control variant).
2. **v2_scalp_fast**: EMA(5)/EMA(20) cross scalper, $200 size, TP +25 bps, SL -20 bps.
3. **v3_dip_buyer**: Buy when price is 20 bps below EMA(10) while EMA(50) is rising, $200 size, TP +35 bps, SL -25 bps.
4. **v4_momentum_break**: Buy when 5-bar return > +30 bps and volume > 1.5x MA(vol), $200 size, TP +40 bps, SL -25 bps.
5. **v5_hybrid_trend_scalp**: Trend filter (Close > EMA(50)) + Dip buyer (buy 15 bps dip below EMA(10)), $200 size, TP +35 bps, SL -20 bps.
6. **v6_hybrid_tighter**: Same as v5 with $150 size, TP +25 bps, SL -15 bps.
7. **v7_hybrid_wider**: Same as v5 with $300 size, TP +50 bps, SL -30 bps.
8. **v8_rsi_dip**: Buy when RSI(14) < 35 and Close > EMA(50), $200 size, TP +35 bps, SL -20 bps.
9. **v9_volatility_grid**: Buy when price drops 25 bps from local 10-bar high, $200 size, TP +35 bps, SL -25 bps.
10. **v10_adaptive_scalp**: Trend filter + Dip buy of 20 bps with equity brake (no trades if equity is 3% under peak), $200 size, TP +40 bps, SL -20 bps.

## Selection Criteria
- **Pass 1**: Full dev window net PnL > $0.
- **Pass 2**: Minimum 20 trades in each of the 6 240-bar blocks of the dev window (or average $\ge 20$ trades per block with positive PnL per block).
- **Pass 3**: Max drawdown < 5%.
- **Robustness**: Plateau test (neighbouring parameters must also be profitable, avoiding isolated spikes).
