from __future__ import annotations
import random
from entities.base_entity import BaseEntity
from entities.player_entity import PlayerEntity


class ZombieEntity(BaseEntity):
    def __init__(self, center_x: float, center_y: float):
        super().__init__(
            center_x = center_x,
            center_y= center_y,
            path_or_texture="assets/zombie/zombie.png"
        )

        self.movement_speed = 7.5
        self.hp = 50.0

        self.attack = 10
        self.cooldown_attack = 3.0
        self.attack_timer = 0.0
        self.has_attacked = False

    @staticmethod
    def zombie_spawn() -> ZombieEntity:
        center_x = random.uniform(0.0, 5000.0)
        center_y = 192.0
        zombie_entity = ZombieEntity(center_x, center_y)

        return zombie_entity

    def zombie_attack_entity(self, entity, delta_time: float) -> None:
        self.change_x = 0.0

        if not self.has_attacked or self.attack_timer >= self.cooldown_attack:
            self.attack_timer = 0.0
            entity.hp -= self.attack
            self.has_attacked = True
        else:
            self.attack_timer += delta_time

    def move_zombie_toward_player(self, player: PlayerEntity) -> None:
        if player.center_x > self.center_x:
            self.change_x = self.movement_speed
        elif player.center_x < self.center_x:
            self.change_x = -self.movement_speed
        else:
            self.change_x = 0.0
