#This program calculates the overall score of each student and the student with the highest score.
import student_grades


def get_top_student():
    top_student = None
    highest_average = 0

    for student in student_grades.score_data:
        avg = calculate_average(student)

        if avg is not None and avg > highest_average:
            highest_average = avg
            top_student = student

        return top_student


def subject_summary(subject):
    total = 0
    count = 0

    for student in student_grades.score_data:
        if subject in student_grades.score_data[student]:
            for score in student_grades.score_data[student][subject]:
                total += score
                count += 1


    if count == 0:
        print("No scores for this subject.")
    else:
        print("Average for", subject, "=", total / count)