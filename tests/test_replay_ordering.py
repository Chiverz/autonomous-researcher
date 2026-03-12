from __future__ import annotations

from datetime import datetime

from pm_research_lab.data.schemas import Event, PriceSnapshot, RowProvenance
from pm_research_lab.replay import DecisionTimeReplay


def _dt(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def test_replay_outputs_deterministic_ordering() -> None:
    prices = [
        PriceSnapshot(
            timestamp=_dt("2024-01-02T00:00:00Z"),
            market_id="m2",
            yes_price=0.7,
            no_price=0.3,
            last_price=0.7,
            best_bid=None,
            best_ask=None,
            mid_price=None,
            volume=None,
            liquidity=None,
            snapshot_source="sample",
            ingested_at=None,
            provenance=RowProvenance("prices.csv", 3),
        ),
        PriceSnapshot(
            timestamp=_dt("2024-01-01T00:00:00Z"),
            market_id="m1",
            yes_price=0.5,
            no_price=0.5,
            last_price=0.5,
            best_bid=None,
            best_ask=None,
            mid_price=None,
            volume=None,
            liquidity=None,
            snapshot_source="sample",
            ingested_at=None,
            provenance=RowProvenance("prices.csv", 2),
        ),
        PriceSnapshot(
            timestamp=_dt("2024-01-02T00:00:00Z"),
            market_id="m1",
            yes_price=0.6,
            no_price=0.4,
            last_price=0.6,
            best_bid=None,
            best_ask=None,
            mid_price=None,
            volume=None,
            liquidity=None,
            snapshot_source="sample",
            ingested_at=None,
            provenance=RowProvenance("prices.csv", 1),
        ),
    ]

    events = [
        Event(
            event_id="evt_b",
            event_type="note",
            market_id="m1",
            market_family_id="fam1",
            timestamp=_dt("2024-01-01T00:00:00Z"),
            source="sample",
            confidence=0.5,
            notes=None,
            provenance=RowProvenance("events.csv", 2),
        ),
        Event(
            event_id="evt_a",
            event_type="note",
            market_id="m2",
            market_family_id="fam1",
            timestamp=_dt("2024-01-02T00:00:00Z"),
            source="sample",
            confidence=0.5,
            notes=None,
            provenance=RowProvenance("events.csv", 1),
        ),
    ]

    replay = DecisionTimeReplay(prices, events)
    snapshots = list(replay.iter_snapshots())

    assert [item.timestamp.isoformat() for item in snapshots] == [
        "2024-01-01T00:00:00+00:00",
        "2024-01-02T00:00:00+00:00",
    ]

    assert [item.market_id for item in snapshots[0].latest_prices] == ["m1"]
    assert [item.event_id for item in snapshots[0].events_at_timestamp] == ["evt_b"]

    assert [item.market_id for item in snapshots[1].latest_prices] == ["m1", "m2"]
    assert [item.last_price for item in snapshots[1].latest_prices] == [0.6, 0.7]
    assert [item.event_id for item in snapshots[1].events_at_timestamp] == ["evt_a"]
