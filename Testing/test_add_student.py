#This program adds a new student's record into the student
import student_grades
import unittest

class TestAddStudent(unittest.TestCase):

    def test_add_grade(name, subject, score):
        #If student doesn't exist, create them
        if name not in student_grades.score_data:
            student_grades.score_data[name] = {}

        #If student doesn't exist, create a new record
        if subject not in student_grades.score_data[name]:
            student_grades.score_data[name][subject] = []

        student_grades.score_data[name][subject].append(score)

    def test_calculate_average(name):
        if name not in student_grades.score_data:
            return None

        total = 0
        count = 0

        for subject in student_grades.score_data[name]:
            for score in student_grades.score_data[name][subject]:
                total += score
                count += 1

        if count == 0:
            return 0

        return total / count


if __name__ == "__main__":
    unittest.main()