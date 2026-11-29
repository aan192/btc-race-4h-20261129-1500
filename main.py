#!/usr/bin/env python3
"""BTC scalp race bot (btc-race-4h-20261129-1500) — Python 3.13 stdlib only.
Trend bot with 8 simultaneous legs ($125 each) sent in ONE reply.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYMBOL = "CBBTC"
FAST_SPAN = 20
SLOW_SPAN = 60
LEG_NOTIONAL = 125_000_000  # $125 per leg
NUM_LEGS = 8  # 8 legs = $1000 total in one batch
MAX_SLIPPAGE_BPS = 100

class Ema:
    def __init__(self, span):
        self.span = span
        self.warm = []
        self.value = None

    def step(self, close):
        if self.value is not None:
            self.value += (2.0 / (self.span + 1)) * (close - self.value)
            return
        self.warm.append(close)
        if len(self.warm) == self.span:
            self.value = sum(self.warm) / self.span

fast = Ema(FAST_SPAN)
slow = Ema(SLOW_SPAN)
closes = []
peak_equity = 1_000_000_000
entered = False
cooldown = 0

def on_batch(state, batch):
    global peak_equity, entered, cooldown
    bar = None
    for b in batch["bars"]:
        if b["symbol"] == SYMBOL:
            bar = b
    if bar is None:
        closes.append(None)
        return []

    close = float(bar["c"]) / 100000.0
    closes.append(close)
    fast.step(close)
    slow.step(close)
    
    current_equity = state.cash
    for sym, held in state.positions.items():
        v = state.value(sym, held.qty)
        if v is not None:
            current_equity += v
    peak_equity = max(peak_equity, current_equity)
    in_drawdown = (peak_equity - current_equity) * 10000 >= peak_equity * 500

    orders = []
    
    ret60 = 0.0
    if len(closes) >= 60 and closes[-60] is not None and closes[-60] > 0:
        ret60 = (close - closes[-60]) / closes[-60] * 10000

    has_position = SYMBOL in state.positions
    held = state.positions.get(SYMBOL)

    if cooldown > 0:
        cooldown -= 1
        return []

    if has_position and held is not None:
        val = state.value(SYMBOL, held.qty)
        cost = held.cost
        pnl_bps = (val - cost) * 10000 // cost if cost > 0 else 0
        
        should_exit = False
        if pnl_bps <= -100:
            should_exit = True
        elif fast.value is not None and slow.value is not None and slow.value > fast.value:
            should_exit = True

        if should_exit:
            orders.append({
                "side": "sell",
                "client_id": f"exit-{state.seq}",
                "symbol": SYMBOL,
                "qty": str(held.qty),
                "max_slippage_bps": MAX_SLIPPAGE_BPS
            })
            entered = False
            cooldown = 20
        elif pnl_bps >= 200 and held.qty > 0:
            orders.append({
                "side": "sell",
                "client_id": f"tp4-{state.seq}",
                "symbol": SYMBOL,
                "qty": str(held.qty),
                "max_slippage_bps": MAX_SLIPPAGE_BPS
            })
            entered = False
            cooldown = 10
        elif pnl_bps >= 150 and held.qty >= 2:
            part = held.qty * 3 // 4
            if part > 0 and val * 3 // 4 >= 1_000_000:
                orders.append({
                    "side": "sell",
                    "client_id": f"tp3-{state.seq}",
                    "symbol": SYMBOL,
                    "qty": str(part),
                    "max_slippage_bps": MAX_SLIPPAGE_BPS
                })
        elif pnl_bps >= 100 and held.qty >= 3:
            part = held.qty // 2
            if part > 0 and val // 2 >= 1_000_000:
                orders.append({
                    "side": "sell",
                    "client_id": f"tp2-{state.seq}",
                    "symbol": SYMBOL,
                    "qty": str(part),
                    "max_slippage_bps": MAX_SLIPPAGE_BPS
                })
        elif pnl_bps >= 50 and held.qty >= 4:
            part = held.qty // 4
            if part > 0 and val // 4 >= 1_000_000:
                orders.append({
                    "side": "sell",
                    "client_id": f"tp1-{state.seq}",
                    "symbol": SYMBOL,
                    "qty": str(part),
                    "max_slippage_bps": MAX_SLIPPAGE_BPS
                })
    elif not in_drawdown and not entered:
        if fast.value is not None and slow.value is not None:
            trend_ok = fast.value > slow.value and ret60 > 50.0
            if trend_ok:
                total_notional_needed = LEG_NOTIONAL * NUM_LEGS
                if total_notional_needed <= state.cash:
                    for i in range(NUM_LEGS):
                        orders.append({
                            "side": "buy",
                            "client_id": f"leg-{i}-{state.seq}",
                            "symbol": SYMBOL,
                            "notional_quote_units": str(LEG_NOTIONAL),
                            "max_slippage_bps": MAX_SLIPPAGE_BPS
                        })
                    entered = True

    return orders

if __name__ == "__main__":
    makefun_bars.run(on_batch)
