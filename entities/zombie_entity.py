from __future__ import annotations
import random

import arcade

from entities.base_entity import BaseEntity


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
        self.attack_timer = self.cooldown_attack
        self.target: BaseEntity | None = None

        self.is_destroying = False

    @staticmethod
    def zombie_spawn() -> ZombieEntity:
        # center_x = random.uniform(0.0, 5000.0)
        center_x = 4500.0
        center_y = 192.0
        zombie_entity = ZombieEntity(center_x, center_y)

        return zombie_entity

    def take_damage(self, damage: float) -> None:
        super().take_damage(damage)

        if self.hp <= 0.0:
            self.is_destroying = True

    def _zombie_attack_target(self) -> None:
        self.change_x = 0.0

        if self.attack_timer >= self.cooldown_attack:
            self.attack_timer = 0.0
            self.target.take_damage(self.attack)

    def _move_zombie_toward_target(self, entity: BaseEntity) -> None:
        if entity.center_x > self.center_x:
            self.change_x = self.movement_speed
        elif entity.center_x < self.center_x:
            self.change_x = -self.movement_speed
        else:
            self.change_x = 0.0

    def update_zombie(self, entity: BaseEntity, delta_time: float) -> None:
        if not self.target:
            self._move_zombie_toward_target(entity)

        if self.target:
            if arcade.check_for_collision(self, self.target):
                self._zombie_attack_target()
            else:
                self._move_zombie_toward_target(entity)

        self.attack_timer += delta_time
