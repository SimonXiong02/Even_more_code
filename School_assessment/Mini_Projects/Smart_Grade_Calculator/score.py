# This program calculates the average score of each students subject

def calculate_average(scores):

    return sum(scores) / len(scores)

def subject_summary(students, subject):

    total = 0
    count = 0

    for student in students.values():
        if subject in students:
            total += sum(subject[subject])
            count += len(subject[subject])

    if count == 0:
        print("No scores for this and other subjects.")
    else:
        print(f"{subject} class average:", round(total / count, 2))