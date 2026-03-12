from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Mapping, Any


@dataclass(frozen=True)
class RowProvenance:
    source_file: str
    row_number: int


@dataclass(frozen=True)
class Market:
    market_id: str
    title: str
    description: str | None
    rules_text: str | None
    outcome_type: str
    created_at: datetime
    close_at: datetime | None
    resolve_at: datetime | None
    category: str | None
    status: str | None
    url_or_slug: str | None
    market_family_id: str | None
    source_confidence: float | None
    provenance: RowProvenance

    @classmethod
    def from_row(cls, row: Mapping[str, Any], provenance: RowProvenance) -> "Market":
        return cls(
            market_id=_required_str(row, "market_id"),
            title=_required_str(row, "title"),
            description=_optional_str(row, "description"),
            rules_text=_optional_str(row, "rules_text"),
            outcome_type=_required_str(row, "outcome_type"),
            created_at=_required_datetime(row, "created_at"),
            close_at=_optional_datetime(row, "close_at"),
            resolve_at=_optional_datetime(row, "resolve_at"),
            category=_optional_str(row, "category"),
            status=_optional_str(row, "status"),
            url_or_slug=_optional_str(row, "url_or_slug"),
            market_family_id=_optional_str(row, "market_family_id"),
            source_confidence=_optional_float(row, "source_confidence"),
            provenance=provenance,
        )


@dataclass(frozen=True)
class PriceSnapshot:
    timestamp: datetime
    market_id: str
    yes_price: float | None
    no_price: float | None
    last_price: float | None
    best_bid: float | None
    best_ask: float | None
    mid_price: float | None
    volume: float | None
    liquidity: float | None
    snapshot_source: str | None
    ingested_at: datetime | None
    provenance: RowProvenance

    @classmethod
    def from_row(cls, row: Mapping[str, Any], provenance: RowProvenance) -> "PriceSnapshot":
        return cls(
            timestamp=_required_datetime(row, "timestamp"),
            market_id=_required_str(row, "market_id"),
            yes_price=_optional_float(row, "yes_price"),
            no_price=_optional_float(row, "no_price"),
            last_price=_optional_float(row, "last_price"),
            best_bid=_optional_float(row, "best_bid"),
            best_ask=_optional_float(row, "best_ask"),
            mid_price=_optional_float(row, "mid_price"),
            volume=_optional_float(row, "volume"),
            liquidity=_optional_float(row, "liquidity"),
            snapshot_source=_optional_str(row, "snapshot_source"),
            ingested_at=_optional_datetime(row, "ingested_at"),
            provenance=provenance,
        )


@dataclass(frozen=True)
class Resolution:
    market_id: str
    resolved_outcome: str
    resolution_timestamp: datetime
    resolution_source: str | None
    resolution_confidence: float | None
    provenance: RowProvenance

    @classmethod
    def from_row(cls, row: Mapping[str, Any], provenance: RowProvenance) -> "Resolution":
        return cls(
            market_id=_required_str(row, "market_id"),
            resolved_outcome=_required_str(row, "resolved_outcome"),
            resolution_timestamp=_required_datetime(row, "resolution_timestamp"),
            resolution_source=_optional_str(row, "resolution_source"),
            resolution_confidence=_optional_float(row, "resolution_confidence"),
            provenance=provenance,
        )


@dataclass(frozen=True)
class Event:
    event_id: str
    event_type: str
    market_id: str | None
    market_family_id: str | None
    timestamp: datetime
    source: str | None
    confidence: float | None
    notes: str | None
    provenance: RowProvenance

    @classmethod
    def from_row(cls, row: Mapping[str, Any], provenance: RowProvenance) -> "Event":
        return cls(
            event_id=_required_str(row, "event_id"),
            event_type=_required_str(row, "event_type"),
            market_id=_optional_str(row, "market_id"),
            market_family_id=_optional_str(row, "market_family_id"),
            timestamp=_required_datetime(row, "timestamp"),
            source=_optional_str(row, "source"),
            confidence=_optional_float(row, "confidence"),
            notes=_optional_str(row, "notes"),
            provenance=provenance,
        )


def _required_str(row: Mapping[str, Any], key: str) -> str:
    value = row.get(key)
    if isinstance(value, str):
        stripped = value.strip()
        if stripped:
            return stripped
    if value is not None:
        text = str(value).strip()
        if text:
            return text
    raise ValueError(f"Missing required string field: {key}")


def _optional_str(row: Mapping[str, Any], key: str) -> str | None:
    value = row.get(key)
    if value is None:
        return None
    if isinstance(value, str):
        stripped = value.strip()
        return stripped or None
    text = str(value).strip()
    return text or None


def _required_datetime(row: Mapping[str, Any], key: str) -> datetime:
    value = row.get(key)
    if value is None:
        raise ValueError(f"Missing required datetime field: {key}")
    parsed = _parse_datetime(value)
    if parsed.tzinfo is None:
        raise ValueError(f"Datetime field must be timezone-aware: {key}")
    return parsed


def _optional_datetime(row: Mapping[str, Any], key: str) -> datetime | None:
    value = row.get(key)
    if value is None:
        return None
    if isinstance(value, str) and not value.strip():
        return None
    parsed = _parse_datetime(value)
    if parsed.tzinfo is None:
        raise ValueError(f"Datetime field must be timezone-aware: {key}")
    return parsed


def _parse_datetime(value: Any) -> datetime:
    if isinstance(value, datetime):
        return value
    if not isinstance(value, str):
        raise ValueError(f"Invalid datetime value: {value!r}")
    candidate = value.strip()
    if not candidate:
        raise ValueError("Datetime value is empty")
    candidate = candidate.replace("Z", "+00:00")
    return datetime.fromisoformat(candidate)


def _optional_float(row: Mapping[str, Any], key: str) -> float | None:
    value = row.get(key)
    if value is None:
        return None
    if isinstance(value, str) and not value.strip():
        return None
    return float(value)
