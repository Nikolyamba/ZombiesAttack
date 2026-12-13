from entities.base_entity import BaseEntity


class PlayerEntity(BaseEntity):
    def __init__(self):
        super().__init__(
            center_x = 100.0,
            center_y= 192.0,
            path_or_texture="assets/player/eRo5+L.png"
        )

        self.movement_speed = 15.0

        # переменная отвечающее за направление, 1 -> вправо, -1 -> влево
        self.direction = 1

    # блок кода, отвечающий за запрет игроку передвигаться направо и налево
    def check_world_boundaries(self, game_view_width: float) -> None:
        if self.left < 0:
            self.left = 0
        elif self.right > game_view_width:
            self.right = game_view_width
