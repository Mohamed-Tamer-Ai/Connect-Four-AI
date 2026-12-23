from players.base_player import BasePlayer


class HumanPlayer(BasePlayer):
    """Represent a human player. The move is read through the UI."""

    def __init__(self, ui):
        """Store the UI used to ask the human for a move."""
        self.ui = ui

    def choose_action(self, game, state):
        """Ask the UI for a move among the legal actions."""
        legal_actions = game.actions(state)

        if not legal_actions:
            raise ValueError("No legal actions available.")

        return self.ui.get_move(state, legal_actions)
