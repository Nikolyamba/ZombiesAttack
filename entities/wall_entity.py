from enum import Enum
import arcade
from entities.base_entity import BaseEntity

wall_damaged_texture = arcade.load_texture("assets/wall/wall_damaged.png")
wall_destroyed_texture = arcade.load_texture("assets/wall/wall_destroyed.png")


class WallStatusEnum(Enum):
    BUILT = "built"
    CRUSHED = "crushed"


class WallEntity(BaseEntity):
    def __init__(self, center_x: float, center_y: float):
        super().__init__(
            path_or_texture="assets/wall/wall_intact.png",
            center_x=center_x,
            center_y=center_y,
        )

        self.status = WallStatusEnum.BUILT
        self.hp = 100.0

        self.is_destroying = False

    def _set_texture_by_hp(self):
        if self.hp <= 50:
            self.texture = wall_destroyed_texture
        elif self.hp <= 80:
            self.texture = wall_damaged_texture

    def take_damage(self, damage: float) -> None:
        if self.status == WallStatusEnum.BUILT:
            self.hp -= damage
            self._set_texture_by_hp()
            if self.hp <= 0:
                self.is_destroying = True

