"""Shared constants for the whole project. Import them, never hard-code these values."""

ROWS = 6        # number of rows (row 0 is the bottom row)
COLS = 7        # number of columns
CONNECT = 4     # discs in a row needed to win

# Cell values: 0 = empty, 1 or 2 = the player who owns the disc
EMPTY = 0
PLAYER_1, PLAYER_2 = 1, 2

# Columns sorted from the center to the edges: (3, 2, 4, 1, 5, 0, 6) on a 7-column board.
# Center columns belong to more winning lines, so trying them first helps Alpha-Beta prune.
COLUMN_ORDER = tuple(sorted(range(COLS), key=lambda c: abs(c - (COLS - 1) / 2)))

# The 4 directions a winning line can go: right, up, up-right, up-left.
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


def _all_windows():
    """Return every line of CONNECT cells that fits on the board, as tuples of (row, col)."""
    windows = []
    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in DIRECTIONS:
                end_r, end_c = r + (CONNECT - 1) * dr, c + (CONNECT - 1) * dc
                if 0 <= end_r < ROWS and 0 <= end_c < COLS:
                    windows.append(tuple((r + i * dr, c + i * dc) for i in range(CONNECT)))
    return tuple(windows)


# Computed once: 69 windows on a 6x7 board (24 horizontal, 21 vertical, 24 diagonal).
WINDOWS = _all_windows()
