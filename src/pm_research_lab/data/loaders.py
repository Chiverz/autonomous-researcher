from __future__ import annotations

from dataclasses import dataclass
import csv
from pathlib import Path
from typing import Any, Iterable

import pyarrow.parquet as pq

from pm_research_lab.config import DataPaths
from pm_research_lab.data.schemas import Event, Market, PriceSnapshot, Resolution, RowProvenance


@dataclass(frozen=True)
class DatasetBundle:
    markets: list[Market]
    price_history: list[PriceSnapshot]
    resolutions: list[Resolution]
    events: list[Event]


def load_dataset_bundle(paths: DataPaths) -> DatasetBundle:
    return DatasetBundle(
        markets=load_markets(paths.markets),
        price_history=load_price_history(paths.price_history),
        resolutions=load_resolutions(paths.resolutions),
        events=load_events(paths.events),
    )


def load_markets(path: str | Path) -> list[Market]:
    target = Path(path)
    rows = _load_rows(target)
    markets = [
        Market.from_row(row, RowProvenance(source_file=target.name, row_number=index))
        for index, row in enumerate(rows, start=1)
    ]
    return sorted(markets, key=lambda item: item.market_id)


def load_price_history(path: str | Path) -> list[PriceSnapshot]:
    target = Path(path)
    rows = _load_rows(target)
    history = [
        PriceSnapshot.from_row(row, RowProvenance(source_file=target.name, row_number=index))
        for index, row in enumerate(rows, start=1)
    ]
    return sorted(history, key=lambda item: (item.timestamp, item.market_id, item.provenance.row_number))


def load_resolutions(path: str | Path) -> list[Resolution]:
    target = Path(path)
    rows = _load_rows(target)
    resolutions = [
        Resolution.from_row(row, RowProvenance(source_file=target.name, row_number=index))
        for index, row in enumerate(rows, start=1)
    ]
    return sorted(
        resolutions,
        key=lambda item: (item.resolution_timestamp, item.market_id, item.provenance.row_number),
    )


def load_events(path: str | Path) -> list[Event]:
    target = Path(path)
    rows = _load_rows(target)
    events = [
        Event.from_row(row, RowProvenance(source_file=target.name, row_number=index))
        for index, row in enumerate(rows, start=1)
    ]
    return sorted(events, key=lambda item: (item.timestamp, item.event_id, item.provenance.row_number))


def _load_rows(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return list(_read_csv(path))
    if suffix == ".parquet":
        return list(_read_parquet(path))
    raise ValueError(f"Unsupported file type for {path}: use .csv or .parquet")


def _read_csv(path: Path) -> Iterable[dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as file_handle:
        reader = csv.DictReader(file_handle)
        for row in reader:
            yield dict(row)


def _read_parquet(path: Path) -> Iterable[dict[str, Any]]:
    table = pq.read_table(path)
    for row in table.to_pylist():
        yield {str(key): value for key, value in row.items()}
