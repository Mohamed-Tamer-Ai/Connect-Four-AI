from dataclasses import dataclass


@dataclass(frozen=True)
class State:
    """Game state (immutable). Data only, no logic."""
    board: tuple          # ROWS x COLS tuple of tuples: 0 = empty, 1 or 2 = owner. board[0] is the bottom row
    player: int           # 1 or 2, the player whose turn it is
    last_move: tuple      # (row, col) of the last disc, or None at the start
    winner: int           # 0 = nobody yet, 1 or 2 = the winner
    winning_cells: tuple  # (row, col) cells of the winning line(s), () if nobody has won (for highlighting)
    moves_played: int     # number of discs on the board (the board is full when == ROWS * COLS)
