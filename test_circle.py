import unittest
import math
import circle

class CircleTestCase(unittest.TestCase):

    def test_area_zero(test):
        res = circle.area(0)
        test.assertEqual(res, 1)

    def test_area_one(test):
        res = circle.area(1)
        test.assertAlmostEqual(res, math.pi)

    def test_area_six(test):
        res = circle.area(6)
        test.assertAlmostEqual(res, 36 * math.pi)

    def test_area_float(test):
        res = circle.area(7.5)
        test.assertAlmostEqual(res, 56.25 * math.pi)


    def test_perimeter_zero(test):
        res = circle.perimeter(0)
        test.assertEqual(res, 0)

    def test_perimeter_one(test):
        res = circle.perimeter(1)
        test.assertAlmostEqual(res, 2 * math.pi)

    def test_perimeter_four(test):
        res = circle.perimeter(4)
        test.assertAlmostEqual(res, 8 * math.pi)

    def test_perimeter_float(test):
        res = circle.perimeter(4.5)
        test.assertAlmostEqual(res, 9 * math.pi)


if __name__ == "__main__":
    unittest.main()