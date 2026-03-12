# Contest Linking Spec

## Purpose

Define how raw markets are linked to canonical 2024 U.S. Senate state contests.

This is a critical trust layer.
Bad linking can manufacture fake divergence and fake edge.

## Core rule

Every raw market must either:
- map to exactly one canonical contest with confidence, or
- remain unlinked

Do not force linkage.

## Canonical contest identity

Contest key format:
- `us_senate_2024_<state>`

Examples:
- `us_senate_2024_nevada`
- `us_senate_2024_ohio`

## Linking signals

A raw market may be linked using:
- state name in title
- candidate names in title
- chamber reference (`Senate`)
- election year reference (`2024`)
- rules text consistency
- close date consistency
- manual review

## Confidence levels

Use explicit confidence:
- `high`
- `medium`
- `low`
- `unlinked`

Suggested meaning:
- `high`: title/rules strongly and uniquely identify one contest
- `medium`: likely correct but needs spot check
- `low`: ambiguous, avoid in benchmarks
- `unlinked`: not safe to use

## Link output fields

Suggested fields:
- `market_id`
- `contest_id`
- `link_confidence`
- `link_method`
- `review_status`
- `review_notes`

## Rules

- Never use `low` confidence links in benchmark strategies by default.
- Prefer precision over recall.
- Manual review is acceptable for MVP.
- Record why a link exists.

## Validation workflow

For the MVP:
1. generate proposed links
2. manually inspect all links in the initial subset
3. mark accepted/rejected
4. freeze the reviewed mapping file for benchmark runs

## Kill condition

If acceptable-precision linking requires too much guesswork, treat the family as not yet trustworthy enough for evaluation.