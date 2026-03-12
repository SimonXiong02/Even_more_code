# This program calculates a specific student score summary on all subjects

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