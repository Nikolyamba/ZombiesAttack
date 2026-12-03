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

        self.bullet_lifetime_timer = 0.0

    def moving_to_direction(self) -> None:
        if self.direction == 1:
            self.change_x = self.movement_speed
        elif self.direction == -1:
            self.change_x = -self.movement_speed

    def is_bullet_lifetime_expired(self, delta_time: float) -> bool:
        self.bullet_lifetime_timer += delta_time
        if self.bullet_lifetime_timer >= 4.0:
            return True
        else:
            return False
