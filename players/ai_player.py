import random
import time

from players.base_player import BasePlayer
from ai.minimax import minimax_decision
from ai.evaluation import evaluate
from ai.difficulty import DIFFICULTY_LEVELS


class AIPlayer(BasePlayer):
    """Represent an AI player using the Minimax algorithm with Alpha-Beta pruning."""

    def __init__(self, difficulty="medium"):
        """Initialize the AI player with a difficulty level."""

        if difficulty not in DIFFICULTY_LEVELS:
            raise ValueError("Invalid difficulty level.")

        self.difficulty = difficulty
        self.last_stats = None   # {"nodes": ..., "time": ..., "random": ...} of the last move, for the UI

    def choose_action(self, game, state):
        """Choose an action using Minimax, or a random legal one with the level's random_chance."""

        settings = DIFFICULTY_LEVELS[self.difficulty]
        start = time.perf_counter()

        if random.random() < settings.get("random_chance", 0.0):
            action = random.choice(game.actions(state))
            self.last_stats = {"nodes": 0, "time": time.perf_counter() - start, "random": True}
            return action

        stats = {"nodes": 0}
        action = minimax_decision(
            game,
            state,
            settings["depth"],
            evaluate,
            stats=stats
        )
        self.last_stats = {"nodes": stats["nodes"], "time": time.perf_counter() - start, "random": False}
        return action
