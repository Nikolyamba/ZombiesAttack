import arcade


class PlayerEntity(arcade.Sprite):
    def __init__(self):
        super().__init__(
            center_x = 100.0,
            center_y= 500.0,
            path_or_texture="assets/player/eRo5+L.png"
        )

        self.movement_speed = 15.0
        self.hp = 100.0

        # переменная отвечающее за направление, 1 -> вправо, -1 -> влево
        self.direction = 1
