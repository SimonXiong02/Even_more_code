# The main program
import student
from student import *

import score
from score import *

import utility
from utility import *

# Show student info
def show_student(name, subjects):
    print("\nStudent: ", name)
    print("--------------------------------------")

    total = 0
    count = 0

    for subject, scores in subjects.items():

        # Prints out all subject averages per student
        subject_average = calculate_average(scores)
        print(f"{subject} Scores: {scores} Average: {round(subject_average, 2)}")

        total += sum(scores)
        count += len(scores)

    # Prints out the overall average
    overall_average = total / count
    print("--------------------------------------")
    print("Overall Average:", round(overall_average, 2))

# Main Loop
def main_loop():
    print("*** Student Grade Report ***")
    top_student = get_top_student(student_list)

    # Print all student except the top
    for student, subjects in student_list.items():
        if student != top_student:
            show_student(student, subjects)

    # Prints total average score for entire class
    subject_scores = {}

    for student, subjects in student_list.items():
        for subject, scores in subjects.items():
            subject_scores.setdefault(subject, [])
            subject_scores[subject].extend(scores)

    print(utility.BLUE + "\n*** Total Average for Entire Class ***" + utility.RESET)
    print("--------------------------------------")
    for subject, scores in subject_scores.items():
        average = calculate_average(scores)
        print(subject, "average:", round(average, 2))
    print("--------------------------------------")

    # Print Top Student
    subject = input("\nPress enter to reveal the top student:\n")
    print(utility.RED + "\n*** TOP STUDENT ***" + utility.RESET)
    show_student(top_student, student_list[top_student])

    subject_summary(student_list, subject)

add_grade("Simon", "English", 85)
add_grade("Simon", "English", 100)

# print(student.student_list)

main_loop()
# print(student.student_list.items())

# subject_scores = {}

# for student, subjects in student_list.items():
    # print(student, "=>", subjects)
    # for subject, scores in subjects.items():
        # print(subject, "**", scores)

        # subject_scores.setdefault(subject, [])
        # subject_scores[subject].extend(scores)