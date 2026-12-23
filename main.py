"""Entry point: choose the mode and the difficulty, then play Connect Four.

    python main.py        asks whether to play in the terminal or in a window
    python main.py gui    window (menus are inside the window too)
    python main.py cli    terminal
"""

import sys

from ai.difficulty import DIFFICULTY_LEVELS
from controller.game_loop import GameRestart, play_game
from game.connect_four import ConnectFour
from players.ai_player import AIPlayer
from players.human_player import HumanPlayer
import ui.cli as cli

MODES = {
    "1": "Human vs Human",
    "2": "Human vs AI",
    "3": "AI vs AI",
}


def ask_choice(prompt, options):
    """Terminal: ask until the user types one of the options, then return it."""
    while True:
        text = input(prompt).strip().lower()
        if text in options:
            return text
        print(f"Please choose one of: {', '.join(options)}")


def ask_menu(ui, title, options):
    """Ask a question and return the chosen key. options: {key: label}.

    The window shows a menu screen; the terminal prints the options and reads the answer.
    """
    if hasattr(ui, "ask_choice"):
        return ui.ask_choice(title, options)
    print(f"\n{title}")
    for key, label in options.items():
        print(f"  {key}. {label}")
    return ask_choice("> ", options)


def choose_mode(ui):
    """Ask which mode to play and return its key ('1', '2' or '3')."""
    return ask_menu(ui, "Choose a mode", MODES)


def choose_difficulty(ui, label):
    """Ask for a difficulty level and return its name (e.g. 'easy')."""
    levels = {str(i + 1): name for i, name in enumerate(DIFFICULTY_LEVELS)}
    options = {key: name.capitalize() for key, name in levels.items()}
    return levels[ask_menu(ui, f"Difficulty for {label}", options)]


def choose_ui():
    """Return the UI object: the terminal module (cli) or a window (GUI)."""
    choice = sys.argv[1].lower() if len(sys.argv) > 1 else ""
    if choice not in ("gui", "cli"):
        print("\nChoose an interface:")
        print("  1. Terminal")
        print("  2. Window (GUI)")
        choice = "cli" if ask_choice("Interface: ", ("1", "2")) == "1" else "gui"
    if choice == "cli":
        return cli
    from ui.gui import GUI   # imported here so the terminal mode does not need tkinter
    return GUI()


def build_players(mode, ui):
    """Return (player1, player2) for the chosen mode."""
    if mode == "1":
        return HumanPlayer(ui), HumanPlayer(ui)

    if mode == "2":
        level = choose_difficulty(ui, "the AI")
        first = ask_menu(ui, "Who plays first?", {"y": "I play first", "n": "AI plays first"})
        if first == "y":
            return HumanPlayer(ui), AIPlayer(level)
        return AIPlayer(level), HumanPlayer(ui)

    return AIPlayer(choose_difficulty(ui, "Player 1")), AIPlayer(choose_difficulty(ui, "Player 2"))


def wants_another_game(ui):
    """After a game: True to play again. In the window the result stays until New Game is tapped."""
    if hasattr(ui, "wait_for_new_game"):
        ui.wait_for_new_game()       # Quit ends the program
        return True
    return ask_choice("\nPlay again? (y/n): ", ("y", "n")) == "y"


def main():
    """Run games until the user does not want to play again."""
    print("=== Connect Four ===")
    game = ConnectFour()
    ui = choose_ui()
    try:
        while True:
            player1, player2 = build_players(choose_mode(ui), ui)
            try:
                play_game(game, player1, player2, ui)
            except GameRestart:
                continue   # the user pressed "New Game": back to the mode menu
            if not wants_another_game(ui):
                break
    finally:
        if hasattr(ui, "close"):
            ui.close()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGame ended.")
