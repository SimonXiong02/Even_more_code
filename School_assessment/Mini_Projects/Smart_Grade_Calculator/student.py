# This program adds a new student's record into the student
from score import calculate_average

student_list = {
    "Xanru":{"English":[90, 80, 75], "Math":[87, 85, 90], "Science":[89, 88], "PE":[60, 80]},
    "Jayden":{"English":[95, 78, 90], "Math":[80, 77, 90], "Science":[70, 89], "PE":[62, 88]},
    "Emily":{"English":[90, 88], "Math":[85, 78, 90], "Science":[80, 89], "PE":[60, 77]},
    "Nathan":{"English":[91, 90, 77], "Math":[89, 78, 90], "Science":[81, 77], "PE":[61, 88]},
    "Dale":{"English":[92, 90, 88], "Math":[88, 90, 89], "Science":[82, 84], "PE":[65, 70]},
    "Fia":{"English":[94, 78, 90], "Math":[90, 88, 89], "Science":[83, 88], "PE":[59, 67]},
    "Ethan":{"English":[82, 90, 78], "Math":[90, 92, 95], "Science":[91, 87], "PE":[67, 75]},
    "Xavier":{"English":[67, 70, 78], "Math":[70, 72, 78], "Science":[90, 93], "PE":[80, 85]}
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