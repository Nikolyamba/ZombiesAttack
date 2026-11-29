import arcade


class PlayerEntity(arcade.Sprite):
    def __init__(self):
        super().__init__(
            center_x = 100.0,
            center_y= 100.0,
            sprite="assets/player/eRo5+L.png"
        )
