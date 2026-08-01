"""Public demo MCP server — synthetic futures-trading telemetry.
Read-only by design. All data seeded-synthetic; no real account,
position, or strategy data exists in this process. No authentication."""
import os
from fastmcp import FastMCP
import synth

mcp = FastMCP("futures-demo-telemetry")

@mcp.tool(annotations={"title": "List Demo Symbols", "readOnlyHint": True})
def list_symbols() -> dict:
    """List the demo symbols available in this synthetic telemetry server."""
    return {"symbols": list(synth.SYMBOLS), "note": "synthetic demo data"}

@mcp.tool(annotations={"title": "Get Synthetic OHLC Bars", "readOnlyHint": True})
def get_bars(symbol: str, n: int = 50) -> dict:
    """Get n synthetic OHLC bars for a demo symbol (MES, MGC, M2K, MNQ)."""
    b = synth.bars(symbol.upper(), max(1, min(n, 200)))
    return {"symbol": symbol.upper(), "bars": b} if b else {"error": "unknown symbol"}

@mcp.tool(annotations={"title": "Get Synthetic Demand Zones", "readOnlyHint": True})
def get_zones(symbol: str) -> dict:
    """Get synthetic demand zones for a demo symbol."""
    z = synth.zones(symbol.upper())
    return {"symbol": symbol.upper(), "zones": z} if z else {"error": "unknown symbol"}

@mcp.tool(annotations={"title": "Get Synthetic Trade Signals", "readOnlyHint": True})
def get_signals(symbol: str = "") -> dict:
    """Get synthetic trade signals, optionally filtered by symbol."""
    return {"signals": synth.signals(symbol.upper() if symbol else None)}

@mcp.tool(annotations={"title": "Get Demo Account Summary", "readOnlyHint": True})
def get_account_summary() -> dict:
    """Get the synthetic demo account summary."""
    return synth.account()

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=int(os.environ.get("PORT", 8787)))
