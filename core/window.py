import arcade


class GameWindow(arcade.Window):
    def __init__(self, width: int = 1920, height: int = 1080):
        super().__init__(width=width, height=height, title="Zombie Defense", fullscreen=False)