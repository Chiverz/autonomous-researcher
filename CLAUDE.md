# CLAUDE.md

Guidelines for AI assistants working in this repository.

---

## Project overview

**Polymarket Research Lab** is a constrained, falsification-focused research environment for prediction-market replay and benchmark evaluation. It is a local research harness — not a live trading system, execution bot, or wallet manager.

**Core thesis:** Before automating strategy discovery, prove that:
1. Historical market state can be replayed with decision-time trust.
2. At least one simple baseline survives holdout + friction on a narrowly scoped market family.

If either fails, the project should be treated as unproven and not worth scaling.

---

## What this project must NOT do

Never add, suggest, or scaffold:
- Live trading, execution adapters, or wallet code
- Exchange account handling or secrets management for trading
- Broad market crawling systems
- Unconstrained agent mutation loops
- Complex ML models
- UI dashboards (unless explicitly requested)
- Production infrastructure

---

## Repository structure

```
autonomous-researcher/
├── src/pm_research_lab/       # Main Python package
│   ├── cli.py                 # Entry point: `research-lab` CLI command
│   ├── config.py              # TOML config loading (frozen dataclasses)
│   ├── data/
│   │   ├── schemas.py         # Frozen dataclasses for Market, PriceSnapshot, Resolution, Event
│   │   └── loaders.py         # CSV/Parquet loaders; DatasetBundle
│   └── replay/
│       └── engine.py          # DecisionTimeReplay; iter_snapshots()
├── tests/
│   ├── test_replay_ordering.py  # Determinism tests for replay engine
│   └── test_schema_loading.py   # Data loading from CSV/Parquet
├── configs/
│   ├── local.toml               # Local dev config (points to data/samples/)
│   └── benchmark_us_senate_2024.yaml  # Phase 1 benchmark config
├── data/samples/               # Sample CSV/Parquet datasets
├── docs/                       # Specs: benchmark, dataset, falsification plan
├── pyproject.toml              # Build config, dependencies, CLI entry point
├── README.md                   # Project overview and phases
└── AGENTS.md                   # AI development constraints (also read this)
```

---

## Development setup

**Requirements:** Python 3.11+, PyArrow >=15.0.0 (only external dependency).

```bash
# Install in editable mode
pip install -e .

# Run the CLI with sample data
research-lab --config configs/local.toml

# Run tests
pytest
```

No `.env` file or external services required. All data is local CSV/Parquet files.

---

## Running the CLI

```bash
research-lab [--config PATH] [--max-steps N]
```

- Default config: `configs/local.toml`
- `--max-steps`: limits replay to N decision snapshots
- Exits 0 on success, 1 on validation errors

The CLI loads a dataset bundle, validates it, instantiates `DecisionTimeReplay`, and iterates `iter_snapshots()`, printing each snapshot to stdout.

---

## Key modules

### `src/pm_research_lab/config.py`
Loads TOML config files into three frozen dataclasses:
- `DataPaths` — file paths for markets, price_history, resolutions, events
- `ReplayConfig` — start_time, end_time, max_steps
- `AppConfig` — combines both

Paths are resolved relative to the config file location.

### `src/pm_research_lab/data/schemas.py`
Frozen dataclasses for all data entities:
- `Market`, `PriceSnapshot`, `Resolution`, `Event`, `RowProvenance`
- Each has a `from_row(row, provenance)` factory method
- All datetimes **must be timezone-aware** (ISO-8601 with explicit tz)
- `RowProvenance` tracks source_file and row_number for auditability

### `src/pm_research_lab/data/loaders.py`
- `DatasetBundle` — frozen dataclass holding lists of all four entity types
- `load_dataset_bundle(paths)` — loads all data; auto-detects CSV vs Parquet by extension
- Individual loaders sort by natural key (timestamp, market_id, row_number) for determinism

### `src/pm_research_lab/replay/engine.py`
- `DecisionTimeReplay(price_history, events)` — sorts inputs on construction for determinism
- `DecisionSnapshot` — frozen dataclass: timestamp, latest_prices (tuple), events_at_timestamp (tuple)
- `iter_snapshots(start_time, end_time)` — yields snapshots in chronological order; maintains latest price per market; deterministic ordering by market_id within each snapshot
- `validate_inputs()` — raises ValueError for empty history or timezone-naive timestamps

---

## Data model rules

- **Observed vs. derived**: keep derived fields separate; never silently mix hindsight labels into decision-time features
- **Provenance**: every record carries `RowProvenance(source_file, row_number)`
- **Timezone-awareness**: all timestamps must be tz-aware; naive datetimes raise ValueError
- **Immutability**: all entities are frozen dataclasses — do not add mutable state

---

## Coding conventions

- **Type hints everywhere**: use `from __future__ import annotations`; annotate all function signatures
- **Frozen dataclasses** for data models; factory methods (`from_row()`) for parsing
- **Deterministic by default**: explicit sort keys; no hidden state; no random defaults
- **No magic**: prefer explicit config over implicit defaults
- **Plain Python**: avoid introducing new dependencies without strong justification; PyArrow is the only external dep
- **Small, testable modules**: one clear responsibility per module
- **Union syntax**: use `X | None` (Python 3.10+ style)
- **Error messages**: be specific — include field names and what value was problematic

---

## Testing conventions

- Use `pytest` with fixtures from `tmp_path` for isolated file I/O tests
- Test determinism explicitly: supply intentionally unordered input, assert sorted output
- No randomness in tests
- Test files: `tests/test_*.py`
- Run with: `pytest` (pythonpath and testpaths configured in `pyproject.toml`)

When adding new functionality:
1. Write tests for core logic first (replay, evaluation, loading)
2. Keep test data minimal and hand-inspectable

---

## Priority order for decisions

When making any change or proposal, rank tradeoffs in this order:

1. **Replay trust** — does it preserve decision-time correctness?
2. **Deterministic evaluation** — is output reproducible given the same inputs?
3. **Auditability** — can a human manually verify the result?
4. **Narrow scope** — does it stay within the current market family / phase?
5. **Simplicity** — is it the smallest implementation that works?
6. **Extensibility** — (lowest priority) is it easy to extend later?

---

## Build phases (current state)

| Phase | Status | Description |
|-------|--------|-------------|
| 0 — substrate | **Complete** | Scaffold, schemas, loaders, replay engine, sample validation |
| 1 — minimal evaluator | Pending | Baselines (no-trade, random, mean-reversion, divergence), slippage/delay model, reports |
| 2 — research harness | Future | Strategy plugin interface, experiment runner, scorecards |
| 3 — controlled automation | Future | LLM-proposed mutations, guarded evaluation, strict acceptance rules |

Next work should focus on Phase 1: implementing the four benchmark strategies defined in `configs/benchmark_us_senate_2024.yaml` and `docs/benchmark-spec.md`.

---

## Reporting requirements

Every experiment or benchmark run must produce output that is human-reviewable and clearly states:
- What was tested
- What assumptions were used (delay, slippage, position sizing)
- What data slice was used (train/test split, time bounds)
- What metrics resulted
- Why results should or should not be trusted

---

## What to reject

Reject any proposed change that primarily increases:
- Complexity without enabling new falsification
- Breadth (more market families before Phase 1 is done)
- Hidden assumptions
- Automation before replay trust is established

When uncertain, choose the path that makes the system **smaller, clearer, more testable, and easier to audit**.

---

## Related files

- `AGENTS.md` — AI development constraints (similar to this file; read both)
- `docs/falsification-plan.md` — explicit kill conditions; read before proposing new features
- `docs/benchmark-spec.md` — Phase 1 strategy definitions and metrics
- `docs/dataset-requirements.md` — canonical data entity definitions
