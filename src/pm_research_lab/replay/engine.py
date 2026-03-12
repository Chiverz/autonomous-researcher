from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from typing import Iterable, Sequence

from pm_research_lab.data.schemas import Event, PriceSnapshot


@dataclass(frozen=True)
class DecisionSnapshot:
    timestamp: datetime
    latest_prices: tuple[PriceSnapshot, ...]
    events_at_timestamp: tuple[Event, ...]


class DecisionTimeReplay:
    """Deterministic decision-time replay over price snapshots and external events."""

    def __init__(self, price_history: Sequence[PriceSnapshot], events: Sequence[Event]) -> None:
        self._price_history = sorted(
            price_history,
            key=lambda item: (item.timestamp, item.market_id, item.provenance.row_number),
        )
        self._events = sorted(
            events,
            key=lambda item: (item.timestamp, item.event_id, item.provenance.row_number),
        )

    def iter_snapshots(
        self,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> Iterable[DecisionSnapshot]:
        prices_by_time: dict[datetime, list[PriceSnapshot]] = defaultdict(list)
        events_by_time: dict[datetime, list[Event]] = defaultdict(list)

        for snapshot in self._price_history:
            prices_by_time[snapshot.timestamp].append(snapshot)

        for event in self._events:
            events_by_time[event.timestamp].append(event)

        all_timestamps = sorted(set(prices_by_time) | set(events_by_time))
        latest_by_market: dict[str, PriceSnapshot] = {}

        for timestamp in all_timestamps:
            if start_time is not None and timestamp < start_time:
                continue
            if end_time is not None and timestamp > end_time:
                continue

            for snapshot in prices_by_time.get(timestamp, []):
                latest_by_market[snapshot.market_id] = snapshot

            ordered_latest = tuple(sorted(latest_by_market.values(), key=lambda item: item.market_id))
            ordered_events = tuple(events_by_time.get(timestamp, []))
            yield DecisionSnapshot(
                timestamp=timestamp,
                latest_prices=ordered_latest,
                events_at_timestamp=ordered_events,
            )


def validate_inputs(price_history: Sequence[PriceSnapshot], events: Sequence[Event]) -> list[str]:
    issues: list[str] = []

    if not price_history:
        issues.append("Price history is empty")

    if any(item.timestamp.tzinfo is None for item in price_history):
        issues.append("Price history includes timezone-naive timestamps")

    if any(item.timestamp.tzinfo is None for item in events):
        issues.append("Events include timezone-naive timestamps")

    return issues
