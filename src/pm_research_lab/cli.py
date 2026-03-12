from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

from pm_research_lab.config import load_config
from pm_research_lab.data import load_dataset_bundle
from pm_research_lab.replay import DecisionTimeReplay, validate_inputs


def _parse_optional_datetime(raw: str | None) -> datetime | None:
    if raw is None or not raw.strip():
        return None
    value = raw.strip().replace("Z", "+00:00")
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        raise ValueError("Replay bounds must be timezone-aware ISO-8601 values")
    return parsed


def _format_prices(snapshot_prices: tuple) -> str:
    items = []
    for item in snapshot_prices:
        last = "NA" if item.last_price is None else f"{item.last_price:.4f}"
        items.append(f"{item.market_id}:{last}")
    return ",".join(items)


def run_replay(config_path: Path, max_steps_override: int | None) -> int:
    config = load_config(config_path)
    bundle = load_dataset_bundle(config.paths)

    issues = validate_inputs(bundle.price_history, bundle.events)
    if issues:
        print("Validation failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    start_time = _parse_optional_datetime(config.replay.start_time)
    end_time = _parse_optional_datetime(config.replay.end_time)
    max_steps = max_steps_override if max_steps_override is not None else config.replay.max_steps

    replay = DecisionTimeReplay(bundle.price_history, bundle.events)

    print("Phase 0 replay validation")
    print(f"markets={len(bundle.markets)}")
    print(f"price_history={len(bundle.price_history)}")
    print(f"resolutions={len(bundle.resolutions)}")
    print(f"events={len(bundle.events)}")
    print("replay_steps:")

    for index, snapshot in enumerate(replay.iter_snapshots(start_time=start_time, end_time=end_time), start=1):
        price_summary = _format_prices(snapshot.latest_prices)
        event_ids = ",".join(item.event_id for item in snapshot.events_at_timestamp) or "-"
        print(
            f"{index:02d} {snapshot.timestamp.isoformat()} prices=[{price_summary}] events=[{event_ids}]"
        )
        if index >= max_steps:
            break

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="research-lab",
        description="Validate local Phase 0 datasets and replay decision-time snapshots.",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs/local.toml"),
        help="Path to TOML config file.",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=None,
        help="Override replay step count from config.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return run_replay(config_path=args.config, max_steps_override=args.max_steps)


if __name__ == "__main__":
    raise SystemExit(main())
