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

# ==============================================================================
# [EN] Module: ai/difficulty.py — Calibrated search depth and randomness per tier
# [AR] الملف: إعدادات عمق البحث ونسبة العشوائية لكل مستوى صعوبة في الذكاء الاصطناعي
# ==============================================================================

# [EN] Mapping from difficulty name -> {depth (plies), random_chance (probability)}.
# [AR] قاموس يحدد لكل مستوى صعوبة عدد خطوات البحث الأمامي واحتمالية ارتكاب حركة عشوائية
DIFFICULTY_LEVELS = {
    # [EN] Easy: 2-ply lookahead with 30% random moves so beginners can compete.
    # [AR] المستوى السهل: ينظر خطوتين للأمام مع احتمال خطأ عشوائي يناسب المبتدئين
    "easy": {"depth": 2, "random_chance": 0.3},
    # [EN] Medium: 4-ply deterministic Alpha-Beta search (2 moves per player).
    # [AR] المستوى المتوسط: بحث حتمي لأربع خطوات للأمام دون عشوائية أي نقلتين لكل لاعب
    "medium": {"depth": 4, "random_chance": 0.0},
    # [EN] Hard: 6-ply deterministic Alpha-Beta search (3 moves per player).
    # [AR] المستوى الصعب: بحث عميق لست خطوات للأمام أي ثلاث نقلات متتالية لكل لاعب
    "hard": {"depth": 6, "random_chance": 0.0},
}
