import unittest
import data

class TestExample1(unittest.TestCase):
    def setUp(self):
        self.data = data.grades_data

    def tearDown(self):
        self.data = None

    def test_alice_math_grades(self):
        self.assertEqual(self.data["Alice"]["Math"], [85, 90, 78])

    def test_alice_math_grades_average(self):
        self.assertAlmostEqual(sum(self.data["Alice"]["Math"])
            / len(self.data["Alice"]["Math"]), 84.33, delta=0.01)

if __name__ == '__main__':
    unittest.main()
