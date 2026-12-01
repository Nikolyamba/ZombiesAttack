import arcade


class ZombieEntity(arcade.Sprite):
    def __init__(self):
        super().__init__(
            center_x = 400.0,
            center_y= 100.0,
            path_or_texture="assets/zombie/zombie.png"
        )

        self.movement_speed = 7.5
