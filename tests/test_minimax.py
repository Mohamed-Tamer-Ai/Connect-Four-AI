"""Tests for ai/minimax.py: first on Nim (tests/mock_nim.py), then on Connect Four.

Run: python tests/test_minimax.py
"""

import os
import random
import sys

# Allow running this file directly from anywhere: the project root (for game/, ai/)
# and this folder (for mock_nim; "tests" may clash with another installed package of that name).
TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(TESTS_DIR))
sys.path.insert(0, TESTS_DIR)

from ai.evaluation import evaluate
from ai.minimax import WIN_SCORE, alphabeta_value, minimax_decision, minimax_value, order_actions
from game.connect_four import ConnectFour
from mock_nim import NimGame, nim_evaluate

INF = float("inf")


def play(game, state, moves):
    """Apply a list of actions one after another and return the final state."""
    for action in moves:
        state = game.result(state, action)
    return state


def random_positions(game, count, max_moves, seed):
    """Return `count` random non-terminal positions reached with up to `max_moves` random moves."""
    rng = random.Random(seed)
    positions = []
    while len(positions) < count:
        state = game.initial_state()
        for _ in range(rng.randint(0, max_moves)):
            if game.is_terminal(state):
                break
            state = game.result(state, rng.choice(game.actions(state)))
        if not game.is_terminal(state):
            positions.append(state)
    return positions


# ---------------- Nim ----------------

def test_nim_winning_move():
    """From n stones the winning move leaves a multiple of 4."""
    for stones in (5, 6, 7, 9, 10, 11):
        nim = NimGame(stones)
        for prune in (True, False):
            action = minimax_decision(nim, nim.initial_state(), stones, nim_evaluate, prune=prune)
            assert (stones - action) % 4 == 0, (stones, action, prune)


def test_nim_values():
    """A multiple of 4 is lost for the player to move, anything else is won."""
    for stones in range(1, 11):
        nim = NimGame(stones)
        value = minimax_value(nim, nim.initial_state(), stones, 1, nim_evaluate)
        assert (value < 0) == (stones % 4 == 0), (stones, value)


def test_nim_alphabeta_equals_minimax():
    for stones in range(1, 13):
        nim = NimGame(stones)
        state = nim.initial_state()
        for depth in range(1, stones + 1):
            expected = minimax_value(nim, state, depth, 1, nim_evaluate)
            for order in (True, False):
                got = alphabeta_value(nim, state, depth, -INF, INF, 1, nim_evaluate, order)
                assert got == expected, (stones, depth, order, got, expected)


# ---------------- Connect Four ----------------

def test_c4_alphabeta_equals_minimax():
    """Alpha-Beta must return exactly the plain minimax value, with and without ordering."""
    game = ConnectFour()
    for state in random_positions(game, 25, 20, seed=11):
        me = game.player(state)
        for depth in (1, 2, 3):
            expected = minimax_value(game, state, depth, me, evaluate)
            for order in (True, False):
                got = alphabeta_value(game, state, depth, -INF, INF, me, evaluate, order)
                assert got == expected, (depth, order, got, expected)


def test_c4_decision_same_value_with_and_without_pruning():
    """The move chosen with pruning is worth as much as the move chosen without it."""
    game = ConnectFour()
    for state in random_positions(game, 10, 16, seed=5):
        me = game.player(state)
        depth = 3
        values = []
        for prune in (True, False):
            action = minimax_decision(game, state, depth, evaluate, prune=prune)
            values.append(minimax_value(game, game.result(state, action), depth - 1, me, evaluate))
        assert values[0] == values[1], values


def test_c4_takes_immediate_win():
    game = ConnectFour()
    # player 1: bottom row columns 0, 1, 2 -> column 3 wins
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2, 5])
    for depth in (1, 2, 4, 6):
        assert minimax_decision(game, state, depth, evaluate) == 3, depth


def test_c4_blocks_immediate_threat():
    game = ConnectFour()
    # player 1 threatens column 3; player 2 must block it
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2])
    for depth in (2, 4, 6):
        assert minimax_decision(game, state, depth, evaluate) == 3, depth


def test_c4_blocks_vertical_threat():
    game = ConnectFour()
    # player 1 has 3 discs stacked in column 0; player 2 must play column 0
    state = play(game, game.initial_state(), [0, 6, 0, 5, 0])
    for depth in (2, 4):
        assert minimax_decision(game, state, depth, evaluate) == 0, depth


def test_c4_prefers_faster_win():
    """With a win available now, the value is WIN_SCORE + (depth - 1): the fastest possible win."""
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2, 5])
    depth = 4
    value = alphabeta_value(game, state, depth, -INF, INF, game.player(state), evaluate)
    assert value == WIN_SCORE + depth - 1, value
    # A win found one move later is worth less than a win now.
    slower = alphabeta_value(game, game.result(state, 4), depth - 1, -INF, INF, 1, evaluate)
    assert slower < value


def test_order_actions_puts_winning_move_first():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2, 5])
    ordered = order_actions(game, state, game.actions(state), game.player(state))
    assert ordered[0] == 3
    assert sorted(ordered) == sorted(game.actions(state))


def test_evaluation_stays_below_win_score():
    game = ConnectFour()
    for state in random_positions(game, 200, 40, seed=3):
        for player in (1, 2):
            assert abs(evaluate(game, state, player)) < WIN_SCORE


def test_alphabeta_visits_fewer_nodes():
    game = ConnectFour()
    state = game.initial_state()
    plain, pruned = {"nodes": 0}, {"nodes": 0}
    minimax_decision(game, state, 4, evaluate, prune=False, stats=plain)
    minimax_decision(game, state, 4, evaluate, prune=True, stats=pruned)
    assert pruned["nodes"] < plain["nodes"], (pruned, plain)


def run_all():
    """Run every test_* function of this file and print a summary."""
    tests = [(name, func) for name, func in globals().items() if name.startswith("test_") and callable(func)]
    for name, func in tests:
        func()
        print(f"ok  {name}")
    print(f"\nAll {len(tests)} tests passed.")


if __name__ == "__main__":
    run_all()
