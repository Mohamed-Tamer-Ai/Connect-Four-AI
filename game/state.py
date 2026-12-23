# ==============================================================================
# [EN] Module: game/state.py — Immutable Connect Four State dataclass
# [AR] الملف: تمثيل حالة لعبة الأربعة المتتالية ككائن بيانات ثابت غير قابل للتعديل
# ==============================================================================

from dataclasses import dataclass


# [EN] frozen=True prevents accidental mutation during Minimax backtracking search.
# [AR] تفعيل وضع التجميد يمنع أي تعديل غير مقصود على الحالات القديمة أثناء البحث التراجعي
@dataclass(frozen=True)
class State:
    """Game state (immutable). Data only, no logic."""
    # [EN] board: 6x7 tuple of tuples (0 empty, 1 or 2 owner); board[0] is the bottom row.
    # [AR] اللوحة: شبكة ثابتة تخزن صفر للفراغ أو رقم اللاعب المالك والصف صفر يقع في الأسفل
    board: tuple          # ROWS x COLS tuple of tuples: 0 = empty, 1 or 2 = owner. board[0] is the bottom row
    # [EN] player: int (1 or 2) indicating whose turn it is next.
    # [AR] اللاعب الحالي: رقم اللاعب الذي حان دوره لإسقاط القرص التالي
    player: int           # 1 or 2, the player whose turn it is
    # [EN] last_move: (row, col) of the latest dropped disc, or None before move 1.
    # [AR] آخر حركة: إحداثيات آخر قرص سقط على اللوحة أو قيمة فارغة قبل بداية اللعب
    last_move: tuple      # (row, col) of the last disc, or None at the start
    # [EN] winner: 0 if unfinished or draw, otherwise winning player ID (1 or 2).
    # [AR] الفائز: صفر قبل نهاية اللعبة أو عند التعادل وإلا رقم اللاعب الفائز
    winner: int           # 0 = nobody yet, 1 or 2 = the winner
    # [EN] winning_cells: tuple of (row, col) coordinates forming the winning line(s) for UI highlight.
    # [AR] خانات الفوز: إحداثيات الأقراص التي شكلت خط الفوز لتظليلها وتمييزها في الواجهة
    winning_cells: tuple  # (row, col) cells of the winning line(s), () if nobody has won (for highlighting)
    # [EN] moves_played: total discs on board (board is full / draw when == ROWS * COLS = 42).
    # [AR] عدد الحركات المنفذة: إجمالي الأقراص على اللوحة وعند وصوله لاثنين وأربعين تمتلئ الرقعة
    moves_played: int     # number of discs on the board (the board is full when == ROWS * COLS)
