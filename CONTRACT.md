# CONTRACT: Shared names for the whole project

Everyone must follow these names exactly.
Do not change anything here without telling the whole team.

Read these two files first (they are the source of truth):
- `game/game_interface.py`  -> class `Game` and its 6 methods
- `game/state.py`           -> class `State` and its fields

## 1. Game basics

- Board: 6x7 cells (6 rows, 7 columns). Row `0` is the **bottom row**. Gravity drops a disc to the lowest empty cell in the chosen column.
- Constants live in `game/constants.py`: `ROWS = 6`, `COLS = 7`, `CONNECT = 4`, `EMPTY = 0`, `PLAYER_1 = 1`, `PLAYER_2 = 2`, `COLUMN_ORDER = (3, 2, 4, 1, 5, 0, 6)`, `DIRECTIONS`, and `WINDOWS` (all 69 lines of 4 cells). Import them, never hard-code 6, 7, 4 or 0.
- Players: `1` and `2`. Player 1 starts.
- Win: 4 of your discs in a row horizontally, vertically, or on either diagonal.
- Draw: the board is full (42 discs played) and nobody has won.

## 2. Action (one column)

```python
col   # int from 0 to 6 (0-based internally; displayed to humans as 1 to 7)
```

A column is legal if its top cell (`ROWS - 1`) is empty.

## 3. State fields (game/state.py)

```python
board          # ROWS x COLS tuple of tuples: 0 = empty, 1 or 2 = owner. board[0] is the bottom row
player         # 1 or 2, the player whose turn it is
last_move      # (row, col) of the last disc, or None at the start
winner         # 0 = nobody yet, 1 or 2 = the winner
winning_cells  # (row, col) cells of the winning line(s), () if nobody has won (for highlighting)
moves_played   # number of discs on the board (the board is full when == ROWS * COLS)
```

## 4. Game interface (game/game_interface.py)

```python
initial_state()
player(state)            # 1 or 2
actions(state)           # legal columns, in COLUMN_ORDER (center first)
result(state, action)    # returns a NEW State; raises ValueError for illegal action
is_terminal(state)       # winner != 0 or board full
utility(state, player)   # +1 if player won, -1 if player lost, 0 for draw or unfinished
```

Implementation class: `ConnectFour(Game)` in `game/connect_four.py`.

## 5. Golden rules

1. `ai/minimax.py` and `controller/game_loop.py` talk to the game ONLY through the 6 methods above.
   Only `game/`, `ui/cli.py`, `ui/gui.py`, and `ai/evaluation.py` (read-only positional heuristic exception) may read `State` fields.
   The UI may read the State only to draw the board and to announce the winner (`board`, `player`, `last_move`, `winner`, `winning_cells`).
2. Never assume turns alternate. Always ask `game.player(state)`.
3. `State` is immutable. `result()` returns a NEW state.

## 6. Names between modules

| Module | Names |
|---|---|
| `players/base_player.py` | `class BasePlayer` with `choose_action(self, game, state)` -> Action |
| `players/human_player.py` | `class HumanPlayer(BasePlayer)`: `HumanPlayer(ui)`, reads the move with `ui.get_move(state, legal_actions)` |
| `players/ai_player.py` | `class AIPlayer(BasePlayer)`: `AIPlayer(difficulty="medium")`, stores `last_stats` |
| `ai/minimax.py` | `WIN_SCORE`, `terminal_value`, `minimax_value`, `order_actions`, `alphabeta_value`, `minimax_decision(game, state, depth, evaluate, prune=True, order=True, stats=None)` -> best Action |
| `ai/evaluation.py` | `evaluate(game, state, player)` -> number (higher = better for `player`, strictly between `-WIN_SCORE` and `+WIN_SCORE`) |
| `ai/difficulty.py` | `DIFFICULTY_LEVELS = {"easy": {"depth": 2, "random_chance": 0.3}, "medium": {"depth": 4, "random_chance": 0.0}, "hard": {"depth": 6, "random_chance": 0.0}}` |
| `controller/game_loop.py` | `class GameRestart(Exception)`, `describe_move`, `play_game(game, player1, player2, ui)` |
| `ui/cli.py`, `ui/gui.py` | `show_state(state)`, `get_move(state, legal_actions)`, `show_message(text)`, `show_winner(state)` |
| `tests/mock_nim.py` | `class NimGame(Game)`: a simple mock game for testing AI independently |
| `main.py` | menu for interface, mode and difficulty, then `play_game(game, player1, player2, ui)` |

## 7. Code style

- Code, comments and docstrings in English.
- Files, functions, variables: `snake_case`. Classes: `PascalCase`. Constants: `UPPER_CASE`.
- Every function has a short docstring.
- Everyone must understand and be able to explain their code and their teammates' code.

## 8. Git rules

- Never commit directly to `main`. One branch per task: `feature/<task-name>`.
- Only edit your own task files.
- Need a change in the contract or in `State`/`Game`? Tell the group first.
