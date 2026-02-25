import unittest
from polygone import PolygoneMonteKarlo


class TestPolygoneMonteKarlo(unittest.TestCase):
    """Тестирование основных методов"""

    def test_crossing_check(self):
        """Проверка точек внутри и снаружи"""
        poly = PolygoneMonteKarlo()
        square = [[0, 0], [2, 0], [2, 2], [0, 2]]

        self.assertTrue(poly.crossing_check((1, 1), square))  # точка внутри
        self.assertFalse(poly.crossing_check((3, 3), square))  # точка снаружи

    def test_monte_karlo_square(self):
        """Монте-Карло для квадрата 2x2 (площадь 4)"""
        poly = PolygoneMonteKarlo()
        square = [[0, 0], [2, 0], [2, 2], [0, 2]]

        area = poly.monte_karlo_ray(2, 2, square, 1000)
        self.assertAlmostEqual(area, 4, delta=1)

    def test_check_vertices(self):
        """Проверка вершин в прямоугольнике"""
        poly = PolygoneMonteKarlo()
        # Все вершины внутри прямоугольника 2x2
        vertices_inside = [[0, 0], [1, 0], [1, 1], [0, 1]]
        # Одна вершина вне прямоугольника 1x1
        vertices_outside = [[0, 0], [1, 0], [2, 1], [0, 1]]

        self.assertTrue(poly.check_polygon_in_rect(vertices_inside, 2, 2))
        self.assertFalse(poly.check_polygon_in_rect(vertices_outside, 1, 1))

    def test_statistics(self):
        """Проверка среднего и дисперсии"""
        poly = PolygoneMonteKarlo()
        values = [1, 2, 3, 4, 5]

        mean, var = poly.exp_and_var(values)
        self.assertEqual(mean, 3)
        self.assertEqual(var, 2)


if __name__ == '__main__':
    unittest.main()