"""Tests for ai/minimax.py: first on Nim (tests/mock_nim.py), then on Connect Four.

Run: python tests/test_minimax.py
"""

# ==============================================================================
# [EN] Module: tests/test_minimax.py — 12 tests verifying AI on Nim & Connect Four
# [AR] الملف: اثنا عشر اختباراً للتحقق من صحة خوارزمية البحث والتقليم والترتيب والتقييم
# ==============================================================================

import os
import random
import sys

# Allow running this file directly from anywhere: the project root (for game/, ai/)
# and this folder (for mock_nim; "tests" may clash with another installed package of that name).
# [EN] Add both project root and tests/ folder to sys.path cleanly.
# [AR] إضافة المجلد الرئيسي ومجلد الاختبارات لمسار البحث لتشغيل الملف دون تعارض
TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(TESTS_DIR))
sys.path.insert(0, TESTS_DIR)

from ai.evaluation import evaluate
from ai.minimax import WIN_SCORE, alphabeta_value, minimax_decision, minimax_value, order_actions
from game.connect_four import ConnectFour
from mock_nim import NimGame, nim_evaluate

INF = float("inf")


# [EN] Helper applying a sequence of actions sequentially.
# [AR] دالة مساعدة لتنفيذ سلسلة من الحركات المتتالية
def play(game, state, moves):
    """Apply a list of actions one after another and return the final state."""
    for action in moves:
        state = game.result(state, action)
    return state


# [EN] Sample `count` deterministic random non-terminal positions for thorough testing.
# [AR] توليد مواضع لعب عشوائية غير منتهية لاختبار تطابق الخوارزميات في حالات متنوعة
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

# [EN] Verify AI finds the mathematically optimal Nim move (leave a multiple of 4).
# [AR] التحقق من اختيار الحركة الرابحة رياضياً في لعبة نيم بترك مضاعفات الأربعة للخصم
def test_nim_winning_move():
    """From n stones the winning move leaves a multiple of 4."""
    for stones in (5, 6, 7, 9, 10, 11):
        nim = NimGame(stones)
        for prune in (True, False):
            action = minimax_decision(nim, nim.initial_state(), stones, nim_evaluate, prune=prune)
            assert (stones - action) % 4 == 0, (stones, action, prune)


# [EN] Verify Nim positions divisible by 4 evaluate negative (lost) and others positive (won).
# [AR] التحقق من أن مضاعفات الأربعة تُقيم كخسارة وبقية المواضع تُقيم كفوز
def test_nim_values():
    """A multiple of 4 is lost for the player to move, anything else is won."""
    for stones in range(1, 11):
        nim = NimGame(stones)
        value = minimax_value(nim, nim.initial_state(), stones, 1, nim_evaluate)
        assert (value < 0) == (stones % 4 == 0), (stones, value)


# [EN] Confirm Alpha-Beta produces exact same values as plain Minimax on Nim with/without order.
# [AR] التأكد من تطابق قيمة التقليم مع قيمة البحث الكامل في لعبة نيم مع الترتيب وبدونه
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

# [EN] Confirm Alpha-Beta equals plain Minimax across 25 random Connect Four positions.
# [AR] التأكد من تطابق قيمة التقليم مع البحث الصريح عبر خمسة وعشرين موضعاً عشوائياً في اللعبة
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


# [EN] Confirm minimax_decision() yields equal-value moves with and without pruning.
# [AR] التأكد من أن القرار المختار مع التقليم يمتلك نفس جودة القرار المختار بدون تقليم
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


# [EN] Tactical check: AI must immediately complete a winning horizontal 4-in-a-row.
# [AR] اختبار تكتيكي: يجب على الذكاء الاصطناعي استغلال الفوز الأفقي الفوري عند توفره
def test_c4_takes_immediate_win():
    game = ConnectFour()
    # player 1: bottom row columns 0, 1, 2 -> column 3 wins
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2, 5])
    for depth in (1, 2, 4, 6):
        assert minimax_decision(game, state, depth, evaluate) == 3, depth


# [EN] Tactical check: AI must block an opponent's immediate horizontal win threat.
# [AR] اختبار دفاعي: يجب على الذكاء الاصطناعي صد تهديد الفوز الأفقي المباشر للخصم
def test_c4_blocks_immediate_threat():
    game = ConnectFour()
    # player 1 threatens column 3; player 2 must block it
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2])
    for depth in (2, 4, 6):
        assert minimax_decision(game, state, depth, evaluate) == 3, depth


# [EN] Tactical check: AI must block an opponent's immediate vertical 3-disc stack.
# [AR] اختبار دفاعي: يجب على الذكاء الاصطناعي صد تهديد الفوز الرأسي المباشر للخصم
def test_c4_blocks_vertical_threat():
    game = ConnectFour()
    # player 1 has 3 discs stacked in column 0; player 2 must play column 0
    state = play(game, game.initial_state(), [0, 6, 0, 5, 0])
    for depth in (2, 4):
        assert minimax_decision(game, state, depth, evaluate) == 0, depth


# [EN] Verify WIN_SCORE + depth scoring strictly favors winning sooner over winning later.
# [AR] التحقق من أن درجة الفوز مضافاً إليها العمق المتبقي تجعل الوكيل يفضل الفوز الأسرع دائماً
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


# [EN] Verify order_actions() places the winning move first without dropping any legal column.
# [AR] التحقق من وضع الحركة الفائزة في أول القائمة دون فقدان أي عمود قانوني
def test_order_actions_puts_winning_move_first():
    game = ConnectFour()
    state = play(game, game.initial_state(), [0, 6, 1, 6, 2, 5])
    ordered = order_actions(game, state, game.actions(state), game.player(state))
    assert ordered[0] == 3
    assert sorted(ordered) == sorted(game.actions(state))


# [EN] Safety bound: heuristic score must remain strictly within (-WIN_SCORE, +WIN_SCORE).
# [AR] قيد أمان رياضي: يجب أن تبقى درجة التقييم أقل دائماً من درجة الفوز الحقيقي
def test_evaluation_stays_below_win_score():
    game = ConnectFour()
    for state in random_positions(game, 200, 40, seed=3):
        for player in (1, 2):
            assert abs(evaluate(game, state, player)) < WIN_SCORE


# [EN] Verify Alpha-Beta visits strictly fewer nodes than plain Minimax at depth 4.
# [AR] التحقق من أن التقليم يفحص عدداً أقل بكثير من العقد مقارنة بالبحث الصريح
def test_alphabeta_visits_fewer_nodes():
    game = ConnectFour()
    state = game.initial_state()
    plain, pruned = {"nodes": 0}, {"nodes": 0}
    minimax_decision(game, state, 4, evaluate, prune=False, stats=plain)
    minimax_decision(game, state, 4, evaluate, prune=True, stats=pruned)
    assert pruned["nodes"] < plain["nodes"], (pruned, plain)


# [EN] Execute all test_* functions and print a summary line.
# [AR] تشغيل جميع دوال الاختبار في الملف وطباعة ملخص النتائج
def run_all():
    """Run every test_* function of this file and print a summary."""
    tests = [(name, func) for name, func in globals().items() if name.startswith("test_") and callable(func)]
    for name, func in tests:
        func()
        print(f"ok  {name}")
    print(f"\nAll {len(tests)} tests passed.")


if __name__ == "__main__":
    run_all()
