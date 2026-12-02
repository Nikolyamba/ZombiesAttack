import arcade
from core.window import GameWindow
from views.game_view import GameView


def start_game():
    game_window = GameWindow()

    game_view = GameView()

    game_view.setup()

    game_window.show_view(game_view)
    arcade.run()

if __name__ == "__main__":
    start_game()
