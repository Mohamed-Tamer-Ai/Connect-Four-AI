# ==============================================================================
# [EN] Module: players/base_player.py — Shared base interface for all player types
# [AR] الملف: الصنف الأساسي الذي يشترك فيه اللاعب البشري ووكيل الذكاء الاصطناعي
# ==============================================================================


# [EN] Polymorphic base class enabling play_game() to accept any human/AI combination.
# [AR] صنف أب يسمح لحلقة اللعب بتشغيل أي تركيبة من اللاعبين بنفس الطريقة تماماً
class BasePlayer:
    """Base class for all players."""

    # [EN] Subclasses must implement this method and return a legal column index (0..6).
    # [AR] يجب إعادة تنفيذ هذه الدالة في الأصناف الفرعية لإرجاع رقم عمود قانوني
    def choose_action(self, game, state):
        """Choose an action from the available legal actions."""
        raise NotImplementedError
