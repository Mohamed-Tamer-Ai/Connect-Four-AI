"""Minimax with Alpha-Beta pruning and move ordering.

Uses ONLY the 6 Game methods (see CONTRACT.md), so the same code also plays Nim (tests/mock_nim.py).

Score convention:
- A finished game is worth game.utility(state, my_player) * (WIN_SCORE + depth).
  `depth` is the depth still left, so a win found earlier (more depth left) scores higher:
  the AI prefers faster wins and slower losses.
- At the depth limit the heuristic `evaluate(game, state, my_player)` is used. It always stays
  strictly between -WIN_SCORE and +WIN_SCORE, so a real win is always better than any heuristic.
"""

# ==============================================================================
# [EN] Module: ai/minimax.py — Depth-limited Minimax, Alpha-Beta & faster-win scoring
# [AR] الملف: خوارزمية البحث التنافسي محددة العمق مع التقليم وترتيب الحركات وتفضيل الفوز الأسرع
# ==============================================================================

# [EN] Large terminal magnitude far above any heuristic score (~6,000 max in Connect Four).
# [AR] قيمة ضخمة لحالات الفوز والخسارة تفوق أي تقدير استدلالي لضمان أولوية الفوز الحقيقي دائماً
WIN_SCORE = 1_000_000


# [EN] Increment visited node counter if caller passed a stats dict (for GUI/benchmark).
# [AR] زيادة عداد العقد التي زارتها الخوارزمية إذا كان هناك قاموس لتجميع الإحصائيات
def _count_node(stats):
    """Add one visited node to `stats` (if the caller wants statistics)."""
    if stats is not None:
        stats["nodes"] += 1


# [EN] Faster wins keep larger remaining `depth`, so they score higher; slower losses score higher too.
# [AR] الفوز الأسرع يحتفظ بعمق متبقٍ أكبر فيحصل على درجة أعلى؛ وكذلك الخسارة الأبطأ تكون أقل ضرراً
def terminal_value(game, state, depth, my_player):
    """Value of a finished game for `my_player`: faster wins score higher, slower losses score higher."""
    return game.utility(state, my_player) * (WIN_SCORE + depth)


# [EN] Plain depth-limited Minimax without pruning (baseline for tests and speedup comparison).
# [AR] نسخة البحث التنافسي الصريحة بدون تقليم وتستخدم مرجعاً للتحقق من الدقة ومقارنة السرعة
def minimax_value(game, state, depth, my_player, evaluate, stats=None):
    """Plain depth-limited minimax value of `state` for `my_player` (no pruning, used for comparison)."""
    _count_node(stats)
    # [EN] Base cases: terminal state uses terminal_value(); depth 0 uses heuristic evaluate().
    # [AR] شروط التوقف: حالة نهائية تعيد قيمة الفوز أو الخسارة وعند بلوغ العمق الصفري نستخدم التقييم
    if game.is_terminal(state):
        return terminal_value(game, state, depth, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    values = [
        minimax_value(game, game.result(state, action), depth - 1, my_player, evaluate, stats)
        for action in game.actions(state)
    ]
    # Ask the game whose turn it is instead of alternating a boolean (see CONTRACT.md).
    # [EN] Dynamic MAX/MIN selection based on game.player(state).
    # [AR] تحديد عقدة التعظيم أو التقليل ديناميكياً بسؤال اللعبة عن صاحب الدور الفعلي
    if game.player(state) == my_player:
        return max(values)
    return min(values)


# [EN] Build (action, child) pairs once; stable sort puts immediate wins first, keeping center-first ties.
# [AR] بناء الحالات التالية مرة واحدة ثم ترتيبها لوضع الفوز الفوري أولاً مع الحفاظ على ترتيب الأعمدة الوسطى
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


# [EN] Public helper sorting actions by immediate utility (winning move first, then center-first).
# [AR] دالة مساعدة لترتيب الحركات بحيث تُختبر الحركات الفائزة ثم الوسطى أولاً لتسريع القطع
def order_actions(game, state, actions, my_player):
    """Sort `actions` so the most promising ones are tried first (winning moves, then center first).

    The order never changes the minimax value, it only lets Alpha-Beta prune earlier.
    """
    maximizing = game.player(state) == my_player

    def score(action):
        return game.utility(game.result(state, action), my_player)

    return sorted(actions, key=score, reverse=maximizing)


# [EN] Alpha-Beta pruning: returns exact same value as minimax_value while pruning dominated subtrees.
# [AR] تقليم ألفا وبيتا يعيد نفس القيمة الدقيقة للبحث الكامل لكنه يتخطى الفروع التي لن تغير القرار النهائي
def alphabeta_value(game, state, depth, alpha, beta, my_player, evaluate, order=True, stats=None):
    """Same value as minimax_value, but skips branches that cannot change the result.

    alpha: best value MAX can already guarantee on the current path.
    beta:  best value MIN can already guarantee on the current path.
    """
    _count_node(stats)
    # [EN] Base cases: finished game or depth limit reached.
    # [AR] شروط التوقف عند انتهاء اللعبة أو الوصول لحد العمق المسموح
    if game.is_terminal(state):
        return terminal_value(game, state, depth, my_player)
    if depth == 0:
        return evaluate(game, state, my_player)

    # [EN] Generate children once, optionally ordered (winning first, then center-first).
    # [AR] توليد الحالات التالية وترتيبها لتعزيز كفاءة القطع في البحث
    children = _ordered_children(game, state, my_player, order)

    # [EN] MAX node: maximize value and raise lower bound alpha; prune when value >= beta.
    # [AR] عقدة التعظيم: ترفع القيمة والحد الأدنى المضمون وتتوقف فوراً عند تجاوز حد الخصم الأعلى
    if game.player(state) == my_player:  # MAX node
        value = float("-inf")
        for _, child in children:
            value = max(value, alphabeta_value(game, child, depth - 1, alpha, beta,
                                               my_player, evaluate, order, stats))
            alpha = max(alpha, value)
            if value >= beta:  # MIN above already has something better: it will never come here
                break
        return value

    # [EN] MIN node: minimize value and lower upper bound beta; prune when value <= alpha.
    # [AR] عقدة التقليل: تخفض القيمة والحد الأعلى للخصم وتتوقف فوراً إذا أصبحت أقل من خيارنا المضمون
    value = float("inf")  # MIN node
    for _, child in children:
        value = min(value, alphabeta_value(game, child, depth - 1, alpha, beta,
                                           my_player, evaluate, order, stats))
        beta = min(beta, value)
        if value <= alpha:  # MAX above already has something better: it will never come here
            break
    return value


# [EN] Root search: evaluates each child and chooses the strictly best column (ties prefer center).
# [AR] دالة القرار الرئيسية: تقيم كل عمود متاح وتختار الأفضل مع تفضيل العمود الأقرب للمنتصف عند التعادل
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
        # [EN] Seed alpha with best_value so subsequent sibling subtrees prune earlier.
        # [AR] تمرير أفضل قيمة حالية كحد أدنى لتسريع تقليم بقية الأعمدة
        if prune:
            value = alphabeta_value(game, child, depth - 1, best_value, float("inf"),
                                    my_player, evaluate, order, stats)
        else:
            value = minimax_value(game, child, depth - 1, my_player, evaluate, stats)
        # [EN] Strict '>' preserves the earlier (more central) column when scores tie.
        # [AR] المقارنة الصريحة تبقي العمود الأقرب للمنتصف عند تساوي تقييم عمودين
        if value > best_value:  # strict: on a tie keep the earlier (more central) move
            best_value, best_action = value, action
    return best_action
