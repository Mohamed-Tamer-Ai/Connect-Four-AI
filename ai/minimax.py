"""Minimax with Alpha-Beta pruning and move ordering.

Uses ONLY the 6 Game methods (see CONTRACT.md), so the same code also plays Nim (tests/mock_nim.py).

Score convention:
- A finished game is worth game.utility(state, my_player) * (WIN_SCORE + depth).
  `depth` is the depth still left, so a win found earlier (more depth left) scores higher:
  the AI prefers faster wins and slower losses.
- At the depth limit the heuristic `evaluate(game, state, my_player)` is used. It always stays
  strictly between -WIN_SCORE and +WIN_SCORE, so a real win is always better than any heuristic.
"""

WIN_SCORE = 1_000_000


def _count_node(stats):
    """Add one visited node to `stats` (if the caller wants statistics)."""
    if stats is not None:
        stats["nodes"] += 1


def terminal_value(game, state, depth, my_player):
    """Value of a finished game for `my_player`: faster wins score higher, slower losses score higher."""
    return game.utility(state, my_player) * (WIN_SCORE + depth)


def minimax_value(game, state, depth, my_player, evaluate, stats=None):
    """Plain depth-limited minimax value of `state` for `my_player` (no pruning, used for comparison)."""
    _count_node(stats)
    if game.is_terminal(state):
        return terminal_value(game, state, depth, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    values = [
        minimax_value(game, game.result(state, action), depth - 1, my_player, evaluate, stats)
        for action in game.actions(state)
    ]
    # Ask the game whose turn it is instead of alternating a boolean (see CONTRACT.md).
    if game.player(state) == my_player:
        return max(values)
    return min(values)


def _ordered_children(game, state, my_player, order=True):
    """Return [(action, child_state), ...], the most promising first if `order` is True.

    Promising = best immediate utility for the player who moves in `state`, so a move that wins
    right now comes first. Python's sort is stable: the other moves keep the center-first order
    of game.actions(). Each child is built once and reused by the search.
    """
    children = [(action, game.result(state, action)) for action in game.actions(state)]
    if order:
        maximizing = game.player(state) == my_player
        children.sort(key=lambda pair: game.utility(pair[1], my_player), reverse=maximizing)
    return children


def order_actions(game, state, actions, my_player):
    """Sort `actions` so the most promising ones are tried first (winning moves, then center first).

    The order never changes the minimax value, it only lets Alpha-Beta prune earlier.
    """
    maximizing = game.player(state) == my_player

    def score(action):
        return game.utility(game.result(state, action), my_player)

    return sorted(actions, key=score, reverse=maximizing)


def alphabeta_value(game, state, depth, alpha, beta, my_player, evaluate, order=True, stats=None):
    """Same value as minimax_value, but skips branches that cannot change the result.

    alpha: best value MAX can already guarantee on the current path.
    beta:  best value MIN can already guarantee on the current path.
    """
    _count_node(stats)
    if game.is_terminal(state):
        return terminal_value(game, state, depth, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    children = _ordered_children(game, state, my_player, order)

    if game.player(state) == my_player:  # MAX node
        value = float("-inf")
        for _, child in children:
            value = max(value, alphabeta_value(game, child, depth - 1, alpha, beta,
                                               my_player, evaluate, order, stats))
            alpha = max(alpha, value)
            if value >= beta:  # MIN above already has something better: it will never come here
                break
        return value

    value = float("inf")  # MIN node
    for _, child in children:
        value = min(value, alphabeta_value(game, child, depth - 1, alpha, beta,
                                           my_player, evaluate, order, stats))
        beta = min(beta, value)
        if value <= alpha:  # MAX above already has something better: it will never come here
            break
    return value


def minimax_decision(game, state, depth, evaluate, prune=True, order=True, stats=None):
    """Return the best action for the player whose turn it is in `state`.

    prune=True uses Alpha-Beta, prune=False uses plain minimax (for comparison).
    order=True tries the most promising actions first.
    stats: optional dict {"nodes": 0}; the number of visited nodes is added to it.
    """
    my_player = game.player(state)
    _count_node(stats)

    best_action = None
    best_value = float("-inf")
    for action, child in _ordered_children(game, state, my_player, order):
        if prune:
            value = alphabeta_value(game, child, depth - 1, best_value, float("inf"),
                                    my_player, evaluate, order, stats)
        else:
            value = minimax_value(game, child, depth - 1, my_player, evaluate, stats)
        if value > best_value:  # strict: on a tie keep the earlier (more central) move
            best_value, best_action = value, action
    return best_action
