import arcade


class WallEntity(arcade.Sprite):
    def __init__(self, center_x: float, center_y: float):
        super().__init__(
            path_or_texture="assets/wall/wall_intact.png",
            center_x=center_x,
            center_y=center_y,
        )

        self.hp = 100.0
