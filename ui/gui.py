"""Graphical interface for Connect Four (tkinter), styled like a mobile game.

It offers the same methods as ui/cli.py (show_state, show_message, show_winner, get_move),
so HumanPlayer and play_game work with it unchanged. It contains no game rules: it only
draws the State it is given and returns the column the user clicked.
"""

# ==============================================================================
# [EN] Module: ui/gui.py — Mobile-style Tkinter GUI with gravity drop animation
# [AR] الملف: الواجهة الرسومية بتصميم الموبايل مع حركة سقوط الأقراص بالجاذبية دون منطق قواعد بداخلها
# ==============================================================================

import time
import tkinter as tk

from controller.game_loop import GameRestart
from game.constants import COLS, EMPTY, ROWS

# ---- layout (pixels) ----
# [EN] Window dimensions, cell geometry, animation gravity acceleration, and frame timing.
# [AR] أبعاد النافذة وحجم الخانة وتسارع الجاذبية أثناء سقوط القرص وزمن التوقف بين الحركات
WIDTH, HEIGHT = 460, 720
CELL = 58                                   # size of one board cell
DISC_RADIUS = CELL // 2 - 6
BOARD_X = (WIDTH - COLS * CELL) // 2        # left edge of the grid of holes
BOARD_Y = 172                               # top edge of the grid of holes
BOARD_BOTTOM = BOARD_Y + ROWS * CELL
DROP_Y = 140                                # height of the preview disc above the board
DROP_TOP = 112                              # the clickable area starts here (above the board)
BOARD_PAD = 10                              # blue frame around the holes
AI_DELAY = 0.3                              # pause after each redraw so AI moves can be followed
GRAVITY = 2.2                               # pixels per frame added to the falling speed
FRAME = 1 / 60                              # seconds per animation frame

# ---- colors (classic blue board, red and yellow discs) ----
# [EN] Classic Connect Four palette: blue frame, red (P1) vs yellow (P2), green win ring.
# [AR] ألوان التصميم الكلاسيكي: لوحة زرقاء وأقراص حمراء وصفراء وحلقة خضراء لتمييز الفوز
NAVY = "#14213d"
BOARD_BLUE = "#1f56c7"
BOARD_DARK = "#153c8f"
BOARD_HOVER = "#3a72e6"                     # the column under the mouse
HOLE_COLOR = "#eaf1ff"
CARD = "#f8fbff"
SHADOW = "#a9bde3"
PILL_IDLE = "#dbe6fb"
WIN_RING = "#22c55e"

# [EN] Top/bottom RGB colors for background gradient and player-specific color maps.
# [AR] لوني التدرج في الخلفية وقواميس الألوان الخاصة بكل لاعب للمعاينة والكتابة
BG_TOP, BG_BOTTOM = (236, 243, 255), (194, 212, 243)
PLAYER_COLORS = {1: "#e63946", 2: "#f6c90e"}
PLAYER_DARK = {1: "#a4161a", 2: "#c99700"}
GHOST_COLORS = {1: "#f3a6ad", 2: "#f9e39a"}     # hover preview
PLAYER_TEXT = {1: "white", 2: NAVY}             # readable text on each disc color


# [EN] Linearly interpolate between RGB tuples c1 and c2 at t in [0, 1] returning hex color.
# [AR] مزج خطي بين لونين لإنتاج تدرج ناعم في خلفية النافذة
def _mix(c1, c2, t):
    """Return the color between c1 and c2 (RGB tuples) at position t (0 to 1), as '#rrggbb'."""
    return "#%02x%02x%02x" % tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


# [EN] Tkinter window class implementing the exact UI protocol plus integrated menu screens.
# [AR] صنف النافذة الرسومية الذي يعرض اللوحة وينفذ الرسوم المتحركة وينتظر نقرات المستخدم
class GUI:
    """A tkinter window that draws the board and waits for the user's clicks."""

    # [EN] Create window, bind mouse handlers, initialize view state, and draw static frame.
    # [AR] إنشاء النافذة وربط أحداث الماوس وتهيئة متغيرات العرض ورسم العناصر الثابتة
    def __init__(self):
        """Create the window, bind the mouse and draw the parts that never change."""
        self.root = tk.Tk()
        self.root.title("Connect Four")
        self.root.resizable(False, False)
        # [EN] Intercept window close (X) to release any blocked wait_variable() cleanly.
        # [AR] ربط زر إغلاق النافذة بدالة الإغلاق الآمن لإيقاف أي انتظار نشط
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.canvas = tk.Canvas(self.root, width=WIDTH, height=HEIGHT, highlightthickness=0)
        self.canvas.pack()
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Leave>", lambda event: self._set_hover(None))
        self.canvas.bind("<Button-1>", self._on_click)

        # [EN] View-only state fields (no game rules live inside GUI).
        # [AR] متغيرات داخلية لتتبع الرسم والتفاعل فقط دون حفظ أي منطق لقواعد اللعبة
        self.state = None
        self.legal_actions = set()   # columns the user may click right now (empty when not waiting)
        self.hover = None            # column under the mouse, if it is a legal move
        self.message = ""
        self.winner_text = None      # (title, color) once the game is over
        # [EN] StringVar used with wait_variable() so Tk stays responsive while waiting for clicks.
        # [AR] متغير خاص بالواجهة لإيقاف الكود مؤقتاً دون تجميد النافذة أثناء انتظار نقرة اللاعب
        self.chosen = tk.StringVar(value="")
        self.closed = False
        self.new_game_requested = False
        self.screen = "game"         # "game" or "menu"
        self.menu_boxes = {}         # menu option key -> (x1, y1, x2, y2) while a menu is shown

        # [EN] Hitboxes for persistent bottom New Game and Quit buttons.
        # [AR] حدود النقر لزر لعبة جديدة وزر الخروج أسفل النافذة
        self.buttons = {"new": (20, 630, 225, 690), "quit": (235, 630, 440, 690)}
        self._draw_static()

    # ---- interface used by play_game and HumanPlayer (same names as ui/cli.py) ----

    # [EN] Animate dropped disc, redraw board, and pause AI_DELAY seconds for readability.
    # [AR] تحريك القرص الجديد أثناء سقوطه وإعادة رسم اللوحة مع توقف قصير لمتابعة اللعب
    def show_state(self, state):
        """Redraw the board (the new disc falls into place)."""
        self._check_open()
        self._set_state(state)
        self.winner_text = None
        self._redraw()
        self.root.update()
        time.sleep(AI_DELAY)
        self._check_open()

    # [EN] Update bottom status/stats pill and redraw immediately.
    # [AR] تحديث نص الرسالة أو إحصائيات الذكاء الاصطناعي أسفل اللوحة وإعادة الرسم
    def show_message(self, text):
        """Show a line of text under the board."""
        self._check_open()
        self.message = text
        self._redraw()
        self.root.update()

    # [EN] Render final board with winning green rings and show result banner at top.
    # [AR] عرض اللوحة النهائية مع إبراز خط الفوز بحلقات خضراء وإظهار بطاقة النتيجة في الأعلى
    def show_winner(self, state):
        """Draw the final board, highlight the winning line and announce the result."""
        self._check_open()
        self._set_state(state)
        if state.winner == EMPTY:
            self.winner_text = ("It's a draw!", NAVY)
        else:
            self.winner_text = (f"Player {state.winner} wins!", PLAYER_DARK[state.winner])
        self.message = "Tap New Game to play again"
        self._redraw()
        self.root.update()

    # [EN] Wait until user clicks a legal column, flushing stale clicks from AI turn first.
    # [AR] الانتظار حتى ينقر المستخدم عموداً قانونياً مع تجاهل أي نقرات حدثت أثناء تفكير الذكاء الاصطناعي
    def get_move(self, state, legal_actions):
        """Wait until the user clicks a legal column, then return it."""
        self._check_open()
        self._set_state(state)
        # [EN] Flush queued events while legal_actions is still empty so old clicks are ignored.
        # [AR] تفريغ النقرات القديمة قبل تفعيل الأعمدة حتى لا تُحتسب نقرة حدثت أثناء دور الخصم
        self.root.update()       # clicks made while the AI was thinking are handled (and ignored) here
        self._check_open()
        self.legal_actions = set(legal_actions)
        self.message = f"Player {state.player}: tap a column"
        self.hover = self._pointer_column()
        self._redraw()
        self.chosen.set("")
        try:
            self.root.wait_variable(self.chosen)   # keeps the window alive while we wait
        except tk.TclError:
            raise SystemExit("Game ended.")
        self.legal_actions = set()
        self.hover = None
        self._check_open()
        # [EN] Strip 'col:' prefix and return the 0-based column integer.
        # [AR] إزالة البادئة النصية وإرجاع رقم العمود المختار كعدد صحيح
        return int(self.chosen.get()[len("col:"):])

    # [EN] Draw menu screen with large rounded buttons and wait until user taps an option.
    # [AR] عرض شاشة قائمة بالأزرار الكبيرة والانتظار حتى يختار المستخدم أحد الخيارات
    def ask_choice(self, title, options):
        """Show a menu screen and return the key of the option the user taps. options: {key: label}."""
        self._check_open()
        self._draw_menu(title, options)
        self.chosen.set("")
        try:
            self.root.wait_variable(self.chosen)
        except tk.TclError:
            raise SystemExit("Game ended.")
        self.menu_boxes = {}
        self._check_open()
        return self.chosen.get()[len("menu:"):]

    # [EN] Keep final winning line visible until New Game or Quit is pressed.
    # [AR] إبقاء النتيجة وخط الفوز ظاهرين حتى يضغط المستخدم لعبة جديدة أو خروج
    def wait_for_new_game(self):
        """After a game: keep the result on screen until the user taps New Game (Quit ends the program)."""
        if self.closed:
            raise SystemExit("Game ended.")
        if not self.new_game_requested:          # New Game may already have been tapped
            self.chosen.set("")
            try:
                self.root.wait_variable(self.chosen)
            except tk.TclError:
                raise SystemExit("Game ended.")
        if self.closed:
            raise SystemExit("Game ended.")
        self.new_game_requested = False
        self.state, self.winner_text, self.message = None, None, ""

    # [EN] Close and destroy the Tk window cleanly on shutdown.
    # [AR] إغلاق النافذة الرسومية بأمان عند انتهاء البرنامج
    def close(self):
        """Close the window (used by main.py when the program ends)."""
        if not self.closed:
            self.closed = True
            self.root.destroy()

    # ---- buttons and events ----

    # [EN] Mark window closed, unblock wait_variable(), and destroy root window.
    # [AR] تسجيل الإغلاق وإيقاظ أي انتظار نشط ثم تدمير النافذة
    def _on_close(self):
        """Quit button or window close: stop the program."""
        if not self.closed:
            self.closed = True
            self.chosen.set("closed")   # wakes up get_move if it is waiting
            self.root.destroy()

    # [EN] Flag restart request and wake wait_variable() so _check_open raises GameRestart.
    # [AR] تسجيل طلب لعبة جديدة وإيقاظ الانتظار للعودة إلى القائمة الرئيسية
    def _on_new_game(self):
        """New Game button: abandon the current game and go back to the menu."""
        self.new_game_requested = True
        self.chosen.set("new game")     # wakes up get_move if it is waiting

    # [EN] Convert pending close/restart flags into SystemExit or GameRestart exceptions.
    # [AR] فحص حالة النافذة وتحويل طلب الإغلاق أو إعادة اللعب إلى الاستثناء المناسب
    def _check_open(self):
        """Stop if the window was closed; raise GameRestart if New Game was tapped."""
        if self.closed:
            raise SystemExit("Game ended.")
        if self.new_game_requested:
            self.new_game_requested = False
            self.legal_actions = set()
            self.message, self.winner_text, self.state = "", None, None
            raise GameRestart()

    # [EN] Update ghost hover preview column whenever the mouse pointer moves.
    # [AR] تحديث العمود المظلل ومعاينة القرص الشفاف مع حركة الماوس
    def _on_motion(self, event):
        """Move the preview disc to the legal column under the mouse."""
        column = self._column_at(event.x, event.y)
        self._set_hover(column if column in self.legal_actions else None)

    # [EN] Route clicks to menu buttons, bottom control buttons, or legal board columns.
    # [AR] توجيه نقرة الماوس نحو خيار القائمة أو أزرار التحكم أو العمود المختار على اللوحة
    def _on_click(self, event):
        """Handle a click on a menu option, a button or a column."""
        if self.screen == "menu":
            for key, (x1, y1, x2, y2) in self.menu_boxes.items():
                if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                    self.chosen.set("menu:" + key)
            return
        for name, (x1, y1, x2, y2) in self.buttons.items():
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                self._on_new_game() if name == "new" else self._on_close()
                return
        if not self.legal_actions:      # not waiting for a human move (AI thinking or game over)
            return
        column = self._column_at(event.x, event.y)
        if column in self.legal_actions:
            self.chosen.set(f"col:{column}")
        elif column is not None:
            self.message = f"Column {column + 1} is full. Choose another one."
            self._redraw()

    # [EN] Redraw only when hovered column changes to keep pointer motion smooth.
    # [AR] إعادة الرسم فقط عند تغير العمود تحت الماوس لتجنب الوميض والحفاظ على السلاسة
    def _set_hover(self, column):
        """Remember the hovered column and redraw if it changed."""
        if column != self.hover:
            self.hover = column
            if self.screen == "game" and self.state is not None:
                self._redraw()

    # ---- state tracking ----

    # [EN] Trigger gravity drop animation whenever exactly one new disc was added.
    # [AR] تشغيل حركة السقوط بالجاذبية تلقائياً كلما أُضيف قرص واحد جديد للوحة
    def _set_state(self, state):
        """Remember the new state. If exactly one disc was added, let it fall into place first."""
        old = self.state
        if (old is not None and state.last_move is not None
                and state.moves_played == old.moves_played + 1):
            self._animate_drop(old, state)
        self.state = state

    # [EN] Physics loop accelerating the disc downward by GRAVITY each frame until landing.
    # [AR] حلقة تحريك بسيطة تسقط القرص من أعلى اللوحة بتسارع ثابت حتى يستقر في مكانه الصحيح
    def _animate_drop(self, old, new):
        """Draw the old board and drop the new disc from above the board to its cell (gravity)."""
        row, col = new.last_move
        x, target_y = self._cell_center(row, col)
        self.state, self.hover = old, None
        self._redraw()
        self._draw_disc(x, DROP_Y, old.player, tag=("dyn", "falling"))
        y, speed = DROP_Y, 0.0
        while y < target_y:
            if self.closed or self.new_game_requested:
                return                      # _check_open will stop the game right after
            speed += GRAVITY
            step = min(speed, target_y - y)
            self.canvas.move("falling", 0, step)
            y += step
            self.root.update()
            time.sleep(FRAME)
        if not self.closed:
            self.canvas.delete("falling")

    # ---- geometry ----

    # [EN] Map logical (row, col) to pixel center, inverting row so row 0 sits at the bottom.
    # [AR] تحويل إحداثيات الخانة إلى مركز البكسل مع قلب الصف ليظهر الصف صفر في أسفل اللوحة
    @staticmethod
    def _cell_center(row, col):
        """Pixel center of cell (row, col). Row 0 is the bottom row, so it is drawn lowest."""
        x = BOARD_X + col * CELL + CELL / 2
        y = BOARD_Y + (ROWS - 1 - row) * CELL + CELL / 2
        return x, y

    # [EN] Map mouse pixel (x, y) to column index 0..6 if inside clickable board zone.
    # [AR] حساب رقم العمود الموجود تحت مؤشر الماوس أو قيمة فارغة إذا كان خارج حدود اللوحة
    @staticmethod
    def _column_at(x, y):
        """The column under the pixel (x, y), or None if the mouse is not over the board area."""
        if not (BOARD_X <= x < BOARD_X + COLS * CELL and DROP_TOP <= y <= BOARD_BOTTOM):
            return None
        return int((x - BOARD_X) // CELL)

    # [EN] Query live cursor position so ghost preview appears immediately when turn begins.
    # [AR] قراءة موقع الماوس الحالي لإظهار المعاينة فوراً دون انتظار تحريك المؤشر
    def _pointer_column(self):
        """The legal column under the mouse right now (so the preview shows without moving the mouse)."""
        x = self.canvas.winfo_pointerx() - self.canvas.winfo_rootx()
        y = self.canvas.winfo_pointery() - self.canvas.winfo_rooty()
        column = self._column_at(x, y)
        return column if column in self.legal_actions else None

    # ---- drawing ----

    # [EN] Draw rounded rectangle via a smoothed 12-point Canvas polygon.
    # [AR] رسم مستطيل بحواف دائرية باستخدام مضلع ناعم على مساحة الرسم
    def _rrect(self, x1, y1, x2, y2, radius, **options):
        """A rounded rectangle."""
        points = [x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius,
                  x2, y2 - radius, x2, y2, x2 - radius, y2, x1 + radius, y2,
                  x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1]
        return self.canvas.create_polygon(points, smooth=True, **options)

    # [EN] Draw a circle centered at (x, y) with given radius.
    # [AR] رسم دائرة مركزها النقطة المحددة ونصف قطرها معطى
    def _circle(self, x, y, radius, **options):
        """A circle centered on (x, y)."""
        return self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius, **options)

    # [EN] Draw either a dashed ghost preview disc or a shaded 3D-style game disc.
    # [AR] رسم قرص معاينة شفاف متقطع أو قرص لعب مجسم بحلقة داخلية داكنة
    def _draw_disc(self, x, y, player, radius=DISC_RADIUS, ghost=False, tag="dyn"):
        """A disc with a darker rim and an inner ring, so it looks a bit 3D."""
        if ghost:
            self._circle(x, y, radius, fill=GHOST_COLORS[player], outline=PLAYER_COLORS[player],
                         width=2, dash=(4, 3), tags=tag)
            return
        self._circle(x, y, radius, fill=PLAYER_COLORS[player], outline=PLAYER_DARK[player], width=3, tags=tag)
        self._circle(x, y, radius - 7, fill="", outline=PLAYER_DARK[player], width=2, tags=tag)

    # [EN] Toggle visibility between game board elements and menu screen.
    # [AR] إظهار أو إخفاء عناصر شاشة اللعب عند التبديل إلى شاشة القائمة
    def _switch(self, screen):
        """Show the game widgets (board, buttons) or hide them for a menu."""
        if screen == self.screen:
            return
        self.screen = screen
        self.canvas.itemconfigure("game_ui", state="normal" if screen == "game" else "hidden")
        self.canvas.delete("dyn")

    # [EN] Draw full-screen menu with title, decorative discs, and clickable option buttons.
    # [AR] رسم شاشة القائمة بالعنوان والأقراص التزيينية وأزرار الاختيار الكبيرة
    def _draw_menu(self, title, options):
        """A full-screen menu: the game title, a row of discs and one big rounded button per option."""
        self._switch("menu")
        self.canvas.delete("dyn")
        self.canvas.create_text(WIDTH / 2, 80, text="Connect Four", fill=BOARD_DARK,
                                font=("Arial", 32, "bold"), tags="dyn")
        for i in range(4):                                       # decoration: red, yellow, red, yellow
            self._draw_disc(WIDTH / 2 + (i - 1.5) * 52, 140, 1 + i % 2, radius=20)
        self.canvas.create_text(WIDTH / 2, 200, text=title, fill=NAVY,
                                font=("Arial", 17, "bold"), tags="dyn")
        styles = [(BOARD_BLUE, PLAYER_COLORS[2], "white"), (CARD, BOARD_BLUE, BOARD_DARK)]   # fill, border, text
        self.menu_boxes = {}
        top = 250
        for i, (key, label) in enumerate(options.items()):
            y1 = top + i * 88
            box = (50, y1, WIDTH - 50, y1 + 68)
            self.menu_boxes[key] = box
            fill, border, ink = styles[i % len(styles)]
            self._button(*box, fill, border, "dyn")
            self.canvas.create_text((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, text=label, fill=ink,
                                    font=("Arial", 19, "bold"), tags="dyn")
        self.root.update()

    # [EN] Draw static background gradient, blue board frame, column numbers, and control buttons.
    # [AR] رسم العناصر الثابتة مرة واحدة: الخلفية المتدرجة والإطار الأزرق وأرقام الأعمدة وأزرار التحكم
    def _draw_static(self):
        """Things that never change: gradient background, blue board frame, column numbers, buttons."""
        steps = 90
        for i in range(steps):
            y1, y2 = HEIGHT * i // steps, HEIGHT * (i + 1) // steps + 1
            self.canvas.create_rectangle(0, y1, WIDTH, y2, fill=_mix(BG_TOP, BG_BOTTOM, i / steps), outline="")
        x1, y1 = BOARD_X - BOARD_PAD, BOARD_Y - BOARD_PAD
        x2, y2 = BOARD_X + COLS * CELL + BOARD_PAD, BOARD_BOTTOM + BOARD_PAD
        self._rrect(x1 + 2, y1 + 7, x2 + 2, y2 + 7, 24, fill=SHADOW, outline="", tags="game_ui")   # shadow
        self._rrect(x1, y1, x2, y2, 24, fill=BOARD_BLUE, outline=BOARD_DARK, width=3, tags="game_ui")
        for c in range(COLS):
            self.canvas.create_text(BOARD_X + c * CELL + CELL / 2, BOARD_BOTTOM + 26, text=str(c + 1),
                                    fill=BOARD_DARK, font=("Arial", 12, "bold"), tags="game_ui")
        for name, (bx1, by1, bx2, by2) in self.buttons.items():
            if name == "new":
                fill, border, ink, label = BOARD_BLUE, PLAYER_COLORS[2], "white", "New Game"
            else:
                fill, border, ink, label = CARD, BOARD_BLUE, BOARD_DARK, "Quit"
            self._button(bx1, by1, bx2, by2, fill, border, "game_ui")
            self.canvas.create_text((bx1 + bx2) / 2, (by1 + by2) / 2, text=label, fill=ink,
                                    font=("Arial", 17, "bold"), tags="game_ui")

    # [EN] Draw styled layered button with shadow, outer border, and thin inner frame.
    # [AR] رسم زر متعدد الطبقات له ظل وحد خارجي وإطار داخلي رفيع
    def _button(self, x1, y1, x2, y2, fill, border, tag):
        """A button with a shadow, a thick border and a thin inner line."""
        self._rrect(x1, y1 + 5, x2, y2 + 5, 20, fill=SHADOW, outline="", tags=tag)
        self._rrect(x1, y1, x2, y2, 20, fill=fill, outline=border, width=3, tags=tag)
        self._rrect(x1 + 6, y1 + 6, x2 - 6, y2 - 6, 15, fill="", outline=border, width=1, tags=tag)

    # [EN] Refresh all dynamic canvas items: header/winner card, board, and status/stats pill.
    # [AR] مسح وإعادة رسم كل العناصر المتغيرة: بطاقتي اللاعبين أو الفوز واللوحة وشريط الرسائل
    def _redraw(self):
        """Redraw everything that changes."""
        self._switch("game")
        state = self.state
        self.canvas.delete("dyn")
        if self.winner_text is not None:
            self._draw_winner_card()
        else:
            self._draw_header(state)
        if state is not None:
            self._draw_board(state)
        self._rrect(20, 562, WIDTH - 20, 614, 20, fill=BOARD_DARK, outline=PLAYER_COLORS[2], width=2, tags="dyn")
        # [EN] Replace '  |  ' with newline so AI move stats wrap neatly onto two lines.
        # [AR] تحويل الفاصل إلى سطر جديد لعرض إحصائيات الذكاء الاصطناعي بوضوح في سطرين
        self.canvas.create_text(WIDTH / 2, 588, text=self.message.replace("  |  ", "\n"), fill="white",
                                font=("Arial", 12, "bold"), justify="center", tags="dyn")

    # [EN] Draw top player indicator cards highlighting whoever holds the active turn.
    # [AR] رسم بطاقتي اللاعبين في الأعلى مع إبراز حدود بطاقة اللاعب صاحب الدور الحالي
    def _draw_header(self, state):
        """Two player cards; the player to move has a highlighted border."""
        for player, (x1, x2) in ((1, (20, 225)), (2, (235, 440))):
            active = state is not None and state.player == player
            if active:
                self._rrect(x1, 20, x2, 100, 22, fill=CARD, outline=PLAYER_COLORS[player], width=5, tags="dyn")
            else:
                self._rrect(x1, 20, x2, 100, 22, fill=PILL_IDLE, outline=SHADOW, width=1, tags="dyn")
            cx, cy = x1 + 40, 60
            self._draw_disc(cx, cy, player, radius=24)
            self.canvas.create_text(cx, cy, text=str(player), fill=PLAYER_TEXT[player],
                                    font=("Arial", 16, "bold"), tags="dyn")
            self.canvas.create_text(x2 - 62, 46, text=f"Player {player}", fill=NAVY,
                                    font=("Arial", 13, "bold"), tags="dyn")
            self.canvas.create_text(x2 - 62, 74, text="To move" if active else "Waiting",
                                    fill=PLAYER_DARK[player] if active else SHADOW,
                                    font=("Arial", 12, "bold"), tags="dyn")

    # [EN] Draw column hover highlight, ghost preview, empty holes, discs, win rings & last dot.
    # [AR] رسم تظليل العمود ومعاينة القرص والفراغات والأقراص وحلقات الفوز الخضراء ونقطة آخر حركة
    def _draw_board(self, state):
        """The hovered column, the holes, the discs, the winning line, the last move and the preview disc."""
        if self.hover is not None:
            x1 = BOARD_X + self.hover * CELL
            self._rrect(x1 + 2, BOARD_Y - 4, x1 + CELL - 2, BOARD_BOTTOM + 4, 14,
                        fill=BOARD_HOVER, outline="", tags="dyn")
            self._draw_disc(x1 + CELL / 2, DROP_Y, state.player, ghost=True)
        for r in range(ROWS):
            for c in range(COLS):
                x, y = self._cell_center(r, c)
                owner = state.board[r][c]
                if owner == EMPTY:
                    self._circle(x, y, DISC_RADIUS, fill=HOLE_COLOR, outline=BOARD_DARK, width=2, tags="dyn")
                else:
                    self._draw_disc(x, y, owner)
        # [EN] Outline every winning cell with a bright green ring so the winning line pops.
        # [AR] رسم حلقة خضراء بارزة حول كل قرص ضمن خط الفوز لتمييزه بوضوح
        for r, c in state.winning_cells:
            x, y = self._cell_center(r, c)
            self._circle(x, y, DISC_RADIUS + 1, fill="", outline=WIN_RING, width=5, tags="dyn")
        # [EN] Mark the most recently dropped disc with a crisp white center dot.
        # [AR] وضع نقطة بيضاء صغيرة في منتصف آخر قرص سقط ليسهل تتبع الحركة الأخيرة
        if state.last_move is not None and state.last_move not in state.winning_cells:
            x, y = self._cell_center(*state.last_move)
            self._circle(x, y, 5, fill="white", outline="", tags="dyn")

    # [EN] Show winner/draw card in header area so the winning board remains fully visible.
    # [AR] عرض بطاقة النتيجة في مكان بطاقتي اللاعبين حتى تظل اللوحة وخط الفوز ظاهرين بالكامل
    def _draw_winner_card(self):
        """The result card shown in place of the player cards, so the winning line stays visible."""
        title, color = self.winner_text
        self._rrect(23, 25, WIDTH - 17, 107, 24, fill=SHADOW, outline="", tags="dyn")
        self._rrect(20, 20, WIDTH - 20, 100, 24, fill=CARD, outline=color, width=5, tags="dyn")
        self.canvas.create_text(WIDTH / 2, 60, text=title, fill=color, font=("Arial", 26, "bold"), tags="dyn")
