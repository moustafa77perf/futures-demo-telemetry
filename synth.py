"""Deterministic synthetic market data. Seeded — same demo every time.
No real trading data, symbols aside, ever appears here."""
import hashlib, math, random

SYMBOLS = {"MES": 7500.0, "MGC": 4100.0, "M2K": 2950.0, "MNQ": 28200.0}

def _rng(key: str) -> random.Random:
    return random.Random(int(hashlib.sha256(key.encode()).hexdigest()[:12], 16))

def bars(symbol: str, n: int = 50):
    if symbol not in SYMBOLS:
        return None
    r = _rng(f"bars-{symbol}")
    px = SYMBOLS[symbol]
    out = []
    for i in range(n):
        drift = math.sin(i / 7.0) * px * 0.001
        o = px
        c = px + drift + r.uniform(-px * 0.002, px * 0.002)
        h = max(o, c) + r.uniform(0, px * 0.001)
        l = min(o, c) - r.uniform(0, px * 0.001)
        out.append({"i": i, "o": round(o, 2), "h": round(h, 2), "l": round(l, 2), "c": round(c, 2)})
        px = c
    return out

def zones(symbol: str):
    if symbol not in SYMBOLS:
        return None
    r = _rng(f"zones-{symbol}")
    px = SYMBOLS[symbol]
    out = []
    for k in range(3):
        lo = px * (1 - 0.01 * (k + 1))
        out.append({"zone_id": f"z_demo_{symbol}_{k}", "kind": "demand",
                    "low": round(lo, 2), "high": round(lo * 1.002, 2),
                    "strength": round(r.uniform(0.5, 0.95), 2), "active": True})
    return out

def signals(symbol: str = None):
    syms = [symbol] if symbol else list(SYMBOLS)
    out = []
    for s in syms:
        if s not in SYMBOLS:
            continue
        r = _rng(f"sig-{s}")
        px = SYMBOLS[s]
        entry = round(px * (1 - r.uniform(0.002, 0.008)), 2)
        out.append({"signal_id": f"demo_{s.lower()}_{r.randint(1000,9999)}", "symbol": s,
                    "direction": "long", "grade": r.choice(["A", "B", "C"]),
                    "entry": entry, "stop": round(entry * 0.97, 2),
                    "state": r.choice(["working", "filled", "closed:win", "closed:loss"])})
    return out

def account():
    return {"account": "DEMO-000000", "nlv": 1_000_000.00, "open_positions": 2,
            "position_cap": 5, "pnl_today_net": 412.50, "note": "synthetic demo data"}
