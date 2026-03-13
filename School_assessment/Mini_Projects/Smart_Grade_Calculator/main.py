# The main program
from student import add_grade
from student import get_top_student
# from student import add_grade_ex
from student import student_list
import student
from score import calculate_average
from score import subject_summary
import score


# Show student info
def show_student(name, subjects):
    print("\nStudent : ", name)
    print("--------------------------")
    for subject, scores in subjects.items():

        average = calculate_average(scores)
        print(f"{subject} Scores: {scores} Average: {round(average, 2)}")

# Main Loop
def main_loop():
    print("*** Student Grade Report ***")
    top_student = get_top_student(student_list)

    # Print all student except the top
    for student, subjects in student_list.items():
        if student != top_student:
            show_student(student, subjects)

    subject = input("\nPress enter to reveal the top student:\n")
    print("\n*** TOP STUDENT ***")
    show_student(top_student, student_list[top_student])

    subject_summary(student_list, subject)



# add_grade(student_list, "Simon", "English", 85)
# add_grade(student_list, "Simon", "English", 85)

# add_grade_ex("Simon", "English", 85)
# add_grade_ex("Simon", "English", 90)
# add_grade_ex("Simon", "Math", 79)
# add_grade_ex("Simon", "Math", 86)

# print(student.student_list)


main_loop()