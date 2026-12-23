"""Command-line interface for Connect Four."""

from game.constants import COLS, EMPTY, ROWS

SYMBOLS = {EMPTY: ".", 1: "X", 2: "O"}


def format_cell(state, r, c):
    """Return one cell as 3 characters: ' X ' normal, '[X]' last move, '*X*' winning line."""
    symbol = SYMBOLS[state.board[r][c]]
    if (r, c) in state.winning_cells:
        return f"*{symbol}*"
    if state.last_move == (r, c):
        return f"[{symbol}]"
    return f" {symbol} "


def format_board(state):
    """Return the board as a printable string. Row 0 (the bottom row) is printed last."""
    lines = ["  " + "".join(f" {c + 1} " for c in range(COLS))]
    for r in reversed(range(ROWS)):
        lines.append(" |" + "".join(format_cell(state, r, c) for c in range(COLS)) + "|")
    lines.append(" +" + "-" * (3 * COLS) + "+")
    return "\n".join(lines)


def show_state(state):
    """Print the board and whose turn it is."""
    print()
    print(format_board(state))
    print(f"\nPlayer {state.player} ({SYMBOLS[state.player]}) to move")


def show_message(text):
    """Print a message to the user."""
    print(text)


def show_winner(state):
    """Print the final board and announce the result."""
    print()
    print(format_board(state))
    if state.winner == EMPTY:
        print("\nGame over: it's a draw!")
    else:
        print(f"\nGame over: Player {state.winner} ({SYMBOLS[state.winner]}) wins!")


def parse_action(text):
    """Turn text like '4' into column 3 (0-based), or return None if it is not a number."""
    try:
        return int(text) - 1
    except ValueError:
        return None


def show_help():
    """Explain how to enter a move."""
    print(f"1-{COLS} : drop a disc in that column")
    print("[X]  : the last disc played,  *X* : the winning line")
    print("q    : quit")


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
        if action is None:
            print(f"Invalid input. Type a column number from 1 to {COLS}.")
        elif not 0 <= action < COLS:
            print(f"Out of range. Columns go from 1 to {COLS}.")
        elif action not in legal_actions:
            print("That column is full. Choose another one.")
        else:
            return action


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
