# Phase 1 Benchmark for 2024 U.S. Senate Winner Markets

## Objective

Run the smallest honest benchmark suite on one narrow subset of 2024 U.S. Senate winner markets.

## MVP question

Can one simple baseline outperform dumb comparators on a holdout after delay and slippage assumptions?

## Initial strategy set

- no-trade
- random sanity
- naive mean-reversion
- simple family-consensus divergence baseline

## Family-consensus divergence idea

This is a deliberately crude benchmark.

At each decision time:
- compute a simple family reference from other active Senate state contests
- detect whether one contest looks unusually stale or divergent versus the family move
- enter only if divergence exceeds threshold
- exit on timeout or partial convergence

This is not meant to be production-grade.
It is meant to be falsifiable.

## Why use family consensus first

This avoids needing fully mature pairwise relationship logic in the first pass.
It gives a rough structural comparator while keeping implementation simple.

## Failure conditions

Stop or narrow further if:
- linking quality is weak
- benchmark trade count is tiny
- simple strategies collapse under friction
- results are not explainable in plain English

## Output requirement

Each benchmark run should emit:
- config used
- contest subset used
- strategy metrics
- holdout metrics
- trade log
- assumptions summary
- warning flags