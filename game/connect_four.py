# connect four rules
from game.game_interface import Game
from game.state import State
from game.constants import COLS, CONNECT, DIRECTIONS, EMPTY, PLAYER_1, PLAYER_2, ROWS


class ConnectFour(Game):
    # constructor
    def __init__(self, rows=ROWS, cols=COLS):
        """Store the board size and the center-first column order."""
        self.rows = rows
        self.cols = cols
        # Same rule as COLUMN_ORDER in constants.py, but for this board size.
        self.column_order = tuple(sorted(range(cols), key=lambda c: abs(c - (cols - 1) / 2)))

    # contract method
    def initial_state(self):
        """Return the empty board, player 1 to move."""
        board = tuple(tuple(EMPTY for _ in range(self.cols)) for _ in range(self.rows))
        return State(board=board, player=PLAYER_1, last_move=None,
                     winner=EMPTY, winning_cells=(), moves_played=0)

    # contract method
    def player(self, state):
        """Return the player whose turn it is (1 or 2)."""
        return state.player

    # contract method
    def actions(self, state):
        """Return the legal columns (top cell empty), center first. No actions once the game is over."""
        if self.is_terminal(state):
            return []
        top = self.rows - 1
        return [c for c in self.column_order if state.board[top][c] == EMPTY]

    # internal method
    @staticmethod
    def _opponent(player):
        """Return the other player."""
        return PLAYER_1 + PLAYER_2 - player

    # internal method
    def _drop_row(self, board, col):
        """Return the lowest empty row in `col` (gravity), or None if the column is full."""
        for r in range(self.rows):
            if board[r][col] == EMPTY:
                return r
        return None

    # internal method
    @staticmethod
    def _set(board, r, c, value):
        """Return a NEW board with cell (r, c) set to `value`."""
        return tuple(
            tuple(value if (i == r and j == c) else cell for j, cell in enumerate(row))
            for i, row in enumerate(board))

    # internal method
    def _inside(self, r, c):
        """Return True if (r, c) is on the board."""
        return 0 <= r < self.rows and 0 <= c < self.cols

    # internal method
    def _find_win(self, board, row, col, player):
        """Return the cells of every winning line through (row, col), or () if there is none.

        Only lines through the last disc can be new, so we do not scan the whole board.
        """
        winning = []
        for dr, dc in DIRECTIONS:
            line = [(row, col)]
            for sign in (1, -1):                       # walk forward, then backward
                r, c = row + sign * dr, col + sign * dc
                while self._inside(r, c) and board[r][c] == player:
                    line.append((r, c))
                    r, c = r + sign * dr, c + sign * dc
            if len(line) >= CONNECT:
                winning.extend(cell for cell in line if cell not in winning)
        return tuple(sorted(winning))

    # contract method
    def result(self, state, action):
        """Return a NEW state after dropping a disc in column `action`. The old state is not changed."""
        if self.is_terminal(state):
            raise ValueError("The game is already over.")
        if not isinstance(action, int) or not 0 <= action < self.cols:
            raise ValueError(f"Illegal action {action!r}: column out of range")
        row = self._drop_row(state.board, action)
        if row is None:
            raise ValueError(f"Illegal action {action}: column is full")

        board = self._set(state.board, row, action, state.player)
        winning_cells = self._find_win(board, row, action, state.player)
        return State(
            board=board,
            player=self._opponent(state.player),
            last_move=(row, action),
            winner=state.player if winning_cells else EMPTY,
            winning_cells=winning_cells,
            moves_played=state.moves_played + 1,
        )

    # contract method
    def is_terminal(self, state):
        """Return True when somebody has won or the board is full."""
        return state.winner != EMPTY or state.moves_played == self.rows * self.cols

    # contract method
    def utility(self, state, player):
        """Return +1 if `player` won, -1 if `player` lost, 0 for a draw or an unfinished game."""
        if state.winner == EMPTY:
            return 0
        return 1 if state.winner == player else -1
