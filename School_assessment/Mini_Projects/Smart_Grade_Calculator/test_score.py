import unittest

# from Smart_Grade_Calculator import student
import student
import score
from student import *
from score import *

class Test_Student_Score(unittest.TestCase):
    def setUp(self):
        self.student_list = student.student_list

    def tearDown(self):
        self.student_list = None

    def test_xanru_math_grades(self):
        # This test make sures to check that Xanru's math scores are correct
        self.assertEqual(self.student_list["Xanru"]["Math"], [87, 85, 90])

    def test_xanru_math_grades_average(self):
        # This test make sures Xanru's average score is correct
        self.assertAlmostEqual(sum(self.student_list["Xanru"]["Math"])
            / len(self.student_list["Xanru"]["Math"]), 87.33, delta=0.01)

    def test_add_simon_digital_grade(self):
        # This test make sures no Simon in the student_list
        self.assertNotIn("Simon", self.student_list)
        # This test make sures to add Simon in the list and DIP score: 80
        add_grade("Simon", "DIP", 80)
        self.assertIn("Simon", self.student_list)
        self.assertEqual(self.student_list["Simon"]["DIP"], [80])

        self.assertEqual(add_grade("Simon", "DIP", "56m"), False)
        self.assertEqual(self.student_list["Simon"]["DIP"], [80])

        # This test make sures to add a another score: 85, so now his score should be 80 and 85.
        add_grade("Simon", "DIP", 85)
        self.assertIn("Simon", self.student_list)
        self.assertEqual(self.student_list["Simon"]["DIP"], [80, 85])

    def test_jayden_english_grades(self):
        # This test make sures to check that Jayden's english scores are correct
        self.assertEqual(self.student_list["Jayden"]["English"], [95, 78, 90])

    def test_jayden_english_grades_average(self):
        # This test make sures Jayden's average score is correct
        self.assertAlmostEqual(sum(self.student_list["Jayden"]["English"])
            / len(self.student_list["Jayden"]["English"]), 87.67, delta=0.01)

    def test_add_1000_students(self):
        inital_list_len = len(student_list)

        # add 1000 students
        for student_id in range(0, 1000):
            add_grade("student" + str(student_id), "Cooking", student_id % 100)

        current_list_len = len(student_list)

        self.assertEqual(inital_list_len + 1000 ,current_list_len)
        self.assertEqual(self.student_list["student999"]["Cooking"], [99])

    def test_check_function(self):
        self.assertEqual(utility.check_score("80"), True)
        self.assertEqual(utility.check_score("80m"), False)



if __name__ == "__main__":
    unittest.main()