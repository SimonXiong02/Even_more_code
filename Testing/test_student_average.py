import unittest

class TestCalculateAverage(unittest.TestCase):

    def test_calculate_average(students, name):

        if name not in students:
            return None

        total = 0
        count = 0

        for subject in students[name]:
            for score in students[name][subject]:
                total += score
                count += 1

        if count == 0:
            return 0

        return total / count

if __name__ == "__main__":
    unittest.main()