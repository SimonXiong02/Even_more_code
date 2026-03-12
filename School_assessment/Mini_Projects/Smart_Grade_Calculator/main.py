# The main program
from add_student import add_grade
from student_average import calculate_average
from top_score import get_top_student
from subject_score_summary import subject_summary

students = {}

for i in range(1): # Input (amount) students here
    name = input("Enter student name : ")
    students[name] = {}

    # Subjects are listed here
    for subject in ["Math", "Science", "English"]:
        scores = []
        num_scores = int(input(f"How many {subject} scores for {name}?"))

        for j in range(num_scores):
            score = int(input(f"Enter {subject} score {j+1} : "))
            scores.append(score)

        students[name][subject] = scores

# Print student data
print("\nStudent Data : ")

# Print Top Student
print("\nTop Student : ", get_top_student(students))

# Print Student result summary
subject_summary(students, "Math")