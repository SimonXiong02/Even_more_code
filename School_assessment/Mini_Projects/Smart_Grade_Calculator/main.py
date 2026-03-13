# The main program
from student import add_grade
from student import get_top_student
from score import calculate_average
from score import subject_summary

from student import students_list

student_index = 0
get_top_student.highest_average_score = 0

def subject_loop(options):
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    print("")

def answer_score(current_subject, subject_len):
    while True:
        subject = input("Enter subject score : ").strip()

        if not subject.isdigit():
            print("Your input is not valid! Numbers Only!")
            continue

        subject = int(subject)

        if subject < 1 or subject > subject_len:
            print(f"Your input is not valid! Only accepts [-1{subject_len}].")
            continue

        if subject - 1 == current_subject["Good"]:
            print("\n")
            get_top_student.highest_average_score += 1
        else:
            print("Incorrect input!\n")
            break

def main_loop():
    for index, student_name in enumerate(students_list, start=1):

        person = students_list[student_name]
        print(f"{index}. {student_name}")
        option_list = person["options"]
        subject_loop(option_list)
        answer_score(person, len(option_list))


main_loop()
subject_summary(students_list, subject_loop)
