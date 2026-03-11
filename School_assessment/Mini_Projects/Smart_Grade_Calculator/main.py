#The main program
import student_grades, unittest


def add_grade(name, subject, score):
    #If student doesn't exist, create them
    if name not in student_grades.score_data:
        student_grades.score_data[name] = {}

    #If student doesn't exist, create a new record
    if subject not in student_grades.score_data[name]:
        student_grades.score_data[name][subject] = []

    student_grades.score_data[name][subject].append(score)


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



#Adds a new grade to a student
add_grade("Alice", "Math", 95)


print("Alice average:", calculate_average("Alice"))
print("Top student:", get_top_student())

subject_summary("Math")