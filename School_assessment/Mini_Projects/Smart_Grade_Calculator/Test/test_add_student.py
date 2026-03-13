#This program adds a new student's record into the student
import unittest
import student
import score

class TestAddGrade(unittest.TestCase):

    def setUp(self):
        student.students_list

    def test_add_grade():
        #If student doesn't exist, create them
        if name not in students:
            students[name] = {}

        #If student doesn't exist, create a new record
        if subject not in students[name]:
            students[name][subject] = []

        students[name][subject].append(score)

    def tearDown(self):
        self.widget.dispose()

if __name__ == "__main__":
    unittest.main()