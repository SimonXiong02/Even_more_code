# The main program
from student import add_grade
from student import get_top_student
from score import calculate_average
from score import subject_summary

from student import student_list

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
def show_student(students_name, subjects):
    print("\nStudent : ", students_name)

    display_subjects(list(subjects.keys()))

    choice = get_user_choice(len(subjects))

    subject_name = list(subjects.keys())[choice - 1]

    print("Scores : ", subjects[subject_name])
    print("Average : ", calculate_average({students_name: subjects}, students_name))

# Main Loop
def main_loop():
    print("--- Student Smart Grade Calculator ---")

    for students_name, subjects in student_list.items():
        show_student(students_name, subjects)

        print("\n--- Class Results ---")
        print("Top Student : ", get_top_student(student_list))

        subject = input("Enter subject for summary : ")
        subject_summary(student_list, subject)

main_loop()