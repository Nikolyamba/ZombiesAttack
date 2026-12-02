import arcade


class PlayerEntity(arcade.Sprite):
    def __init__(self):
        super().__init__(
            center_x = 100.0,
            center_y= 100.0,
            path_or_texture="assets/player/eRo5+L.png"
        )

        self.movement_speed = 15
        self.hp = 100
