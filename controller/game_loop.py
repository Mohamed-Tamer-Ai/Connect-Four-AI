"""Game loop: runs one full game between two players, talking to the user only through the UI."""


class GameRestart(Exception):
    """Raised by a UI when the user asks for a new game in the middle of a game."""


def describe_move(player_number, action, player):
    """Return the text shown after a move, with the AI statistics if the player has them."""
    text = f"Player {player_number} drops a disc in column {action + 1}"
    stats = getattr(player, "last_stats", None)   # only AI players have statistics
    if stats is not None:
        if stats["random"]:
            text += " (random move)"
        else:
            text += f"  |  Nodes: {stats['nodes']:,}  Time: {stats['time']:.2f}s"
    return text


def play_game(game, player1, player2, ui):
    """Play one game and return the final state.

    player1, player2: objects with choose_action(game, state).
    ui: a module or object with show_state, show_message and show_winner.
    """
    players = {1: player1, 2: player2}
    state = game.initial_state()
    ui.show_state(state)

    while not game.is_terminal(state):
        # Never assume turns alternate: always ask the game whose turn it is.
        current = game.player(state)
        action = players[current].choose_action(game, state)
        state = game.result(state, action)

        ui.show_message(describe_move(current, action, players[current]))
        if game.is_terminal(state):
            break
        ui.show_state(state)

    ui.show_winner(state)
    return state
