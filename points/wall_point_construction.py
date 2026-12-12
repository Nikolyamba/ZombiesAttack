import arcade


class WallPointConstruction(arcade.Sprite):
    def __init__(self, center_x, center_y):
        super().__init__(
            path_or_texture="assets/points/wall/tower.png",
            center_x=center_x,
            center_y=center_y
        )

        self.is_visible = False
        self.speed = 500.0

        self.showing_distance = 500.0
        self.max_height_showing = 100.0
        self.initial_y = 128.0

        self.time_of_construction = 10.0

        self.min_scale = 0.1
        self.max_scale = 1.0

    def update_visibility(self, player_center_x: float) -> None:
        if abs(player_center_x - self.center_x) < self.showing_distance:
            self.is_visible = True
            self.visible = True
        else:
            self.is_visible = False

    def update_point_animation(self, delta_time: float):
        if self.is_visible:
            if self.center_y >= self.max_height_showing + self.initial_y:
                self.change_y = 0.0
            else:
                self.center_y += self.speed * delta_time
        else:
            if self.center_y > self.initial_y:
                self.center_y -= self.speed * delta_time
            else:
                self.visible = False

        progress = (
                (self.center_y - self.initial_y)
                / self.max_height_showing
        )

        self.scale = self.min_scale + progress * (
                self.max_scale - self.min_scale
        )




