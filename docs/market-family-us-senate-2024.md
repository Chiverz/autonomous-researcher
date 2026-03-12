# Market Family: 2024 U.S. Senate Election Winner Markets

## Purpose

Define the first narrowly scoped market family for replay and benchmark evaluation.

This family consists of prediction markets for the winner of individual 2024 U.S. Senate state contests.

## Why this family

This family is attractive for an MVP because it has:
- a shared market archetype
- a finite contest set
- clear resolution outcomes
- natural state-level segmentation
- comparable timing around the 2024 election cycle

It is still heterogeneous, so the first implementation should stay narrow.

## Initial scope recommendation

For the first pass, use only:
- general-election winner markets
- one market per state contest where possible
- binary winner framing where possible
- markets with enough historical snapshots to replay

Exclude initially:
- primary markets
- special-case contract variants
- markets with weak or inconsistent snapshot coverage
- duplicate markets for the same state contest unless explicitly modeled
- special elections unless intentionally included later

## Suggested first subset

Start with a manually inspectable subset such as:
- 8 to 15 state contests
- mostly competitive or moderately active markets
- enough time series coverage to support replay and holdout checks

The goal is trust, not completeness.

## Canonical entity

The core entity is the state contest.

Suggested canonical key:
- `contest_id = us_senate_2024_<state>`

Examples:
- `us_senate_2024_arizona`
- `us_senate_2024_michigan`
- `us_senate_2024_pennsylvania`

A market may map to one contest.
Multiple raw markets may map to the same contest if duplicate variants exist.

## Contest-level fields

Suggested contest metadata:
- `contest_id`
- `state`
- `election_date`
- `seat_type` (`regular` or `special`)
- `incumbent_party`
- `open_seat`
- `expected_competitiveness` (optional/manual)
- `resolution_source`
- `winner`
- `winner_party`

## Market-level fields

Suggested additional market fields:
- `market_id`
- `contest_id`
- `market_title`
- `market_slug`
- `market_rules_text`
- `market_variant_type`
- `created_at`
- `close_at`
- `resolved_at`
- `liquidity_profile`
- `snapshot_coverage_score`

## Key replay questions

The replay layer must support:
- what the market price looked like at time T
- what contest it referred to
- whether that mapping was reliable
- whether the market was still open and relevant at time T

## Initial benchmark thesis

The first benchmark does not need to be clever.

A good first family-specific question is:
- do state winner markets show simple, replayable mean-reversion or divergence behavior that survives holdout plus friction?

That is enough for an MVP.

## Risks specific to this family

- duplicate or overlapping market variants for the same contest
- late-cycle liquidity concentration
- sparse snapshot coverage in low-interest states
- hindsight leakage from contest outcome labeling
- inconsistent market wording
- misleading comparisons between blowouts and close races

## Narrowing rule

If the family feels too noisy, narrow further to:
- competitive general-election contests only
- one hand-verified market per state
- one defined date window