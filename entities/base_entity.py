import arcade


class BaseEntity(arcade.Sprite):
    def __init__(self, center_x: float, center_y: float, path_or_texture):
        super().__init__(
            center_x=center_x,
            center_y=center_y,
            path_or_texture=path_or_texture
        )

        self.hp = 100.0

    def take_damage(self, damage: float) -> None:
        self.hp -= damage
