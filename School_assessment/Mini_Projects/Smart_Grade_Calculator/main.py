# The main program
from student import add_grade
from student import get_top_student
# from student import add_grade_ex
from student import student_list
import student
from score import calculate_average
from score import subject_summary
import score

# Displays the subjects
def display_subjects(subjects):

    print("Subjects : ")
    for i, subject in enumerate(subjects, start=1):
        print(f"{i}. {subject}")
    print("")

# Gets valid user requests
def get_user_choice(max_option):
    while True:
        choice = input("Choose a subject number : ").strip()
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= max_option:
                return choice

        print(f"Invalid input. Enter a number between 1 and {max_option}.")

# Show student info
def show_student(student_name, subjects):
    print("Student : ", student_name)
    print("--------------------------")
    for subject, scores in subjects.items():
        print(subject, ":", scores)

    average = calculate_average({student_name : subjects}, student_name)
    print("Total Average Score : ", round(average, 2))
    print("")

def print_subject_averages(student_list):
    for student, subjects in student_list.items():
        print("\nStudent:", student)
        print("--------------------")

        for subject, scores in subjects.items():
            average = sum(scores) / len(scores)
            print(f"{subject} average: {round(average, 2)}")

# Main Loop
def main_loop():
    print("*** Subject Total Average Per Student ***")
    top_student = get_top_student(student_list)

    # Print all student except the top
    for student_name, subjects in student_list.items():
        if student_name != top_student:
            show_student(student_name, subjects)

    print("\n*** Subject Averages Per Student ***")
    print_subject_averages(student_list)

    subject = input("Press enter to reveal the top student:\n")
    print("*** TOP STUDENT ***")
    show_student(top_student, student_list[top_student])


# add_grade(student_list, "Simon", "English", 85)
# add_grade(student_list, "Simon", "English", 85)

# add_grade_ex("Simon", "English", 85)
# add_grade_ex("Simon", "English", 90)
# add_grade_ex("Simon", "Math", 79)
# add_grade_ex("Simon", "Math", 86)

# print(student.student_list)


main_loop()