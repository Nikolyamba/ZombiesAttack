from __future__ import annotations
import random
import arcade



class ZombieEntity(arcade.Sprite):
    def __init__(self, center_x: float, center_y: float):
        super().__init__(
            center_x = center_x,
            center_y= center_y,
            path_or_texture="assets/zombie/zombie.png"
        )

        self.movement_speed = 7.5

    @staticmethod
    def zombie_spawn() -> ZombieEntity:
        center_x = random.uniform(-500.0, 500.0)
        center_y = random.uniform(-500.0, 500.0)
        zombie_entity = ZombieEntity(center_x, center_y)

        return zombie_entity

    def move_zombie_toward_player(self, x_player_position: float) -> None:
        if x_player_position > self.center_x:
            self.change_x = self.movement_speed
        elif x_player_position < self.center_x:
            self.change_x = -self.movement_speed
