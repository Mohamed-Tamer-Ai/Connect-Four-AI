# ==============================================================================
# [EN] Module: game/connect_four.py — ConnectFour rules implementing the Game contract
# [AR] الملف: التطبيق الفعلي لقواعد لعبة الأربعة المتتالية وفق عقد اللعبة المجرد
# ==============================================================================

# connect four rules
from game.game_interface import Game
from game.state import State
from game.constants import COLS, CONNECT, DIRECTIONS, EMPTY, PLAYER_1, PLAYER_2, ROWS


# [EN] Concrete game engine enforcing gravity, center-first legality, and 4-axis win checks.
# [AR] محرك قواعد اللعبة المسؤول عن الجاذبية وترتيب الأعمدة وكشف الفوز في الاتجاهات الأربعة
class ConnectFour(Game):
    # constructor
    # [EN] Store board size and precompute center-first column order for this grid size.
    # [AR] حفظ أبعاد اللوحة وحساب ترتيب الأعمدة من المنتصف للأطراف بما يناسب حجم الرقعة
    def __init__(self, rows=ROWS, cols=COLS):
        """Store the board size and the center-first column order."""
        self.rows = rows
        self.cols = cols
        # Same rule as COLUMN_ORDER in constants.py, but for this board size.
        self.column_order = tuple(sorted(range(cols), key=lambda c: abs(c - (cols - 1) / 2)))

    # contract method
    # [EN] Build an empty rows x cols nested tuple board with Player 1 moving first.
    # [AR] إنشاء لوحة فارغة بالكامل وبدء الدور عند اللاعب الأول مع تصفير العدادات
    def initial_state(self):
        """Return the empty board, player 1 to move."""
        board = tuple(tuple(EMPTY for _ in range(self.cols)) for _ in range(self.rows))
        return State(board=board, player=PLAYER_1, last_move=None,
                     winner=EMPTY, winning_cells=(), moves_played=0)

    # contract method
    # [EN] Return the player ID (1 or 2) whose turn it is right now.
    # [AR] إرجاع رقم اللاعب صاحب الدور الحالي دون افتراض التناوب في الخارج
    def player(self, state):
        """Return the player whose turn it is (1 or 2)."""
        return state.player

    # contract method
    # [EN] Return legal columns (where the top cell is empty), ordered center-first.
    # [AR] إرجاع الأعمدة القانونية التي ما زال صفها العلوي فارغاً مرتبة من المنتصف إلى الأطراف
    def actions(self, state):
        """Return the legal columns (top cell empty), center first. No actions once the game is over."""
        if self.is_terminal(state):
            return []
        top = self.rows - 1
        return [c for c in self.column_order if state.board[top][c] == EMPTY]

    # internal method
    # [EN] Switch player 1 <-> player 2 using arithmetic (1 + 2 - player).
    # [AR] دالة داخلية لإرجاع رقم اللاعب الخصم باستخدام معادلة حسابية بسيطة
    @staticmethod
    def _opponent(player):
        """Return the other player."""
        return PLAYER_1 + PLAYER_2 - player

    # internal method
    # [EN] Simulate gravity: scan upward from row 0 and return the lowest empty cell in col.
    # [AR] محاكاة الجاذبية عبر البحث من الصف السفلي للأعلى لإرجاع أدنى صف فارغ داخل العمود
    def _drop_row(self, board, col):
        """Return the lowest empty row in `col` (gravity), or None if the column is full."""
        for r in range(self.rows):
            if board[r][col] == EMPTY:
                return r
        return None

    # internal method
    # [EN] Pure helper: return a brand-new immutable board with cell (r, c) updated.
    # [AR] دالة نقية تحافظ على ثبات الحالة بإنشاء نسخة جديدة من اللوحة بعد وضع القرص الجديد
    @staticmethod
    def _set(board, r, c, value):
        """Return a NEW board with cell (r, c) set to `value`."""
        return tuple(
            tuple(value if (i == r and j == c) else cell for j, cell in enumerate(row))
            for i, row in enumerate(board))

    # internal method
    # [EN] Bounds check ensuring coordinates (r, c) stay inside the board grid.
    # [AR] فحص حدود الرقعة للتأكد من أن الصف والعمود يقعان داخل اللوحة
    def _inside(self, r, c):
        """Return True if (r, c) is on the board."""
        return 0 <= r < self.rows and 0 <= c < self.cols

    # internal method
    # [EN] Scan only the 4 axes passing through the latest disc (row, col) to detect 4+ in a row.
    # [AR] فحص الاتجاهات الأربعة المارة بآخر قرص فقط بدلاً من مسح اللوحة كلها لاكتشاف خط الفوز
    def _find_win(self, board, row, col, player):
        """Return the cells of every winning line through (row, col), or () if there is none.

        Only lines through the last disc can be new, so we do not scan the whole board.
        """
        winning = []
        for dr, dc in DIRECTIONS:
            line = [(row, col)]
            # [EN] Walk forward (+1) and backward (-1) along the axis collecting matching discs.
            # [AR] السير للأمام ثم للخلف على نفس المحور لجمع جميع الأقراص المتصلة لنفس اللاعب
            for sign in (1, -1):                       # walk forward, then backward
                r, c = row + sign * dr, col + sign * dc
                while self._inside(r, c) and board[r][c] == player:
                    line.append((r, c))
                    r, c = r + sign * dr, c + sign * dc
            # [EN] If 4 or more connected discs exist, record every cell (handles 5-in-a-row too).
            # [AR] إذا بلغ طول الخط أربعة أقراص أو أكثر نضيف جميع خاناته لتمييزها عند الفوز
            if len(line) >= CONNECT:
                winning.extend(cell for cell in line if cell not in winning)
        return tuple(sorted(winning))

    # contract method
    # [EN] Transition model: validate move, drop disc via gravity, check win, return new State.
    # [AR] نموذج الانتقال: التحقق من العمود وإسقاط القرص وفحص الفوز وإرجاع حالة جديدة بالكامل
    def result(self, state, action):
        """Return a NEW state after dropping a disc in column `action`. The old state is not changed."""
        # [EN] Reject moves after game over, out-of-range columns, or full columns.
        # [AR] رفض أي حركة بعد نهاية المباراة أو خارج حدود الأعمدة أو في عمود ممتلئ
        if self.is_terminal(state):
            raise ValueError("The game is already over.")
        if not isinstance(action, int) or not 0 <= action < self.cols:
            raise ValueError(f"Illegal action {action!r}: column out of range")
        row = self._drop_row(state.board, action)
        if row is None:
            raise ValueError(f"Illegal action {action}: column is full")

        # [EN] Place disc into a fresh board copy and inspect lines through (row, action).
        # [AR] وضع القرص في نسخة جديدة من اللوحة ثم فحص ما إذا كان قد صنع خط فوز جديداً
        board = self._set(state.board, row, action, state.player)
        winning_cells = self._find_win(board, row, action, state.player)
        # [EN] Build and return the immutable successor State (win takes priority over full-board draw).
        # [AR] إنشاء وإرجاع الحالة الجديدة الثابتة؛ الفوز له الأولوية حتى لو حدث في آخر خانة باللوحة
        return State(
            board=board,
            player=self._opponent(state.player),
            last_move=(row, action),
            winner=state.player if winning_cells else EMPTY,
            winning_cells=winning_cells,
            moves_played=state.moves_played + 1,
        )

    # contract method
    # [EN] Terminal test: game ends when someone has won OR all 42 cells are filled.
    # [AR] تنتهي اللعبة إذا وُجد فائز أو إذا امتلأت جميع خانات اللوحة بالكامل
    def is_terminal(self, state):
        """Return True when somebody has won or the board is full."""
        return state.winner != EMPTY or state.moves_played == self.rows * self.cols

    # contract method
    # [EN] Zero-sum payoff: +1 win, -1 loss, 0 draw or unfinished.
    # [AR] دالة المنفعة الصفرية: تعيد موجب واحد للفوز وسالب واحد للخسارة وصفر للتعادل أو استمرار اللعب
    def utility(self, state, player):
        """Return +1 if `player` won, -1 if `player` lost, 0 for a draw or an unfinished game."""
        if state.winner == EMPTY:
            return 0
        return 1 if state.winner == player else -1
