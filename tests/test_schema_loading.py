from __future__ import annotations

from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from pm_research_lab.config import DataPaths
from pm_research_lab.data import load_dataset_bundle


def _write(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def test_schema_loading_from_csv_and_parquet(tmp_path: Path) -> None:
    markets_path = tmp_path / "markets.csv"
    resolutions_path = tmp_path / "resolutions.csv"
    events_path = tmp_path / "events.csv"
    price_history_path = tmp_path / "price_history.parquet"

    _write(
        markets_path,
        "\n".join(
            [
                "market_id,title,description,rules_text,outcome_type,created_at,close_at,resolve_at,category,status,url_or_slug,market_family_id,source_confidence",
                "m1,Title A,Desc,Rules,binary,2024-01-01T00:00:00Z,2024-02-01T00:00:00Z,2024-02-05T00:00:00Z,cat,resolved,slug,fam1,0.8",
            ]
        )
        + "\n",
    )

    _write(
        resolutions_path,
        "\n".join(
            [
                "market_id,resolved_outcome,resolution_timestamp,resolution_source,resolution_confidence",
                "m1,YES,2024-02-05T00:00:00Z,official,0.9",
            ]
        )
        + "\n",
    )

    _write(
        events_path,
        "\n".join(
            [
                "event_id,event_type,market_id,market_family_id,timestamp,source,confidence,notes",
                "e1,release,m1,fam1,2024-01-15T00:00:00Z,calendar,0.7,first event",
            ]
        )
        + "\n",
    )

    price_table = pa.Table.from_pylist(
        [
            {
                "timestamp": "2024-01-10T00:00:00Z",
                "market_id": "m1",
                "yes_price": 0.55,
                "no_price": 0.45,
                "last_price": 0.55,
                "best_bid": 0.54,
                "best_ask": 0.56,
                "mid_price": 0.55,
                "volume": 100.0,
                "liquidity": 900.0,
                "snapshot_source": "sample",
                "ingested_at": "2024-01-10T00:00:01Z",
            }
        ]
    )
    pq.write_table(price_table, price_history_path)

    bundle = load_dataset_bundle(
        DataPaths(
            markets=markets_path,
            price_history=price_history_path,
            resolutions=resolutions_path,
            events=events_path,
        )
    )

    assert len(bundle.markets) == 1
    assert bundle.markets[0].market_id == "m1"
    assert len(bundle.price_history) == 1
    assert bundle.price_history[0].last_price == 0.55
    assert len(bundle.resolutions) == 1
    assert bundle.resolutions[0].resolved_outcome == "YES"
    assert len(bundle.events) == 1
    assert bundle.events[0].event_id == "e1"
    assert bundle.events[0].timestamp.isoformat() == "2024-01-15T00:00:00+00:00"
