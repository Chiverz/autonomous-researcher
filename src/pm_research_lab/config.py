from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import tomllib
from typing import Any


@dataclass(frozen=True)
class DataPaths:
    markets: Path
    price_history: Path
    resolutions: Path
    events: Path


@dataclass(frozen=True)
class ReplayConfig:
    start_time: str | None
    end_time: str | None
    max_steps: int


@dataclass(frozen=True)
class AppConfig:
    paths: DataPaths
    replay: ReplayConfig


def _read_required_str(section: dict[str, Any], key: str) -> str:
    value = section.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing or invalid config value: {key}")
    return value


def _resolve_path(config_path: Path, value: str) -> Path:
    raw = Path(value)
    if raw.is_absolute():
        return raw
    return (config_path.parent / raw).resolve()


def load_config(path: str | Path) -> AppConfig:
    config_path = Path(path).resolve()
    with config_path.open("rb") as file_handle:
        raw = tomllib.load(file_handle)

    paths_section = raw.get("paths")
    replay_section = raw.get("replay", {})

    if not isinstance(paths_section, dict):
        raise ValueError("Config is missing [paths] section")
    if not isinstance(replay_section, dict):
        raise ValueError("Config [replay] section is invalid")

    data_paths = DataPaths(
        markets=_resolve_path(config_path, _read_required_str(paths_section, "markets")),
        price_history=_resolve_path(config_path, _read_required_str(paths_section, "price_history")),
        resolutions=_resolve_path(config_path, _read_required_str(paths_section, "resolutions")),
        events=_resolve_path(config_path, _read_required_str(paths_section, "events")),
    )

    start_time = replay_section.get("start_time") or None
    end_time = replay_section.get("end_time") or None
    max_steps_raw = replay_section.get("max_steps", 10)
    if not isinstance(max_steps_raw, int) or max_steps_raw <= 0:
        raise ValueError("Config [replay].max_steps must be a positive integer")

    replay_config = ReplayConfig(
        start_time=start_time if isinstance(start_time, str) else None,
        end_time=end_time if isinstance(end_time, str) else None,
        max_steps=max_steps_raw,
    )

    return AppConfig(paths=data_paths, replay=replay_config)
