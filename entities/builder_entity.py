import arcade


class BuilderEntity(arcade.Sprite):
    def __init__(self, center_x: float, center_y: float):
        super().__init__(
            center_x=center_x,
            center_y=center_y,
            path_or_texture="assets/npc/builder/builder.png"
        )

        self.movement_speed = 13.0
        self.hp = 50.0
        self.distance_from_player = 300.0

        self.follow_mode = None

    def follow_the_player(self, player_center_x: float) -> None:
        if self.follow_mode:
            if abs(player_center_x - self.center_x) <= self.distance_from_player - 100:
                self.change_x = 0.0
            else:
                if player_center_x > self.center_x:
                    self.change_x = self.movement_speed
                elif player_center_x < self.center_x:
                    self.change_x = -self.movement_speed

    def toggle_follow_mode(self, player_center_x: float) -> None:
        if abs(player_center_x - self.center_x) <= self.distance_from_player:
            if self.follow_mode:
                self.follow_mode = False
            else:
                self.follow_mode = True

