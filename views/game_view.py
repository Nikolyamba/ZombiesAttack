import math
import arcade
from arcade import XYWH
from entities.builder_entity import BuilderEntity, BuilderStatus
from entities.bullet import BulletEntity
from entities.player_entity import PlayerEntity
from entities.wall_entity import WallEntity
from entities.zombie_entity import ZombieEntity
from points.wall_point_construction import WallPointConstruction


class GameView(arcade.View):
    """
    Основной класс игрового представления.

    Отвечает за отображение игрового экрана,
    обработку действий пользователя и игровую логику.
    """

    def __init__(self):
        super().__init__()

        # Устанавливаем цвет фона игрового экрана
        self.background_color = arcade.color.AERO_BLUE
        self.game_view_width = 5000
        self.game_view_height = 1080

        self.camera = arcade.Camera2D()
        self.gui_camera = arcade.Camera2D()

        self.sprite_list = arcade.SpriteList()

        self.player = PlayerEntity()

        # hud
        self.hud_player_hp = None
        self.hud_zombie_values = None

        self.zombie_spawn_timer = 0.0

        self.zombie_list: list[ZombieEntity] = []
        self.bullet_list: list[BulletEntity] = []
        self.npc_builder_list: list[BuilderEntity] = []
        self.points_construction_list: list[WallPointConstruction] = []
        self.wall_list: list[WallEntity] = []

        # Если в игре используются списки спрайтов,
        # их можно создать здесь и изначально присвоить None

    def reset(self):
        """
        Сбрасывает игру до начального состояния.

        Здесь можно выполнить все необходимые действия
        для перезапуска игры.
        """
        pass

    def setup(self):
        """ Настройка игры и инициализация переменных. """

        footer_texture = arcade.load_texture(file_path="assets/footer/footer.png")

        needed_footer_texture_value = math.ceil(self.game_view_width / footer_texture.width)

        for width in range(1, needed_footer_texture_value + 1):
            footer = arcade.Sprite(
                path_or_texture=footer_texture,
                center_x=(footer_texture.width * width) - (footer_texture.width / 2),
                center_y=footer_texture.height // 2,
            )
            self.sprite_list.append(footer)

        self.sprite_list.append(self.player)

        self.hud_player_hp = arcade.load_texture(file_path="assets/hud/heart.png")
        self.hud_zombie_values = arcade.load_texture(file_path="assets/hud/zombie_head.png")

        arcade.resources.load_kenney_fonts()

        wall_point_construction = WallPointConstruction(center_x=3000, center_y=128)
        self.sprite_list.append(wall_point_construction)
        self.points_construction_list.append(wall_point_construction)

    def on_draw(self):
        """
        Отвечает за отрисовку игрового экрана.

        Вызывается Arcade при необходимости отрисовать кадр.
        """

        # Очищаем экран перед началом отрисовки.
        # Это удаляет изображение предыдущего кадра
        # и заполняет экран установленным цветом фона.
        self.clear()

        # Здесь вызывается отрисовка всех списков спрайтов,
        # которые должны отображаться на экране.
        self.camera.use()

        self.sprite_list.draw()

        self.gui_camera.use()

        arcade.draw_texture_rect(self.hud_player_hp, XYWH(50, 1000, self.hud_player_hp.width, self.hud_player_hp.height))
        arcade.draw_text(
            text=str(self.player.hp),
            x=120,
            y=1000,
            color=arcade.color.BLACK,
            font_size=32,
            font_name="Kenney Pixel"
        )
        arcade.draw_texture_rect(self.hud_zombie_values, XYWH(50, 900, self.hud_zombie_values.width, self.hud_zombie_values.height))
        arcade.draw_text(
            text=str(len(self.zombie_list)),
            x=120,
            y=900,
            color=arcade.color.BLACK,
            font_size=32,
            font_name="Kenney Pixel"
        )

    def on_update(self, delta_time):
        """
        Отвечает за обновление игрового состояния.

        Здесь размещается игровая логика:
        перемещение персонажей, обработка столкновений,
        действия противников и другие игровые процессы.

        delta_time — время, прошедшее с момента предыдущего обновления.
        """
        self.sprite_list.update(delta_time)

        self.zombie_spawn_timer += delta_time

        # блок кода отвечающий за следование камеры за игроком
        self.camera.position = (self.player.center_x, 240)

        self.player.check_world_boundaries(self.game_view_width)

        # ТОЧКИ НА КАРТЕ
        # блок кода отвечающий за приближение игрока к точке постройки,
        # а также за её анимацию
        for wall_point_construction in self.points_construction_list:
            wall_point_construction.update_visibility(self.player.center_x)
            wall_point_construction.update_point_animation(delta_time)

        for wall in self.wall_list.copy():
            if wall.is_destroying:
                self.wall_list.remove(wall)
                self.sprite_list.remove(wall)
                continue

        # блок кода отвечающий за логику строителя
        for builder in self.npc_builder_list:
            is_built = builder.update_builder(self.player.center_x, delta_time)
            if is_built:
                self.wall_list.append(is_built)
                self.sprite_list.append(is_built)

        # блок кода отвечающий за взаимодействие пули и зомби
        for bullet in self.bullet_list.copy():
            for zombie in self.zombie_list.copy():
                if arcade.check_for_collision(zombie, bullet):
                    zombie.take_damage(bullet.damage)
                    if zombie.hp <= 0.0:
                        self.zombie_list.remove(zombie)
                        self.sprite_list.remove(zombie)
                    self.sprite_list.remove(bullet)
                    self.bullet_list.remove(bullet)
                    break

        # блок кода отвечающий за время жизни пули
        for bullet in self.bullet_list.copy():
            bullet.moving_to_direction()
            if bullet.is_bullet_lifetime_expired(delta_time):
                self.bullet_list.remove(bullet)
                self.sprite_list.remove(bullet)

        # блок кода отвечающий за поведение зомби
        for zombie in self.zombie_list.copy():
            if zombie.is_destroying:
                self.zombie_list.remove(zombie)
                self.sprite_list.remove(zombie)
                continue

            zombie.target = self.player

            if self.wall_list:

                nearest_wall = None

                for wall in self.wall_list.copy():

                    if (zombie.center_x > wall.center_x > self.player.center_x or
                            zombie.center_x < wall.center_x < self.player.center_x):

                        if not nearest_wall:
                            nearest_wall = wall
                        else:
                            if abs(zombie.center_x - wall.center_x) < abs(zombie.center_x - nearest_wall.center_x):
                                nearest_wall = wall

                if nearest_wall:
                    zombie.target = nearest_wall

            zombie.update_zombie(self.player, delta_time)

        # if self.zombie_spawn_timer >= 10.0:
        #     zombie_entity = ZombieEntity.zombie_spawn()
        #     self.sprite_list.append(zombie_entity)
        #     self.zombie_list.append(zombie_entity)
        #     self.zombie_spawn_timer = 0.0

    def on_key_press(self, key, key_modifiers) -> None:
        """
        Вызывается при нажатии клавиши на клавиатуре.

        key — код нажатой клавиши.
        key_modifiers — дополнительные клавиши-модификаторы
        (Shift, Ctrl, Alt и другие).
        """
        if key == arcade.key.D:
            self.player.change_x = self.player.movement_speed
            self.player.direction = 1

        if key == arcade.key.A:
            self.player.change_x = -self.player.movement_speed
            self.player.direction = -1

        if key == arcade.key.SPACE:
            bullet = BulletEntity(self.player.center_x + 10, self.player.center_y, self.player.direction)
            self.sprite_list.append(bullet)
            self.bullet_list.append(bullet)

        if key == arcade.key.B:
            builder = BuilderEntity(self.player.center_x, self.player.center_y)
            self.sprite_list.append(builder)
            self.npc_builder_list.append(builder)

        if key == arcade.key.F:
            for builder in self.npc_builder_list:
                builder.start_following(self.player.center_x)

        if key == arcade.key.Y:
            for construction_point in self.points_construction_list:
                if construction_point.is_visible:
                    for builder in self.npc_builder_list:
                        if builder.status == BuilderStatus.FOLLOWING:
                            builder.status = BuilderStatus.BUILDING
                            builder.construction_point = construction_point
                            construction_point.is_visible = False
                            return

        if key == arcade.key.Z:
            zombie_entity = ZombieEntity.zombie_spawn()
            self.sprite_list.append(zombie_entity)
            self.zombie_list.append(zombie_entity)

    def on_key_release(self, key, key_modifiers):
        """
        Вызывается, когда пользователь отпускает ранее
        нажатую клавишу на клавиатуре.

        key — код отпущенной клавиши.
        key_modifiers — дополнительные клавиши-модификаторы.
        """
        if key in (arcade.key.A, arcade.key.D):
            self.player.change_x = 0.0

    def on_mouse_motion(self, x, y, delta_x, delta_y):
        """
        Вызывается при перемещении курсора мыши.

        x, y — текущие координаты курсора.
        delta_x, delta_y — изменение координат курсора
        относительно предыдущего положения.
        """
        pass

    def on_mouse_press(self, x, y, button, key_modifiers):
        """
        Вызывается при нажатии кнопки мыши.

        x, y — координаты курсора в момент нажатия.
        button — код нажатой кнопки мыши.
        key_modifiers — дополнительные клавиши-модификаторы.
        """
        pass

    def on_mouse_release(self, x, y, button, key_modifiers):
        """
        Вызывается при отпускании кнопки мыши.

        x, y — координаты курсора в момент отпускания.
        button — код отпущенной кнопки мыши.
        key_modifiers — дополнительные клавиши-модификаторы.
        """
        pass

