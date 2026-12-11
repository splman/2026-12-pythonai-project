# 0022: Hero and battle

## Status

Accepted

## Context

The game needs a playable hero and a turn-based fight against the dragon.

## Decision

Add a `Hero` class composing `Position` (like `Dragon`) that drops its gold
and records its last position when it dies, and a `fight` function in
`src/battle.py` where the dragon strikes first each turn.

## Consequences

Movement code is similar to `Dragon`; a shared base could remove it later.
