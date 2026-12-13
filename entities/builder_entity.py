from enum import Enum
from entities.base_entity import BaseEntity
from entities.wall_entity import WallEntity
from points.wall_point_construction import WallPointConstruction


class BuilderStatus(Enum):
    IDLE = "idle"
    FOLLOWING = "following"
    BUILDING = "building"


class BuilderEntity(BaseEntity):
    def __init__(self, center_x: float, center_y: float):
        super().__init__(
            center_x=center_x,
            center_y=center_y,
            path_or_texture="assets/npc/builder/builder.png"
        )

        self.movement_speed = 14.0
        self.hp = 50.0
        self.distance_from_player = 300.0

        self.building_time = 0.0
        self.construction_point: WallPointConstruction | None = None

        self.status = BuilderStatus.IDLE

    # строитель начинает следовать зи игроком после нажатия клавиши F
    def start_following(self, player_center_x: float) -> None:
        if abs(player_center_x - self.center_x) <= self.distance_from_player:
            self.status = BuilderStatus.FOLLOWING

    # постоянная функция, вызывается когда строитель следует за пользователем
    def _follow_the_player(self, player_center_x: float) -> None:
        if abs(player_center_x - self.center_x) <= self.distance_from_player - 100:
            self.change_x = 0.0
        else:
            if player_center_x > self.center_x:
                self.change_x = self.movement_speed
            elif player_center_x < self.center_x:
                self.change_x = -self.movement_speed

    # функция постройки здания строителем
    def _build_construction(self, delta_time: float) -> None | WallEntity:
        if abs(self.center_x - self.construction_point.center_x) >= 15.0:
            if self.construction_point.center_x > self.center_x:
                self.change_x = self.movement_speed
            else:
                self.change_x = -self.movement_speed
            return None
        else:
            self.change_x = 0.0
            if self.building_time >= self.construction_point.time_of_construction:
                wall = WallEntity(self.construction_point.center_x, self.construction_point.initial_y)
                wall.bottom = self.construction_point.initial_y
                self.building_time = 0.0
                self.status = BuilderStatus.FOLLOWING
                self.construction_point = None
                return wall
            else:
                self.building_time += delta_time
                return None

    # функция отвечающая за постоянное обновление действий строителя
    def update_builder(self, player_center_x: float, delta_time: float) -> None | WallEntity:
        if self.status == BuilderStatus.FOLLOWING:
            self._follow_the_player(player_center_x)
        elif self.status == BuilderStatus.BUILDING:
            construction_result = self._build_construction(delta_time)
            if construction_result:
                return construction_result
        return None


