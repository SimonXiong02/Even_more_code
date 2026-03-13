# This program adds a new student's record into the student
from score import calculate_average

students_list = {
    "name":"Xanru"
    "subject":["English"]

}

def add_grade(students, name, subject, score):
    # If student doesn't exist, create them
    if name not in students:
        students[name] = {}

    # If student doesn't exist, create a new record
    if subject not in students[name]:
        students[name][subject] = []

    students[name][subject].append(score)


def get_top_student(students):

    top_student = None
    highest_average_score = 0

    for student in students:
        average_score = calculate_average(students, student)

        if average_score is not None and average_score > highest_average_score:
            highest_average_score = average_score
            top_student = student

    return top_student