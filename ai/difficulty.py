"""Difficulty levels for the AI player.

Each level has two settings:
- depth: how many moves (plies) Minimax looks ahead.
- random_chance: probability of playing a random legal move instead of the Minimax move.

- easy:   depth 2, 30% random moves -> sees its own wins and the opponent's direct threats, but makes mistakes
- medium: depth 4 -> sees two moves of each player
- hard:   depth 6 -> sees three moves of each player

Measured average time per move (tests/benchmark.py): easy ~0.001s, medium ~0.012s, hard ~0.111s.

Each level is a dict so more settings can be added later without changing AIPlayer.
"""

DIFFICULTY_LEVELS = {
    "easy": {"depth": 2, "random_chance": 0.3},
    "medium": {"depth": 4, "random_chance": 0.0},
    "hard": {"depth": 6, "random_chance": 0.0},
}
