import arcade
import math


class MovementComponent:
    """
    Компонент, отвечающий за передвижение сущности по игровому экрану
    В качестве аргументов принимает параметр speed, отвечающий за скорость передвижения
    """

    def __init__(self, speed: float):
        self.speed = speed

    def move(self, entity: arcade.Sprite, direction_x: float,
            direction_y: float, delta_time: float) -> None:
        """
        Функция перемещения сущности в пространстве.
        :param entity: Принимает сущность. Например, player
        :param direction_x: Направление по оси x
        :param direction_y: Направление по оси y
        :param delta_time: Время, прошедшее с предыдущего обновления игрового цикла
        :return: Функция устанавливает новое положение сущности в пространстве
        """

        # метод из библиотеки math, который поправляет ускорение при движении по диагонали
        direction_length = math.hypot(direction_x, direction_y)

        if direction_length > 0:
            direction_x /= direction_length
            direction_y /= direction_length

        entity.center_x += direction_x * self.speed * delta_time
        entity.center_y += direction_y * self.speed * delta_time