# This program adds a new student's record into the student


def add_grade(students, name, subject, score):
    # If student doesn't exist, create them
    if name not in students:
        students[name] = {}

    # If student doesn't exist, create a new record
    if subject not in students[name]:
        students[name][subject] = []

    students[name][subject].append(score)