# Futures Demo Telemetry — MCP Server
A read-only MCP connector serving **synthetic** futures-trading telemetry —
OHLC bars, demand zones, trade signals, and a demo account summary — for
exploring how an AI assistant consumes trading-system data. Every number is
generated from fixed seeds: deterministic, reproducible, and containing no
real market, account, or personal data.

## Tools (all read-only)
| Tool | Description |
|---|---|
| list_symbols | Demo symbols (MES, MGC, M2K, MNQ) |
| get_bars(symbol, n) | Synthetic OHLC bars |
| get_zones(symbol) | Synthetic demand zones |
| get_signals(symbol?) | Synthetic trade signals |
| get_account_summary() | Synthetic demo account |

## Try in 2 minutes
Ask Claude: "List the demo symbols, then show me 20 bars and the zones for MES,
and summarize the demo account." No authentication required.

## Privacy
See PRIVACY.md — no data collected; all output synthetic.
