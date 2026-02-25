import numpy as np
import random as random


class PolygoneMonteKarlo:
    """
    Класс для оценки площади многоугольника методом Монте-Карло.
    Генерирует случайные точки в прямоугольнике и считает, сколько из них попало в круг.
    """

    def __init__(self):
        """
            Инициализация параметров.

            Переменные на вход:
            a: длина прямоугольника
            b: ширина прямоугольника
            vertices: массив, содержащий координаты вершин
            value: массив площадей
            num_points: количество точек внутри прямоугольника
            num_exp: количество экспериментов
        """

        self.a = None
        self.b = None
        self.vertices = []
        self.value = []
        self.num_points = 10000
        self.num_exp = 10

    def get_user_input(self):
        """
        Получает от пользователя размеры прямоугольника и вершины многоугольника
        """

        while True:
            self.a, self.b = self.input_rect_size()
            self.vertices = self.input_polygon_points()
            if self.check_polygon_in_rect(self.vertices, self.a, self.b):
                break
            else:
                print("Повторите ввод заново...\n")

    @staticmethod
    def input_polygon_points():
        """
        Запрашивает у пользователя координаты вершин многоугольника

        Переменные на выход:
        vertices: [(x1,y1), (x2,y2), ...] - вершины многоугольника
        """

        while True:
            try:
                num_polygon_points = int(input("Введите количество вершин "))
                if num_polygon_points < 3:
                    print("Error: мало вершин")
                    continue
                break
            except ValueError:
                print("Error: int пожалуйста")

        vertices = []

        for i in range(num_polygon_points):
            while True:
                try:
                    print(f"Вершина {i + 1}")
                    x = float(input(" x = "))
                    y = float(input(" y = "))
                    vertices.append([x, y])
                    break
                except ValueError:
                    print("Error: ну хотя бы int")

        return vertices

        @staticmethod
    def input_rect_size():
        """
        Запрашивает у пользователя размеры прямоугольника

        Переменные на выход:
        a: длина прямоугольника
        b: высота прямоугольника
        """

        while True:
            try:
                a = float(input("Введите длину прямоугольника: "))
                b = float(input("Введите высоту прямоугольника: "))
                if a <= 0 or b <= 0:
                    print("Error: размеры должны быть положительными")
                    continue
                break
            except ValueError:
                print("Error: введите числа")

        return a, b
        
    @staticmethod
    def crossing_check(point, polygon_points):
        """
            Проверяет, лежит ли точка внутри многоугольника методом луча

            Переменные на вход:
            point: (x, y) - координаты проверяемой точки
            polygon_points: [(x1,y1), (x2,y2), ...] - вершины многоугольника

            Переменные на выход:
            inside: True если точка внутри, False если снаружи
        """

        inside = False
        x, y = point
        n = len(polygon_points)

        for i in range(n):
            x1, y1 = polygon_points[i]
            x2, y2 = polygon_points[(i + 1) % n]

            if (y1 > y) != (y2 > y):
                x_crossing = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                if x_crossing > x:
                    inside = not inside

        return inside

    def monte_karlo_ray(self, a, b, vertices, num_points):
        n = 0
        """
            Считает площадь многоугольника методом Монте-Карло

            Переменные на вход:
            a: длина прямоугольника
            b: ширина прямоугольника
            vertices: [(x1,y1), (x2,y2), ...] - вершины многоугольника
            num_points: количество случайных точек

            Переменные на выход:
            s: площадь многоугольника
        """

        for i in range(num_points):
            x = a * random.random()
            y = b * random.random()
            point = (x, y)

            if self.crossing_check(point, vertices):
                n += 1

        s = (n / num_points) * a * b
        return s


    @staticmethod
    def check_polygon_in_rect(vertices, a, b):
        """
        Проверяет, все ли вершины многоугольника внутри прямоугольника

        Переменные на вход:
        vertices: [(x1,y1), (x2,y2), ...] - вершины многоугольника
        a: длина прямоугольника
        b: высота прямоугольника

        Переменные на выход:
        True если все вершины внутри, False если есть вершина вне прямоугольника
        """

        for i in range(len(vertices)):
            x, y = vertices[i]
            if x < 0 or x > a or y < 0 or y > b:
                print(f"\nError: Вершина {i + 1} ({x}, {y}) вне прямоугольника")
                return False
        return True

    @staticmethod
    def exp_and_var(value):
        """
        Считает математическое ожидание и дисперсию массива значений

        Переменные на вход:
        value: массив значений для статистической обработки

        Переменные на выход:
        math_expectation: математическое ожидание
        variance: дисперсия
        """

        value_array = np.array(value)
        math_expectation = np.mean(value_array)
        variance = np.var(value_array)
        return math_expectation, variance

    def run_exp(self):
        """
        Запускает эксперименты для оценки площади
        """

        self.value = []
        for j in range(self.num_exp):
            s = self.monte_karlo_ray(self.a, self.b, self.vertices, self.num_points)
            self.value.append(s)

            print(f"Опыт {j + 1:2d}: площадь = {s:8.4f}")
