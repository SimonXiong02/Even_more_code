#This program calculates the student with the highest marks as a top student
from student_average import calculate_average
import unittest

class TestGetTopStudent(unittest.TestCase):

    def test_get_top_student(students):

        top_student = None
        highest_average_score = 0

        for student in students:
            average_score = calculate_average(students, student)

            if average_score is not None and average_score > highest_average_score:
                highest_average_score = average_score
                top_student = student

        return top_student

if __name__ == "__main__":
    unittest.main()