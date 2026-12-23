class BasePlayer:
    """Base class for all players."""

    def choose_action(self, game, state):
        """Choose an action from the available legal actions."""
        raise NotImplementedError
