"""Command-line interface for Connect Four."""

# ==============================================================================
# [EN] Module: ui/cli.py — Terminal text interface sharing the same protocol as GUI
# [AR] الملف: واجهة الطرفية النصية التي تشترك في نفس دوال التواصل مع الواجهة الرسومية
# ==============================================================================

from game.constants import COLS, EMPTY, ROWS

# [EN] Display symbols mapped to cell values: empty '.', Player 1 'X', Player 2 'O'.
# [AR] الرموز النصية المعروضة داخل كل خانة في اللوحة: نقطة للفارغ ورمزان مختلفان للاعبين
SYMBOLS = {EMPTY: ".", 1: "X", 2: "O"}


# [EN] Format a single cell: '*X*' for winning line, '[X]' for last move, ' X ' normal.
# [AR] تنسيق خانة واحدة لتمييز خانات الفوز بنجوم وآخر قرص بأقواس مربعة
def format_cell(state, r, c):
    """Return one cell as 3 characters: ' X ' normal, '[X]' last move, '*X*' winning line."""
    symbol = SYMBOLS[state.board[r][c]]
    if (r, c) in state.winning_cells:
        return f"*{symbol}*"
    if state.last_move == (r, c):
        return f"[{symbol}]"
    return f" {symbol} "


# [EN] Render board with 1-based column header on top and row 0 printed at the bottom.
# [AR] رسم اللوحة كنص منظم مع أرقام الأعمدة في الأعلى وطباعة الصف السفلي في أسفل الشاشة
def format_board(state):
    """Return the board as a printable string. Row 0 (the bottom row) is printed last."""
    lines = ["  " + "".join(f" {c + 1} " for c in range(COLS))]
    # [EN] Iterate rows in reverse (5 down to 0) so gravity matches screen layout.
    # [AR] طباعة الصفوف من الأعلى للأسفل حتى يتطابق عرض اللوحة مع سقوط الأقراص بالجاذبية
    for r in reversed(range(ROWS)):
        lines.append(" |" + "".join(format_cell(state, r, c) for c in range(COLS)) + "|")
    lines.append(" +" + "-" * (3 * COLS) + "+")
    return "\n".join(lines)


# [EN] Print current board and announce which player moves next.
# [AR] طباعة اللوحة الحالية وإعلام اللاعبين بمن عليه الدور الآن
def show_state(state):
    """Print the board and whose turn it is."""
    print()
    print(format_board(state))
    print(f"\nPlayer {state.player} ({SYMBOLS[state.player]}) to move")


# [EN] Print a single status or AI stats message line.
# [AR] طباعة رسالة توضيحية أو إحصائيات حركة الذكاء الاصطناعي
def show_message(text):
    """Print a message to the user."""
    print(text)


# [EN] Print final board highlighting winning cells and announce winner or draw.
# [AR] طباعة اللوحة النهائية مع تمييز خط الفوز وإعلان الفائز أو التعادل
def show_winner(state):
    """Print the final board and announce the result."""
    print()
    print(format_board(state))
    if state.winner == EMPTY:
        print("\nGame over: it's a draw!")
    else:
        print(f"\nGame over: Player {state.winner} ({SYMBOLS[state.winner]}) wins!")


# [EN] Convert 1-based user text ('1'..'7') to 0-based column index (0..6), else None.
# [AR] تحويل رقم العمود الذي أدخله المستخدم إلى الفهرس الداخلي الذي يبدأ من الصفر
def parse_action(text):
    """Turn text like '4' into column 3 (0-based), or return None if it is not a number."""
    try:
        return int(text) - 1
    except ValueError:
        return None


# [EN] Print CLI move instructions, cell markers, and quit key.
# [AR] طباعة شرح طريقة اختيار العمود ومعنى الرموز وأمر الخروج
def show_help():
    """Explain how to enter a move."""
    print(f"1-{COLS} : drop a disc in that column")
    print("[X]  : the last disc played,  *X* : the winning line")
    print("q    : quit")


# [EN] Input validation loop: keeps asking until a non-full legal column is entered.
# [AR] حلقة التحقق من الإدخال: تعيد سؤال المستخدم حتى يختار عموداً صحيحاً وغير ممتلئ
def get_move(state, legal_actions):
    """Ask the current player until a legal column is entered. Returns the column (0-based)."""
    while True:
        prompt = f"Player {state.player} ({SYMBOLS[state.player]}), choose a column 1-{COLS} (help/q): "
        text = input(prompt).strip().lower()
        if text == "q":
            raise SystemExit("Game ended.")
        if text == "help":
            show_help()
            continue

        action = parse_action(text)
        # [EN] Provide specific error messages for non-numeric, out-of-range, or full columns.
        # [AR] عرض رسالة خطأ واضحة حسب السبب: إدخال غير رقمي أو خارج النطاق أو عمود ممتلئ
        if action is None:
            print(f"Invalid input. Type a column number from 1 to {COLS}.")
        elif not 0 <= action < COLS:
            print(f"Out of range. Columns go from 1 to {COLS}.")
        elif action not in legal_actions:
            print("That column is full. Choose another one.")
        else:
            return action


# [EN] Standalone demo allowing ui/cli.py to be tested directly without main.py.
# [AR] عرض تجريبي مستقل لاختبار الواجهة النصية وحدها دون تشغيل المشروع بالكامل
if __name__ == "__main__":
    # Standalone demo with a sample state, so the UI can be tested on its own.
    from game.state import State

    demo = State(
        board=(
            (1, 2, 1, 2, 0, 0, 0),
            (0, 0, 2, 1, 0, 0, 0),
            (0, 0, 0, 1, 0, 0, 0),
            (0, 0, 0, 0, 0, 0, 0),
            (0, 0, 0, 0, 0, 0, 0),
            (0, 0, 0, 0, 0, 0, 0),
        ),
        player=2,
        last_move=(2, 3),
        winner=0,
        winning_cells=(),
        moves_played=7,
    )
    show_state(demo)
    print("You entered column index:", get_move(demo, [3, 2, 4, 1, 5, 0, 6]))
