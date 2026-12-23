"""Tests for the game rules (game/connect_four.py). Run: python tests/test_rules.py"""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.connect_four import ConnectFour
from game.constants import COLS, COLUMN_ORDER, EMPTY, ROWS, WINDOWS
from game.game_interface import Game

TOTAL_CELLS = ROWS * COLS   # 42 on a 6x7 board


def play(game, state, moves):
    """Apply a list of columns one after another and return the final state."""
    for action in moves:
        state = game.result(state, action)
    return state


def count_discs(state):
    """Return (discs of player 1, discs of player 2)."""
    cells = [cell for row in state.board for cell in row]
    return cells.count(1), cells.count(2)


def test_is_a_game():
    assert isinstance(ConnectFour(), Game)


def test_constants():
    assert len(WINDOWS) == 69
    assert COLUMN_ORDER == (3, 2, 4, 1, 5, 0, 6)


def test_initial_state():
    game = ConnectFour()
    state = game.initial_state()
    assert len(state.board) == ROWS and all(len(row) == COLS for row in state.board)
    assert all(cell == EMPTY for row in state.board for cell in row)
    assert game.player(state) == 1
    assert state.last_move is None and state.winner == EMPTY and state.winning_cells == ()
    assert state.moves_played == 0
    assert not game.is_terminal(state)
    assert game.utility(state, 1) == 0 and game.utility(state, 2) == 0


def test_actions_center_first():
    game = ConnectFour()
    assert game.actions(game.initial_state()) == list(COLUMN_ORDER)


def test_gravity_stacks_discs():
    game = ConnectFour()
    state = play(game, game.initial_state(), [3, 3, 3])
    assert state.board[0][3] == 1 and state.board[1][3] == 2 and state.board[2][3] == 1
    assert state.board[3][3] == EMPTY
    assert state.last_move == (2, 3)
    assert game.player(state) == 2          # turns alternate
    assert state.moves_played == 3


def test_full_column_is_illegal():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0] * ROWS)
    assert 0 not in game.actions(state)
    assert len(game.actions(state)) == COLS - 1
    for bad in (0, -1, COLS, "3", None):
        try:
            game.result(state, bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"result() accepted the illegal action {bad!r}")


def test_result_does_not_change_old_state():
    game = ConnectFour()
    state = game.initial_state()
    before = state.board
    new_state = game.result(state, 3)
    assert state.board == before and state.moves_played == 0 and state.player == 1
    assert new_state is not state
    try:
        new_state.player = 1
    except AttributeError:      # dataclass(frozen=True) raises FrozenInstanceError (an AttributeError)
        pass
    else:
        raise AssertionError("State should be immutable")


def test_horizontal_win():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 0, 1, 1, 2, 2, 3])
    assert state.winner == 1
    assert state.winning_cells == ((0, 0), (0, 1), (0, 2), (0, 3))
    assert game.is_terminal(state)
    assert game.utility(state, 1) == 1 and game.utility(state, 2) == -1
    assert game.actions(state) == []


def test_vertical_win():
    game = ConnectFour()
    state = play(game, game.initial_state(), [6, 0, 6, 0, 6, 0, 5, 0])   # player 2 wins in column 0
    assert state.winner == 2
    assert state.winning_cells == ((0, 0), (1, 0), (2, 0), (3, 0))
    assert game.utility(state, 2) == 1 and game.utility(state, 1) == -1


def test_diagonal_up_right_win():
    game = ConnectFour()
    #   player 1 builds (0,0) (1,1) (2,2) (3,3)
    moves = [0, 1, 1, 2, 2, 3, 2, 3, 3, 6, 3]
    state = play(game, game.initial_state(), moves)
    assert state.winner == 1
    assert state.winning_cells == ((0, 0), (1, 1), (2, 2), (3, 3))


def test_diagonal_up_left_win():
    game = ConnectFour()
    #   player 1 builds (0,6) (1,5) (2,4) (3,3): the mirror of the test above
    moves = [6, 5, 5, 4, 4, 3, 4, 3, 3, 0, 3]
    state = play(game, game.initial_state(), moves)
    assert state.winner == 1
    assert state.winning_cells == ((0, 6), (1, 5), (2, 4), (3, 3))


def test_five_in_a_row_highlights_all_cells():
    game = ConnectFour()
    # player 1 has 0, 1, 3, 4 on the bottom row, then fills the gap at 2
    state = play(game, game.initial_state(), [0, 0, 1, 1, 3, 3, 4, 4, 2])
    assert state.winner == 1
    assert state.winning_cells == tuple((0, c) for c in range(5))


def draw_moves():
    """A known full-board game with no winner.

    Columns are filled in pairs (0-1, 2-3, 4-5), then column 6 alone. Each pair ends as
    1 1 1 2 2 2 / 2 2 2 1 1 1 from the bottom, so no column has 4 in a row, rows alternate
    colors and the diagonals never get more than 2 discs of the same color in a row.
    """
    return [0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0,
            2, 3, 2, 3, 2, 3, 3, 2, 3, 2, 3, 2,
            4, 5, 4, 5, 4, 5, 5, 4, 5, 4, 5, 4,
            6, 6, 6, 6, 6, 6]


def test_full_board_draw():
    game = ConnectFour()
    state = play(game, game.initial_state(), draw_moves())
    assert state.moves_played == TOTAL_CELLS
    assert state.winner == EMPTY and state.winning_cells == ()
    assert game.is_terminal(state)
    assert game.utility(state, 1) == 0 and game.utility(state, 2) == 0
    assert game.actions(state) == []


def test_win_on_last_move_is_a_win():
    """When the 42nd disc (board full) makes 4 in a row, it is a win, not a draw."""
    game = ConnectFour()
    found = False
    rng = random.Random(7)
    for _ in range(5000):          # random games until one is won exactly on the last move
        state = game.initial_state()
        while not game.is_terminal(state):
            state = game.result(state, rng.choice(game.actions(state)))
        if state.moves_played == TOTAL_CELLS and state.winner != EMPTY:
            found = True
            break
    assert found, "no random game ended with a win on the 42nd move"
    assert game.is_terminal(state)
    assert game.utility(state, state.winner) == 1          # a win, not a draw
    assert state.last_move in state.winning_cells


def test_game_over_rejects_moves():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 0, 1, 1, 2, 2, 3])
    try:
        game.result(state, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("result() must refuse moves after the game is over")


def test_random_full_games():
    """200 random games: every game ends in a valid terminal state and the counts stay consistent."""
    game = ConnectFour()
    rng = random.Random(2026)
    for _ in range(200):
        state = game.initial_state()
        while not game.is_terminal(state):
            mover = game.player(state)
            state = game.result(state, rng.choice(game.actions(state)))
            ones, twos = count_discs(state)
            assert ones + twos == state.moves_played
            assert ones - twos in (0, 1)                    # player 1 started
            assert state.board[state.last_move[0]][state.last_move[1]] == mover
        assert game.actions(state) == []
        assert state.winner != EMPTY or state.moves_played == TOTAL_CELLS
        if state.winner != EMPTY:
            assert len(state.winning_cells) >= 4
            assert all(state.board[r][c] == state.winner for r, c in state.winning_cells)
        assert game.utility(state, 1) == -game.utility(state, 2)


def run_all():
    """Run every test_* function of this file and print a summary."""
    tests = [(name, func) for name, func in globals().items() if name.startswith("test_") and callable(func)]
    for name, func in tests:
        func()
        print(f"ok  {name}")
    print(f"\nAll {len(tests)} tests passed.")


if __name__ == "__main__":
    run_all()
