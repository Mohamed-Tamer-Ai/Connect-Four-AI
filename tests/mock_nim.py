"""A tiny mock game (Nim) that uses the same Game interface.

It lets the AI (ai/minimax.py) be tested on its own, before the real Connect Four rules are ready.
"""

# ==============================================================================
# [EN] Module: tests/mock_nim.py — Minimal mock Game (Nim) for isolated AI testing
# [AR] الملف: لعبة تجريبية بسيطة تطبق نفس عقد اللعبة لاختبار محرك الذكاء الاصطناعي بمفرده
# ==============================================================================

import os
import sys

# Allow running this file directly from anywhere.
# [EN] Add project root to sys.path so game.game_interface imports cleanly.
# [AR] إضافة المجلد الرئيسي لمسار البحث حتى يمكن تشغيل الملف مباشرة من أي مكان
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.game_interface import Game


# [EN] Nim game: state = (stones_left, player_to_move); leave a multiple of 4 to win.
# [AR] لعبة نيم: يسحب اللاعب حجراً إلى ثلاثة أحجار والفائز من يسحب آخر حجر وترك مضاعفات الأربعة يضمن الفوز
class NimGame(Game):
    """One pile, take 1 to 3 stones, whoever takes the last stone wins.

    State: (stones_left, player_to_move).
    Known strategy: always leave a multiple of 4 stones to the opponent.
    """

    def __init__(self, stones=10):
        """Store the starting number of stones."""
        self.stones = stones

    # [EN] Initial state: full pile with Player 1 moving first.
    # [AR] حالة البداية: الكومة كاملة ويبدأ اللاعب الأول
    def initial_state(self):
        """Return the full pile, player 1 to move."""
        return (self.stones, 1)

    # [EN] Active player ID is stored at index 1 of the state tuple.
    # [AR] رقم اللاعب صاحب الدور محفوظ في العنصر الثاني من الحالة
    def player(self, state):
        """Return the player whose turn it is."""
        return state[1]

    # [EN] Legal moves: take 1, 2, or 3 stones without exceeding stones remaining.
    # [AR] الحركات القانونية: سحب حجر أو اثنين أو ثلاثة دون تجاوز العدد المتبقي
    def actions(self, state):
        """Return how many stones may be taken (1, 2 or 3, never more than what is left)."""
        return [n for n in (1, 2, 3) if n <= state[0]]

    # [EN] Return NEW state tuple with remaining stones reduced and turn switched.
    # [AR] إرجاع حالة جديدة بعد طرح الأحجار المسحوبة وتبديل الدور للخصم
    def result(self, state, action):
        """Return the NEW state after taking `action` stones."""
        return (state[0] - action, 3 - state[1])

    # [EN] Game ends when zero stones remain in the pile.
    # [AR] تنتهي اللعبة عندما تنفد جميع الأحجار من الكومة
    def is_terminal(self, state):
        """Return True when the pile is empty."""
        return state[0] == 0

    # [EN] Player forced to move on empty pile loses (-1); the previous mover won (+1).
    # [AR] اللاعب الذي يأتي دوره على كومة فارغة يخسر لأن الخصم سحب آخر حجر وفاز
    def utility(self, state, player):
        """At the end the player to move has nothing to take: the other player took the last stone and won."""
        if not self.is_terminal(state):
            return 0
        return -1 if state[1] == player else 1


# [EN] Trivial heuristic returning 0 because Nim searches straight to terminal states.
# [AR] دالة تقييم صفرية لأن شجرة اللعبة صغيرة وتُبحث حتى النهاية الحقيقية
def nim_evaluate(game, state, player):
    """Heuristic for Nim at the depth limit: we know nothing, so 0."""
    return 0


# [EN] Quick standalone sanity demo verifying NimGame transitions.
# [AR] تجربة سريعة مستقلة للتأكد من عمل اللعبة التجريبية
if __name__ == "__main__":
    nim = NimGame()
    state = nim.initial_state()
    print("Start:", state, "actions:", nim.actions(state))
    state = nim.result(state, 2)
    print("After taking 2:", state)
