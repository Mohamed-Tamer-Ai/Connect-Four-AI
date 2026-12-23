# ==============================================================================
# [EN] Module: players/human_player.py — Human player reading column via the UI
# [AR] الملف: تمثيل اللاعب البشري الذي يقرأ اختيار العمود من واجهة المستخدم النشطة
# ==============================================================================

from players.base_player import BasePlayer


# [EN] Concrete player delegating column selection to whichever UI is active (CLI or GUI).
# [AR] صنف اللاعب البشري الذي يفوض قراءة الحركة للواجهة الحالية سواء كانت رسومية أو نصية
class HumanPlayer(BasePlayer):
    """Represent a human player. The move is read through the UI."""

    # [EN] Store injected UI dependency.
    # [AR] حفظ كائن الواجهة لاستخدامه عند طلب حركة اللاعب
    def __init__(self, ui):
        """Store the UI used to ask the human for a move."""
        self.ui = ui

    # [EN] Query legal columns via Game contract and prompt the user via ui.get_move().
    # [AR] جلب الأعمدة القانونية من اللعبة ثم إرسالها للواجهة ليختار المستخدم عموداً منها
    def choose_action(self, game, state):
        """Ask the UI for a move among the legal actions."""
        legal_actions = game.actions(state)

        # [EN] Guard against prompting when the board has no legal moves left.
        # [AR] تحقق احترازي لعدم طلب حركة إذا لم تتبق أي أعمدة متاحة
        if not legal_actions:
            raise ValueError("No legal actions available.")

        return self.ui.get_move(state, legal_actions)
