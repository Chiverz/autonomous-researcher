# Benchmark Spec

## Purpose

Define the initial benchmark strategies and evaluation rules.

The benchmark suite exists to answer one question:

> Does anything simple survive holdout plus friction?

## Benchmark set

### 1. No-trade baseline
Definition:
- never enters any position

Purpose:
- sanity floor
- confirms reporting and cost assumptions are not producing fake profits

Expected behavior:
- zero trades
- zero PnL
- used as a control

### 2. Random sanity baseline
Definition:
- enters random positions under fixed constraints
- fixed sizing, fixed max hold, fixed trade count cap

Purpose:
- ensures strategy results are meaningfully better than noise

Expected behavior:
- unstable
- near-zero or negative after friction

### 3. Naive mean-reversion baseline
Definition:
- enter against a short-horizon price move over threshold
- exit after fixed time or partial reversion

Purpose:
- simple market-behavior comparator

Expected behavior:
- may work occasionally
- should be fragile under friction if not real

### 4. Simple divergence baseline
Definition:
- choose a narrowly defined related-market pair/family
- detect divergence above threshold
- enter lagging side
- exit when spread closes, timeout hits, or invalidation occurs

Purpose:
- first structural hypothesis test

Expected behavior:
- only benchmark allowed to express the initial thesis

## Shared execution assumptions

All benchmarks should use:
- fixed decision delay
- fixed slippage model
- explicit max hold time
- explicit position sizing assumptions
- no live execution logic

## Metrics

At minimum report:
- total PnL
- average PnL per trade
- hit rate
- max drawdown
- number of trades
- average hold time
- holdout performance
- sensitivity to slippage
- sensitivity to delay

## Evaluation splits

Must include:
- train/test split by time
- later-period holdout
- identical friction assumptions across strategies

## Guardrails

A benchmark result should not be treated as meaningful if:
- trade count is too sparse
- performance is concentrated in one tiny period
- the result disappears under modest friction
- the mechanism cannot be explained

## Initial success condition

The benchmark phase is successful only if:
- one simple baseline beats dumb comparators
- on holdout
- after friction
- with non-trivial trade count

Anything less should be treated as failure or a reason to narrow scope further.