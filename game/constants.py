"""Shared constants for the whole project. Import them, never hard-code these values."""

# ==============================================================================
# [EN] Module: game/constants.py — Board dimensions, directions, ordering & 69 windows
# [AR] الملف: الثوابت المشتركة لأبعاد اللوحة واتجاهات الفوز وترتيب الأعمدة والنوافذ الفائزة
# ==============================================================================

# [EN] Standard Connect Four board size: 6 rows (row 0 at bottom) x 7 columns, connect 4.
# [AR] أبعاد لوحة اللعبة القياسية: ستة صفوف وسبعة أعمدة والصف صفر هو الصف السفلي مع أربع قطع للفوز
ROWS = 6        # number of rows (row 0 is the bottom row)
COLS = 7        # number of columns
CONNECT = 4     # discs in a row needed to win

# Cell values: 0 = empty, 1 or 2 = the player who owns the disc
# [EN] Cell ownership markers stored inside State.board.
# [AR] قيم تمثل محتوى كل خانة في اللوحة: صفر للفراغ وواحد أو اثنان لصاحب القرص
EMPTY = 0
PLAYER_1, PLAYER_2 = 1, 2

# Columns sorted from the center to the edges: (3, 2, 4, 1, 5, 0, 6) on a 7-column board.
# Center columns belong to more winning lines, so trying them first helps Alpha-Beta prune.
# [EN] Pre-sorted column indices radiating outward from center col 3 for better pruning.
# [AR] ترتيب الأعمدة من المنتصف نحو الأطراف لأن العمود الأوسط يشارك في أكبر عدد من خطوط الفوز
COLUMN_ORDER = tuple(sorted(range(COLS), key=lambda c: abs(c - (COLS - 1) / 2)))

# The 4 directions a winning line can go: right, up, up-right, up-left.
# [EN] Unit step vectors (dr, dc) covering horizontal, vertical, and both diagonal axes.
# [AR] المتجهات الأربعة الممثلة لاتجاهات الفوز: أفقي ورأسي وقطري لأعلى يميناً وقطري لأعلى يساراً
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


# [EN] Enumerate every valid 4-cell winning line on the board once at import time.
# [AR] حساب جميع النوافذ الرباعية الصالحة للفوز مرة واحدة عند بدء البرنامج لتسريع دالة التقييم
def _all_windows():
    """Return every line of CONNECT cells that fits on the board, as tuples of (row, col)."""
    windows = []
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in DIRECTIONS:
                # [EN] Compute the 4th cell coordinate and keep the window only if it stays in bounds.
                # [AR] حساب إحداثيات الخانة الرابعة وإضافة النافذة فقط إذا بقيت بالكامل داخل حدود اللوحة
                end_r, end_c = r + (CONNECT - 1) * dr, c + (CONNECT - 1) * dc
                if 0 <= end_r < ROWS and 0 <= end_c < COLS:
                    windows.append(tuple((r + i * dr, c + i * dc) for i in range(CONNECT)))
    return tuple(windows)


# Computed once: 69 windows on a 6x7 board (24 horizontal, 21 vertical, 24 diagonal).
# [EN] Cached immutable tuple of all 69 four-cell windows used by ai/evaluation.py.
# [AR] تخزين جميع النوافذ التسع والستين في هيكل ثابت لاستخدامها مباشرة في دالة التقييم الموضعية
WINDOWS = _all_windows()
