from abc import ABC, abstractmethod


class Game(ABC):
    """Interface between a game and the AI. The AI talks to the game only through these methods."""

    @abstractmethod
    def initial_state(self):
        """Return the starting state of the game."""

    @abstractmethod
    def player(self, state):
        """Return the player whose turn it is in this state (1 or 2)."""

    @abstractmethod
    def actions(self, state):
        """Return a list of all legal actions in this state."""

    @abstractmethod
    def result(self, state, action):
        """Return the NEW state after applying the action (the old state is not changed)."""

    @abstractmethod
    def is_terminal(self, state):
        """Return True if the game is over in this state."""

    @abstractmethod
    def utility(self, state, player):
        """Return the final value of the state for `player` (+1 win, -1 loss, 0 draw or not finished)."""
