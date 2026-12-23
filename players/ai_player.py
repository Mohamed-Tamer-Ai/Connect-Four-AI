# ==============================================================================
# [EN] Module: players/ai_player.py — AI agent with search statistics tracking
# [AR] الملف: وكيل الذكاء الاصطناعي الذي يربط مستوى الصعوبة بالبحث ويسجل إحصائيات الأداء
# ==============================================================================

import random
import time

from players.base_player import BasePlayer
from ai.minimax import minimax_decision
from ai.evaluation import evaluate
from ai.difficulty import DIFFICULTY_LEVELS


# [EN] AI agent using Alpha-Beta Minimax (optional randomness) and recording last_stats.
# [AR] وكيل ذكاء اصطناعي يستخدم البحث التنافسي مع التقليم ويحفظ عدد العقد والزمن لعرضهما في الواجهة
class AIPlayer(BasePlayer):
    """Represent an AI player using the Minimax algorithm with Alpha-Beta pruning."""

    # [EN] Validate difficulty key ('easy', 'medium', or 'hard') and initialize stats slot.
    # [AR] التحقق من صحة مستوى الصعوبة المختار وتهيئة مكان حفظ إحصائيات آخر حركة
    def __init__(self, difficulty="medium"):
        """Initialize the AI player with a difficulty level."""

        if difficulty not in DIFFICULTY_LEVELS:
            raise ValueError("Invalid difficulty level.")

        self.difficulty = difficulty
        self.last_stats = None   # {"nodes": ..., "time": ..., "random": ...} of the last move, for the UI

    # [EN] Measure runtime, optionally pick random move (Easy), else run Alpha-Beta search.
    # [AR] قياس الزمن واختيار حركة عشوائية حسب نسبة المستوى وإلا تشغيل البحث لاختيار أفضل عمود
    def choose_action(self, game, state):
        """Choose an action using Minimax, or a random legal one with the level's random_chance."""

        settings = DIFFICULTY_LEVELS[self.difficulty]
        start = time.perf_counter()

        # [EN] Random move branch used by Easy mode to simulate human-like mistakes.
        # [AR] مسار الحركة العشوائية في المستوى السهل لإعطاء اللاعبين فرصة عادلة للتحدي
        if random.random() < settings.get("random_chance", 0.0):
            action = random.choice(game.actions(state))
            self.last_stats = {"nodes": 0, "time": time.perf_counter() - start, "random": True}
            return action

        # [EN] Run Alpha-Beta Minimax with node counting enabled for UI/benchmark display.
        # [AR] استدعاء البحث التنافسي مع تفعيل عداد العقد لعرض سرعة التفكير للمستخدم
        stats = {"nodes": 0}
        action = minimax_decision(
            game,
            state,
            settings["depth"],
            evaluate,
            stats=stats
        )
        # [EN] Store node count, elapsed seconds, and non-random flag for describe_move().
        # [AR] حفظ عدد العقد المستكشفة والزمن المستغرق ليتم عرضهما بعد تنفيذ الحركة
        self.last_stats = {"nodes": stats["nodes"], "time": time.perf_counter() - start, "random": False}
        return action
