# AGENTS.md

This repository is built with AI-assisted development, but the AI must operate under strict constraints.

## Mission

Help build a trustworthy, auditable research lab for prediction-market replay and benchmark evaluation.

The immediate goal is not to maximize features.
The immediate goal is to make falsification cheap and honest.

## Project priorities

In priority order:

1. Replay trust
2. Deterministic evaluation
3. Auditability
4. Narrow scope
5. Simplicity
6. Extensibility later

Do not optimize for “flashy” features.

## What to build first

Build only what supports:
- local historical data loading
- decision-time replay
- narrow market-family abstraction
- benchmark strategy execution
- friction-aware evaluation
- report generation

## What must not be built yet

Do not add:
- live trading
- execution adapters
- wallet code
- exchange account handling
- secret management for trading
- broad crawling systems
- autonomous mutation agents
- unconstrained code-editing loops
- complex ML models
- UI dashboards unless explicitly requested

## Coding preferences

- Prefer plain Python and simple libraries.
- Prefer deterministic functions over hidden state.
- Prefer typed models where helpful.
- Prefer explicit config over magic defaults.
- Keep modules small and testable.
- Add tests for core replay and evaluation logic.

## Scope control rules

- Keep the first market-family implementation narrow.
- Do not generalize early.
- Do not add abstractions “for future flexibility” unless needed now.
- Avoid speculative architecture.

## Evaluation philosophy

The system exists to falsify weak ideas quickly.

Any proposed implementation should support:
- time-based holdout
- delay/slippage stress
- experiment reproducibility
- easy manual inspection
- explicit assumptions

## Data handling rules

- Preserve provenance where possible.
- Keep derived fields separate from observed fields.
- Never silently mix hindsight labels into decision-time features.
- Surface timestamp uncertainty explicitly.

## Reporting rules

Each experiment or benchmark run should produce output that is human-reviewable.

Reports should clearly state:
- what was tested
- what assumptions were used
- what data slice was used
- what metrics resulted
- why the result should or should not be trusted

## When proposing changes

Prefer changes that improve:
- trust
- clarity
- falsifiability
- reproducibility

Reject changes that mainly increase:
- complexity
- breadth
- hidden assumptions
- automation before trust exists

## If unsure

When uncertain, choose the path that makes the system:
- smaller
- clearer
- more testable
- easier to audit