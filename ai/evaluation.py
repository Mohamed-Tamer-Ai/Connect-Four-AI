"""Heuristic evaluation of a Connect Four state, used by Minimax at the depth limit.

Exception to the golden rule (see CONTRACT.md): this is the ONLY AI file allowed to read
`state.board`, and only to read it. A positional heuristic must look at where the discs are;
the 6 Game methods cannot tell us that. ai/minimax.py still uses only the 6 methods.

Score convention (matches ai/minimax.py):
- Higher = better for `player`, lower = better for the opponent.
- A finished game is worth utility * WIN_SCORE. Any unfinished position stays far below
  WIN_SCORE (at most 69 windows * 80 + center bonus, about 6,000), so a real win always wins.
"""

# ==============================================================================
# [EN] Module: ai/evaluation.py — Window-based positional heuristic evaluation
# [AR] الملف: دالة التقييم الاستدلالية الموضعية للعمود الأوسط والنوافذ التسع والستين
# ==============================================================================

from ai.minimax import WIN_SCORE
from game.constants import COLS, CONNECT, EMPTY, PLAYER_1, PLAYER_2, ROWS, WINDOWS

# Weights copied from the single-file prototype.
# [EN] Heuristic weights; blocking opponent threats (-80) outweighs building ours (+50).
# [AR] أوزان التقييم: صد تهديد الخصم الثلاثي يأخذ أولوية أعلى من بناء تهديدنا نفسه
CENTER_WEIGHT = 3        # per own disc in the center column (the center is part of the most lines)
OWN_THREE = 50           # CONNECT-1 own discs + 1 empty cell in a window: a threat
OWN_TWO = 10             # CONNECT-2 own discs + 2 empty cells: a line that can grow
OPPONENT_THREE = 80      # the opponent's threat weighs more than ours: blocking comes first
OPPONENT_TWO = 10

# [EN] Index of the middle column (col 3 on a 7-column board).
# [AR] رقم العمود الأوسط الذي يدخل في أكبر عدد من الخطوط الأفقية والقطرية
CENTER_COL = COLS // 2


# [EN] Score a single 4-cell window based on counts of own, opponent, and empty cells.
# [AR] تقييم نافذة رباعية واحدة حسب عدد أقراصنا وأقراص الخصم والخانات الفارغة فيها
def score_window(cells, player, opponent):
    """Return the score of one window (a list of CONNECT cell values) for `player`."""
    own = cells.count(player)
    opp = cells.count(opponent)
    empty = cells.count(EMPTY)
    # [EN] Reward our threats (3+1 and 2+2); penalize opponent threats (stronger for 3+1).
    # [AR] مكافأة خطوطنا الواعدة ومعاقبة تهديدات الخصم بعقوبة أكبر عندما يقترب من الفوز
    if own == CONNECT - 1 and empty == 1:
        return OWN_THREE
    if own == CONNECT - 2 and empty == 2:
        return OWN_TWO
    if opp == CONNECT - 1 and empty == 1:
        return -OPPONENT_THREE
    if opp == CONNECT - 2 and empty == 2:
        return -OPPONENT_TWO
    return 0


# [EN] Evaluate board position: center-column balance plus sum over all 69 four-cell windows.
# [AR] حساب تقييم الموقف عبر فارق أقراص العمود الأوسط مضافاً إليه مجموع تقييم جميع النوافذ
def evaluate(game, state, player):
    """Return a score for `state` from the point of view of `player` (higher = better for `player`).

    score = 3 * (own center discs - opponent center discs) + sum of score_window over all 69 windows
    """
    # [EN] Terminal positions return exact +/-WIN_SCORE (or 0 draw) directly.
    # [AR] إذا انتهت اللعبة نرجع درجة الفوز أو الخسارة الحاسمة مباشرة دون التقدير الاستدلالي
    if game.is_terminal(state):
        return game.utility(state, player) * WIN_SCORE

    # [EN] Read-only access to state.board (documented heuristic exception in CONTRACT.md).
    # [AR] قراءة اللوحة للقراءة فقط دون تعديلها وهو الاستثناء الموثق في عقد المعمارية
    board = state.board                       # read-only (see the module docstring)
    opponent = PLAYER_1 + PLAYER_2 - player

    # [EN] Score net control of the center column weighted by CENTER_WEIGHT (3 per disc).
    # [AR] حساب أفضلية السيطرة على العمود الأوسط مضروبة في الوزن المخصص له
    center = [board[r][CENTER_COL] for r in range(ROWS)]
    score = CENTER_WEIGHT * (center.count(player) - center.count(opponent))

    # [EN] Accumulate scores across every horizontal, vertical, and diagonal 4-cell window.
    # [AR] تجميع درجات كل النوافذ الأفقية والرأسية والقطرية للحصول على التقييم النهائي للحالة
    for window in WINDOWS:
        score += score_window([board[r][c] for r, c in window], player, opponent)
    return score
