# Tiny Checkers — strongest checkers engine in 4 KB of Python

`main.py` (4,041 bytes) is a deterministic English-draughts engine: bitboards,
alpha-beta with transposition table, killer + history ordering, quiescence
through captures only, and iterative deepening with a fixed 5,000-node budget
per move (no clock, no randomness). Eval mirrors the house engine's
piece-square tables (man 100, king 150). Practice Elo ~1,267 (trial-0).
