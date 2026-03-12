# The main program
from add_student import add_grade
from student_average import calculate_average
from top_score import get_top_student
from subject_score_summary import subject_summary

students = {}

for i in range(1): # Input (amount) students here
    name = input("Enter student name : ")

    math = int(input("Math score : "))
    science = int(input("Science score : "))
    english = int(input("English score : "))

    # Subjects are listed here
    add_grade(students, name, "Math", math)
    add_grade(students, name, "Science", science)
    add_grade(students, name, "English", english)

# Print Top Student
print("\nTop Student : ", get_top_student(students))

# Print Student result summary
subject_summary(students, "Math")