# ==============================================================================
# [EN] Module: game/game_interface.py — Abstract Game Contract (6 required methods)
# [AR] الملف: الواجهة المجردة التي تمثل عقد اللعبة المكون من ست دوال أساسية
# ==============================================================================

from abc import ABC, abstractmethod


# [EN] Decouples AI search and controller from Connect Four specifics (works with Nim too).
# [AR] تفصل هذه الواجهة محرك الذكاء الاصطناعي وحلقة اللعب عن قواعد اللعبة لتسهيل الاختبار والتوسع
class Game(ABC):
    """Interface between a game and the AI. The AI talks to the game only through these methods."""

    # [EN] Contract 1: Return the initial empty board State.
    # [AR] الدالة الأولى: إنشاء وإرجاع حالة البداية الفارغة للعبة
    @abstractmethod
    def initial_state(self):
        """Return the starting state of the game."""

    # [EN] Contract 2: Return the active player ID (1 or 2).
    # [AR] الدالة الثانية: إرجاع رقم اللاعب صاحب الدور الحالي
    @abstractmethod
    def player(self, state):
        """Return the player whose turn it is in this state (1 or 2)."""

    # [EN] Contract 3: Return all legal actions from state.
    # [AR] الدالة الثالثة: إرجاع قائمة بكل الحركات القانونية المتاحة حالياً
    @abstractmethod
    def actions(self, state):
        """Return a list of all legal actions in this state."""

    # [EN] Contract 4: Transition model returning a NEW State without mutating state.
    # [AR] الدالة الرابعة: نموذج الانتقال الذي يعيد حالة جديدة دون تعديل الحالة السابقة
    @abstractmethod
    def result(self, state, action):
        """Return the NEW state after applying the action (the old state is not changed)."""

    # [EN] Contract 5: Terminal test checking for win or full-board draw.
    # [AR] الدالة الخامسة: اختبار نهاية المباراة سواء بفوز أحد اللاعبين أو امتلاء اللوحة
    @abstractmethod
    def is_terminal(self, state):
        """Return True if the game is over in this state."""

    # [EN] Contract 6: Utility payoff (+1 win, -1 loss, 0 draw or non-terminal).
    # [AR] الدالة السادسة: دالة المنفعة التي تعيد موجب واحد للفوز وسالب واحد للخسارة وصفر للتعادل
    @abstractmethod
    def utility(self, state, player):
        """Return the final value of the state for `player` (+1 win, -1 loss, 0 draw or not finished)."""
