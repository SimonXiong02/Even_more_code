#This program calculates the average score of each students subject
import student_grades


def calculate_average(name):
    if name not in student_grades.score_data:
        return None

    total = 0
    count = 0

    for subject in student_grades.score_data[name]:
        for score in student_grades.score_data[name][subject]:
            total += score
            count += 1

    if count == 0:
        return 0

    return total / count