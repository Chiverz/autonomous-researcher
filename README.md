# Polymarket Research Lab

A constrained research lab for prediction-market replay, backtesting, and falsification.

This project is **not** a live trading bot.
It does **not** place trades, manage wallets, or connect to production execution.

Its purpose is narrower:

> Build a trustworthy enough decision-time replay and evaluation environment that automated hypothesis search is meaningful.

## Core thesis

Before trying to automate strategy discovery, we need to prove two things:

1. Historical market state can be replayed with reasonable decision-time trust.
2. At least one stupidly simple baseline can survive holdout plus friction on a narrowly scoped market family.

If those fail, the project should be treated as unproven and likely not worth scaling.

## Initial scope

The first implementation is intentionally narrow:

- one tightly scoped market family
- one local historical dataset format
- one replay model
- one benchmark suite
- one simple divergence-style baseline
- one experiment report format

## Non-goals

This repo must not initially include:

- live trading
- wallet integration
- exchange execution
- secrets handling for financial accounts
- broad multi-market crawling
- unconstrained agent mutation
- production infrastructure

## Build phases

### Phase 0 — substrate
- project scaffold
- dataset schema
- local loaders
- decision-time replay assumptions
- sample replay validation workflow

### Phase 1 — minimal evaluator
- no-trade baseline
- random sanity baseline
- naive mean-reversion baseline
- one simple divergence baseline
- slippage and delay model
- report generation

### Phase 2 — research harness
- strategy plugin interface
- experiment runner
- registry/history
- scorecards
- accept/reject comparisons

### Phase 3 — controlled automation
- LLM-proposed parameter mutations
- constrained signal/filter proposals
- guarded evaluation summaries
- strict acceptance rules

## Success criteria for continuation

The project earns the right to continue only if it can show:

- historical state replay with reasonable trust
- one market-family linkage approach with acceptable precision
- one simple baseline beating dumb comparators on a holdout
- survival under harsher friction assumptions
- non-trivial and non-embarrassingly sparse trade count

## Repo principles

- Optimize for falsification, not hype.
- Prefer deterministic, testable code.
- Minimize editable surface area.
- Preserve auditability of every experiment.
- Make failure cheap and legible.

## Suggested structure

```text
.
├─ README.md
├─ AGENTS.md
├─ pyproject.toml
├─ .env.example
├─ docs/
│  ├─ project-brief.md
│  ├─ falsification-plan.md
│  ├─ dataset-requirements.md
│  └─ benchmark-spec.md
├─ configs/
├─ data/
│  ├─ raw/
│  ├─ processed/
│  └─ samples/
├─ src/
│  ├─ replay/
│  ├─ data/
│  ├─ backtest/
│  ├─ benchmarks/
│  ├─ reports/
│  └─ cli.py
├─ experiments/
└─ tests/

# First milestone

The first milestone is not “agent discovers alpha.”

It is:

    Replay a small sample of historical market state, run dumb baselines, and generate an honest report showing whether anything survives holdout plus friction.


---

# `docs/project-brief.md`

```md
# Project Brief

## Project name
Polymarket Research Lab

## Problem statement

Prediction-market strategy research is easily corrupted by hindsight, weak replay assumptions, fragile joins, and backtests that reward artifacts rather than real edge.

Before scaling into automated hypothesis search, we need a constrained lab that can answer a harder foundational question:

> Can we build a trustworthy enough replay and evaluation environment that strategy research is meaningful?

## Primary objective

Build a narrow, falsifiable research environment for one market family that supports:

- decision-time replay of historical market state
- baseline strategy evaluation under friction
- explicit experiment logging
- human-auditable results

## What this project is

This project is a research harness for:
- market replay
- benchmark backtesting
- falsification of signal ideas
- later constrained automation

## What this project is not

This project is not:
- a live trading system
- an execution bot
- an HFT system
- a wallet manager
- a general-purpose market crawler
- an unconstrained “agent trader”

## Core design principles

1. Narrow scope first.
2. Replay trust before model cleverness.
3. Benchmarks before mutation.
4. Deterministic evaluation before automation.
5. Auditability over speed of feature expansion.

## Initial market-family constraint

The first implementation should target one specific market family only.
Examples might include:
- closely related event markets
- umbrella vs sub-market relationships
- low-liquidity lagging markets linked to higher-liquidity reference markets

The exact family is less important than keeping it narrow enough to inspect manually.

## Initial user workflow

1. Load local historical sample data.
2. Replay decision-time state for a selected sample.
3. Run benchmark strategies.
4. Apply delay/slippage assumptions.
5. Generate metrics and a report.
6. Decide whether the premise remains credible.

## Decision rule

The project should continue only if early results show enough trust and non-triviality to justify further engineering.
Otherwise it should be cut, paused, or reframed.