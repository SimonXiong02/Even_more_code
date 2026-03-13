# This is a unittest of the score module
import unittest

# This program calculates the average score of each students subject

class Test

def calculate_average(students, name):

    if name not in students:
        return None

    total = 0
    count = 0

    for subject in students[name]:
        for score in students[name][subject]:
            total += score
            count += 1

    if count == 0:
        return 0

    return total / count



def subject_summary(students, subject):

    total = 0
    count = 0

    for student in students:
        if subject in students[student]:
            for score in students[student][subject]:
                total += score
                count += 1

    if count == 0:
        print("There is no score for this subject.")
    else:
        print("Average for", subject, "=", total / count)