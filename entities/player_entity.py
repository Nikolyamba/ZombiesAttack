import arcade
from components.movement_component import MovementComponent


class PlayerEntity(arcade.Sprite):
    def __init__(self):
        super().__init__(
            sprite="assets/player/eRo5+L.png"
        )

        self.movement = MovementComponent(200)