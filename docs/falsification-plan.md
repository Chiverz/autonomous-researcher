# Falsification Plan

## Purpose

This document defines how the project can fail early and honestly.

The goal is not to prove the idea right.
The goal is to discover whether it is worth continuing.

## Premise-level kill shot

If we cannot create a trustworthy decision-time dataset and show that one stupidly simple baseline survives holdout plus friction, the entire autoresearch concept should be treated as unproven and probably not worth scaling.

## Gate 1: replay trust

### Questions
- Can we reconstruct what was knowable at a decision point?
- Can we distinguish known information from hindsight?
- Can we timestamp state transitions with reasonable confidence?
- Can we explain replay assumptions clearly?

### Failure conditions
- historical state cannot be replayed with confidence
- key timestamps are missing or unreliable
- joins depend on hindsight or manual guesswork
- related-market linking is too noisy to trust

If Gate 1 fails, the project is near-fatal.

## Gate 2: benchmark viability

### Questions
- Does one simple baseline outperform dumb comparators?
- Does it survive holdout?
- Does it survive delay/slippage stress?
- Is the trade count large enough to matter?

### Failure conditions
- no simple baseline beats no-trade/random/dumb comparators
- apparent edge disappears under modest friction
- results depend on sparse trades
- results fail on later-period holdout

If Gate 2 fails, do not scale into mutation or agent search.

## Adversarial checks

We should actively try to break the result:

- shuffle labels
- shift timestamps
- remove fragile joins
- vary delay assumptions
- vary slippage assumptions
- test later periods only
- remove one key feature family
- perturb market linking rules

If the result collapses under modest stress, treat it as fragile or false.

## Continuation criteria

The project can continue only if all of the following are true:

- historical state replay is reasonably trustworthy
- one market family can be linked with acceptable precision
- one simple baseline beats dumb comparators on holdout
- edge survives harsher friction assumptions
- trade count is not embarrassingly sparse
- the mechanism can be explained in plain English

## Economic caution

Even if a result is statistically positive, the project should still be questioned if it is:
- too infrequent
- too capacity-limited
- too regime-specific
- too operationally ambiguous

A positive backtest is not enough.
The edge must be non-trivial enough to justify continued work.