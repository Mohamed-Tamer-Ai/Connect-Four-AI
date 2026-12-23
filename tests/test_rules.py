"""Tests for the game rules (game/connect_four.py). Run: python tests/test_rules.py"""

# ==============================================================================
# [EN] Module: tests/test_rules.py — 16 rule tests including 200 random full games
# [AR] الملف: ستة عشر اختباراً آلياً لقواعد اللعبة شاملةً محاكاة مئتي مباراة عشوائية كاملة
# ==============================================================================

import os
import random
import sys

# [EN] Add project root to sys.path so imports work regardless of current directory.
# [AR] إضافة مجلد المشروع الرئيسي لمسار البحث لتسهيل تشغيل الاختبار من أي مسار
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.connect_four import ConnectFour
from game.constants import COLS, COLUMN_ORDER, EMPTY, ROWS, WINDOWS
from game.game_interface import Game

TOTAL_CELLS = ROWS * COLS   # 42 on a 6x7 board


# [EN] Helper that plays a list of 0-based columns sequentially.
# [AR] دالة مساعدة لتنفيذ سلسلة من الأعمدة بالتتابع للوصول إلى موضع اختبار معين
def play(game, state, moves):
    """Apply a list of columns one after another and return the final state."""
    for action in moves:
        state = game.result(state, action)
    return state


# [EN] Count total discs owned by Player 1 and Player 2 on the board.
# [AR] حساب إجمالي عدد أقراص اللاعب الأول وأقراص اللاعب الثاني على اللوحة
def count_discs(state):
    """Return (discs of player 1, discs of player 2)."""
    cells = [cell for row in state.board for cell in row]
    return cells.count(1), cells.count(2)


# [EN] Verify ConnectFour properly implements the abstract Game contract.
# [AR] التحقق من أن صنف اللعبة يطبق الواجهة المجردة بشكل صحيح
def test_is_a_game():
    assert isinstance(ConnectFour(), Game)


# [EN] Verify precomputed 69 winning windows and center-first COLUMN_ORDER.
# [AR] التحقق من عدد النوافذ الفائزة وترتيب الأعمدة من المنتصف إلى الأطراف
def test_constants():
    assert len(WINDOWS) == 69
    assert COLUMN_ORDER == (3, 2, 4, 1, 5, 0, 6)


# [EN] Verify empty starting board, zero moves played, and Player 1 to move first.
# [AR] التحقق من بدء اللوحة فارغة تماماً وتصفير العدادات وبداية الدور عند اللاعب الأول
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


# [EN] Verify actions() returns legal columns in center-first order.
# [AR] التحقق من أن دالة الحركات تعيد الأعمدة المتاحة مرتبةً من المنتصف للأطراف
def test_actions_center_first():
    game = ConnectFour()
    assert game.actions(game.initial_state()) == list(COLUMN_ORDER)


# [EN] Verify gravity stacks discs upward from row 0 inside the chosen column.
# [AR] التحقق من عمل الجاذبية وتراكم الأقراص من الصف السفلي نحو الأعلى
def test_gravity_stacks_discs():
    game = ConnectFour()
    state = play(game, game.initial_state(), [3, 3, 3])
    assert state.board[0][3] == 1 and state.board[1][3] == 2 and state.board[2][3] == 1
    assert state.board[3][3] == EMPTY
    assert state.last_move == (2, 3)
    assert game.player(state) == 2          # turns alternate
    assert state.moves_played == 3


# [EN] Verify a full column is removed from actions() and invalid inputs raise ValueError.
# [AR] التحقق من استبعاد العمود الممتلئ من الحركات المتاحة ورفض القيم الخاطئة برفع خطأ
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


# [EN] Verify State immutability: result() returns a new frozen State instance.
# [AR] التحقق من ثبات الحالة وعدم إمكانية تعديل حقولها بعد الإنشاء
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


# [EN] Verify horizontal 4-in-a-row win detection, utility, and empty actions().
# [AR] التحقق من رصد الفوز الأفقي وإيقاف اللعب وتحديد خانات الفوز الصحيحة
def test_horizontal_win():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 0, 1, 1, 2, 2, 3])
    assert state.winner == 1
    assert state.winning_cells == ((0, 0), (0, 1), (0, 2), (0, 3))
    assert game.is_terminal(state)
    assert game.utility(state, 1) == 1 and game.utility(state, 2) == -1
    assert game.actions(state) == []


# [EN] Verify vertical 4-in-a-row win detection for Player 2.
# [AR] التحقق من رصد الفوز الرأسي للاعب الثاني في العمود الأول
def test_vertical_win():
    game = ConnectFour()
    state = play(game, game.initial_state(), [6, 0, 6, 0, 6, 0, 5, 0])   # player 2 wins in column 0
    assert state.winner == 2
    assert state.winning_cells == ((0, 0), (1, 0), (2, 0), (3, 0))
    assert game.utility(state, 2) == 1 and game.utility(state, 1) == -1


# [EN] Verify up-right diagonal 4-in-a-row win detection.
# [AR] التحقق من رصد الفوز القطري المتجه لأعلى يميناً
def test_diagonal_up_right_win():
    game = ConnectFour()
    #   player 1 builds (0,0) (1,1) (2,2) (3,3)
    moves = [0, 1, 1, 2, 2, 3, 2, 3, 3, 6, 3]
    state = play(game, game.initial_state(), moves)
    assert state.winner == 1
    assert state.winning_cells == ((0, 0), (1, 1), (2, 2), (3, 3))


# [EN] Verify up-left diagonal 4-in-a-row win detection.
# [AR] التحقق من رصد الفوز القطري المتجه لأعلى يساراً
def test_diagonal_up_left_win():
    game = ConnectFour()
    #   player 1 builds (0,6) (1,5) (2,4) (3,3): the mirror of the test above
    moves = [6, 5, 5, 4, 4, 3, 4, 3, 3, 0, 3]
    state = play(game, game.initial_state(), moves)
    assert state.winner == 1
    assert state.winning_cells == ((0, 6), (1, 5), (2, 4), (3, 3))


# [EN] Verify bridging two pairs into 5-in-a-row highlights all 5 winning discs.
# [AR] التحقق من أن تشكيل خط من خمسة أقراص يميز جميع الخانات الخمس معاً
def test_five_in_a_row_highlights_all_cells():
    game = ConnectFour()
    # player 1 has 0, 1, 3, 4 on the bottom row, then fills the gap at 2
    state = play(game, game.initial_state(), [0, 0, 1, 1, 3, 3, 4, 4, 2])
    assert state.winner == 1
    assert state.winning_cells == tuple((0, c) for c in range(5))


# [EN] Deterministic sequence that fills all 42 cells with zero winning lines (draw).
# [AR] تسلسل حركات معروف يملأ جميع خانات اللوحة دون وجود أي خط فائز لاختبار التعادل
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


# [EN] Verify full board with no winner reports terminal state and utility 0 for both players.
# [AR] التحقق من أن امتلاء اللوحة دون فائز يُحسب تعادلاً بمنفعة صفرية للطرفين
def test_full_board_draw():
    game = ConnectFour()
    state = play(game, game.initial_state(), draw_moves())
    assert state.moves_played == TOTAL_CELLS
    assert state.winner == EMPTY and state.winning_cells == ()
    assert game.is_terminal(state)
    assert game.utility(state, 1) == 0 and game.utility(state, 2) == 0
    assert game.actions(state) == []


# [EN] Verify winning on move 42 (last empty cell) counts as a win rather than a draw.
# [AR] التحقق من أن الفوز في الحركة الثانية والأربعين الأخيرة يُحتسب فوزاً لا تعادلاً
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


# [EN] Verify result() rejects any action attempted after a game has already terminated.
# [AR] التحقق من منع تنفيذ أي حركة بعد انتهاء المباراة
def test_game_over_rejects_moves():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 0, 1, 1, 2, 2, 3])
    try:
        game.result(state, 4)
    except ValueError:
        pass
    else:
        raise AssertionError("result() must refuse moves after the game is over")


# [EN] Fuzz test: 200 seeded random full games asserting disc counts and terminal invariants.
# [AR] اختبار شامل لمئتي مباراة عشوائية كاملة للتحقق من سلامة أعداد الأقراص ونهاية كل مباراة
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


# [EN] Execute all test_* functions and print a summary line.
# [AR] تشغيل كل دوال الاختبار في هذا الملف وطباعة ملخص النجاح
def run_all():
    """Run every test_* function of this file and print a summary."""
    tests = [(name, func) for name, func in globals().items() if name.startswith("test_") and callable(func)]
    for name, func in tests:
        func()
        print(f"ok  {name}")
    print(f"\nAll {len(tests)} tests passed.")


if __name__ == "__main__":
    run_all()
