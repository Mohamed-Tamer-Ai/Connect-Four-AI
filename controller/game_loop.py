"""Game loop: runs one full game between two players, talking to the user only through the UI."""

# ==============================================================================
# [EN] Module: controller/game_loop.py — Controller orchestrating a single match
# [AR] الملف: وحدة التحكم التي تدير مباراة كاملة بين لاعبين وتتواصل عبر الواجهة فقط
# ==============================================================================


# [EN] Custom exception raised by GUI "New Game" button to abort back to the mode menu.
# [AR] استثناء مخصص ترفعه الواجهة عند طلب لعبة جديدة للعودة إلى القائمة الرئيسية
class GameRestart(Exception):
    """Raised by a UI when the user asks for a new game in the middle of a game."""


# [EN] Format move summary text (1-based column) plus AI node count and thinking time.
# [AR] تكوين نص وصف الحركة برقم العمود المفهوم للبشر مع إضافة إحصائيات الذكاء الاصطناعي إن وجدت
def describe_move(player_number, action, player):
    """Return the text shown after a move, with the AI statistics if the player has them."""
    text = f"Player {player_number} drops a disc in column {action + 1}"
    # [EN] Only AIPlayer carries last_stats; HumanPlayer gracefully skips this block.
    # [AR] عرض عدد العقد والزمن فقط إذا كان اللاعب ذكاءً اصطناعياً يمتلك إحصائيات
    stats = getattr(player, "last_stats", None)   # only AI players have statistics
    if stats is not None:
        if stats["random"]:
            text += " (random move)"
        else:
            text += f"  |  Nodes: {stats['nodes']:,}  Time: {stats['time']:.2f}s"
    return text


# [EN] Runs one complete Connect Four match using only the 6 Game methods and UI protocol.
# [AR] تشغيل مباراة كاملة بالتعامل مع اللعبة عبر الدوال الست فقط ومع المستخدم عبر الواجهة فقط
def play_game(game, player1, player2, ui):
    """Play one game and return the final state.

    player1, player2: objects with choose_action(game, state).
    ui: a module or object with show_state, show_message and show_winner.
    """
    players = {1: player1, 2: player2}
    state = game.initial_state()
    ui.show_state(state)

    # [EN] Turn loop: continues until someone connects 4 or all 42 cells fill up.
    # [AR] حلقة الأدوار الرئيسية: تستمر حتى يفوز أحد اللاعبين أو تمتلئ اللوحة تماماً
    while not game.is_terminal(state):
        # Never assume turns alternate: always ask the game whose turn it is.
        # [EN] Query active player, fetch action, apply transition, and display move message.
        # [AR] الاستعلام عن صاحب الدور الفعلي وطلب حركته وتطبيقها ثم عرض وصف الحركة
        current = game.player(state)
        action = players[current].choose_action(game, state)
        state = game.result(state, action)

        ui.show_message(describe_move(current, action, players[current]))
        # [EN] Break immediately on terminal state so show_winner renders the final board once.
        # [AR] التوقف فوراً عند انتهاء المباراة لتنتقل مباشرة إلى عرض النتيجة النهائية
        if game.is_terminal(state):
            break
        ui.show_state(state)

    # [EN] Display final board with winning highlight and return the terminal State.
    # [AR] عرض اللوحة النهائية مع إبراز خط الفوز وإرجاع الحالة الختامية للمباراة
    ui.show_winner(state)
    return state
