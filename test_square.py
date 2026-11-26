import unittest
import square

class SquareTestCase(unittest.TestCase):

    def test_area_zero(test):
        res = square.area(0)
        test.assertEqual(res, 0)

    def test_area_one(test):
        res = square.area(1)
        test.assertEqual(res, 1)

    def test_area_five(test):
        res = square.area(5)
        test.assertEqual(res, 25)

    def test_area_float(test):
        res = square.area(4.5)
        test.assertAlmostEqual(res, 20.25)


    def test_perimeter_zero(test):
        res = square.perimeter(0)
        test.assertEqual(res, 0)

    def test_perimeter_one(test):
        res = square.perimeter(1)
        test.assertEqual(res, 4)

    def test_perimeter_five(test):
        res = square.perimeter(5)
        test.assertEqual(res, 20)

    def test_perimeter_float(test):
        res = square.perimeter(3.5)
        test.assertAlmostEqual(res, 14.0)


if __name__ == "__main__":
    unittest.main()