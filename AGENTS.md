# quant-execution

Deterministic execution and ledger layer for research, backtesting, and paper trading.

## Invariants

- Never add live broker order transmission or credentials.
- Preserve deterministic replay and idempotency.
- Use `FixedPoint` for price, quantity, cash, fees, funding, and ledger postings.
- Every ledger transaction balances exactly per currency.
- Reject illegal order transitions and timezone-naive timestamps.
- Keep JSON and Arrow schemas synchronized with committed golden records.

## Commands

按 README 的 Install 安装锁定环境，优先运行 `python -m pytest -q tests/test_matching.py tests/test_ledger.py`。
改动结算或跨账户逻辑时补测对应市场和共享资金样例。Studio 做市模板使用 quant-institutional 环境，
下游 quant-paper-sim 锁定 v0.5.1，当前源码的验证不能代替下游兼容测试。

```bash
python -m ruff check src tests
python -m pytest -q
```
