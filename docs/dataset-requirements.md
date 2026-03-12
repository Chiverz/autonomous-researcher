# Dataset Requirements

## Purpose

Define the minimum dataset needed to support trustworthy replay and simple benchmark evaluation.

## Principles

- Prefer small but inspectable over broad but messy.
- Every field should justify its presence.
- Decision-time reconstructability matters more than breadth.
- Fields with ambiguous provenance should be marked explicitly.

## Minimum dataset entities

### 1. Markets
One row per market.

Suggested fields:
- `market_id`
- `title`
- `description`
- `rules_text`
- `outcome_type`
- `created_at`
- `close_at`
- `resolve_at`
- `category`
- `status`
- `url_or_slug`
- `market_family_id` (if assigned)
- `source_confidence`

### 2. Price history
Time series of market state snapshots.

Suggested fields:
- `timestamp`
- `market_id`
- `yes_price`
- `no_price`
- `last_price`
- `best_bid`
- `best_ask`
- `mid_price`
- `volume`
- `liquidity`
- `snapshot_source`
- `ingested_at`

### 3. Resolutions
Outcome labels and timing.

Suggested fields:
- `market_id`
- `resolved_outcome`
- `resolution_timestamp`
- `resolution_source`
- `resolution_confidence`

### 4. Events
External or derived event timestamps relevant to replay.

Suggested fields:
- `event_id`
- `event_type`
- `market_id` or `market_family_id`
- `timestamp`
- `source`
- `confidence`
- `notes`

## Optional later entities

Do not require these in the first MVP:
- order book depth snapshots
- social sentiment features
- news embeddings
- cross-market graphs
- narrative feature stores

## Replay requirements

The dataset must support:
- sorting by decision-time
- reconstructing what was known at a timestamp
- separating observed values from derived values
- time-based train/test splits
- manual spot inspection of sample cases

## Provenance rules

Every ingest path should preserve:
- data source
- ingest time
- transformation notes
- confidence or caveat markers

## Known risks

The dataset is especially vulnerable to:
- hindsight leakage
- silently backfilled fields
- inconsistent timestamps
- weak market-family mapping
- sparse or irregular snapshots

These should be treated as first-class risks, not implementation details.

## MVP sample target

For the first pass, a tiny manually inspectable sample is enough:
- one narrow market family
- tens to low hundreds of markets max
- enough history to test at least one holdout split
- enough cases to review edge behavior manually

The goal of MVP data is trust, not scale.