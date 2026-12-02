import arcade

class BulletEntity(arcade.Sprite):
    def __init__(self, center_x: float, center_y: float, direction: int):
        super().__init__(
            center_x=center_x,
            center_y=center_y,
            path_or_texture="assets/bullets/bullet.png"
        )

        self.movement_speed = 5.0
        self.damage = 5.0
        self.direction = direction

    def moving_to_direction(self):
        if self.direction == 1:
            self.change_x = self.movement_speed
        elif self.direction == -1:
            self.change_x = -self.movement_speed
