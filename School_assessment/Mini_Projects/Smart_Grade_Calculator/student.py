# This program adds a new student's record into the student
import score
from score import calculate_average

import utility
from utility import *

student_list = {
    "Xanru":{"English":[90, 80, 75], "Math":[87, 85, 90], "Science":[89, 88], "PE":[60, 80]},
    "Jayden":{"English":[95, 78, 90], "Math":[80, 77, 90], "Science":[70, 89], "PE":[62, 88], "DIP":[87, 92]},
    "Emily":{"English":[90, 88], "Math":[85, 78, 90], "Science":[80, 89], "PE":[60, 77]},
    "Nathan":{"English":[91, 90, 77], "Math":[89, 78, 90], "Science":[81, 77], "PE":[61, 88], "DIP":[91, 80, 79]},
    "Dale":{"English":[92, 90, 88], "Math":[88, 90, 89], "Science":[82, 84], "PE":[65, 70]},
    "Fia":{"English":[94, 78, 90], "Math":[90, 88, 89], "Science":[83, 88], "PE":[59, 67], "DIP":[78, 90]},
    "Ethan":{"English":[82, 90, 78], "Math":[90, 92, 95], "Science":[91, 87], "PE":[67, 75]},
    "Xavier":{"English":[67, 70, 78], "Math":[70, 72, 78], "Science":[90, 93], "PE":[80, 85], "DIP":[92, 78, 88]}
    }

def add_grade(name, subject, score):
    # Check if name, subject and score is valid or not.
    if(not(utility.check_string(name))):
        return False
    elif(not(utility.check_string(subject))):
        return False
    elif(not(utility.check_score(score))):
        return False


    # Checks if the score is less or equal than 100 and greater or equal than 0
    if score <= 100 and score >= 0:
        # If student doesn't exist, create them
        student_list.setdefault(name, {})

        # If student doesn't exist, create a new record
        student_list[name].setdefault(subject, [])
        student_list[name][subject].append(score)
    else:
        print("Score invalid, must be within [0,100]")
        return False

    return True

def get_top_student(students):

    for student in students:
        if(not(utility.check_string(student))):
            return ""

    top_student = None
    highest_average_score = 0

    for student, subjects in students.items():

        total = 0
        count = 0

        for scores in subjects.values():
            total += sum(scores)
            count += len(scores)

        average_score = total / count

        if average_score > highest_average_score:
            highest_average_score = average_score
            top_student = student

    return top_student