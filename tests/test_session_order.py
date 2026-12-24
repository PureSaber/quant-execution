from dataclasses import replace
from datetime import timedelta

import pytest
from quant_data_kit.derivatives import write_bundle
from quant_data_kit.derivatives.demo import demo_records

from quant_execution.derivative_replay import replay


def test_delayed_decisions_and_terminal_exit(tmp_path):
    contracts, quotes = demo_records("future")
    delayed = [replace(q, available_at=q.at + timedelta(days=1)) for q in quotes]
    bundle = write_bundle(
        tmp_path / "demo",
        contracts,
        delayed,
        provider="test",
        evidence_kind="synthetic",
        rights_note="local",
        limits="sample",
    )
    r = replay(bundle, {"initial_cash": 10000, "end": "2025-01-15"}, lambda *_: {"DEMO:H": 1})
    assert r["fills"][0]["at"].startswith("2025-01-06")
    assert r["executions"][0]["decision_at"] < r["executions"][0]["fill_at"]
    assert r["executions"][-1]["reason"] == "scheduled_final_exit"
    assert r["executions"][-1]["decision_at"] is None


def test_ambiguous_daily_quote_rejected(tmp_path):
    contracts, quotes = demo_records("future")
    q = quotes[0]
    quotes.insert(1, replace(q, at=q.at + timedelta(seconds=1)))
    b = write_bundle(
        tmp_path / "demo",
        contracts,
        quotes,
        provider="test",
        evidence_kind="synthetic",
        rights_note="local",
        limits="sample",
    )
    with pytest.raises(ValueError, match="duplicate contract"):
        replay(b, {"initial_cash": 10000}, lambda *_: {})
