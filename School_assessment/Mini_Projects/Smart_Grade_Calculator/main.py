# The main program
from add_student import add_grade
from student_average import calculate_average
from top_score import get_top_student
from subject_score_summary import subject_summary

students = {}

for i in range(1): # Input (amount) students here

    while True: #Checks if a integar is entered into the name
        name = str(input("Enter student name : "))
        if name.isalpha():
            break
        else:
            print("Enter letters only!")

    students[name] = {}



    for subject in ["Math", "Science", "English"]: # Subjects are listed here

        while True: # Checks if the amount of scores per subject is a number
            num_scores = input(f"How many {subject} scores for {name}? : ")
            if num_scores.isdigit():
                num_scores = int(num_scores)
                break
            else:
                print("Enter integars(numbers) only!")

        scores = []

        for j in range(num_scores): # Validate score input

            while True: # Checks if score is number
                score = input(f"Enter {subject} score {j+1} : ")
                if score.isdigit():
                    scores.append(int(score))
                    break
                else:
                    print("Score must be a integar!")


        students[name][subject] = scores



# Print student data
print("\nStudent Data : ")
print(students)

# Print Top Student
print("\nTop Student : ", get_top_student(students))

# Print Student result summary
subject_summary(students, "Math", "English", "Science")