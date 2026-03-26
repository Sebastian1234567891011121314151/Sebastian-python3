# ------------------------------------------------------------
# Grading System for a Quiz
# This system automates the grading process for a quiz. It includes:
# 1. Grading all students.
# 2. Calculating the class average.
# 3. Identifying the highest scorer(s).
# 4. Displaying all class results.
# ------------------------------------------------------------

# Predefined data
answer_key = ["A", "B", "B", "D"]  # Correct answers for the quiz
student_answers = {
    "John": ["A", "C", "B", "D"],
    "Jane": ["A", "B", "B", "D"],
    "Alice": ["A", "C", "C", "D"],
    "Bob": ["A", "B", "B", "D"]
}

student_marks = {}

amt_of_students = len(student_answers)
amt_of_Q = len(answer_key)
average = 0

def grading():
    student_marks.clear()
    for student, answers in student_answers.items():
        score = 0
        for i in range(len(answer_key)):
            if answers[i] == answer_key[i]:
                score += 1
        student_marks[student] = score
    print("Class Graded")
    return student_marks

def class_average():
    global average
    if student_marks:
        average = sum(student_marks.values()) / amt_of_students
        print(f"The class average is: {average:.2f}/{amt_of_Q}")

def high_score():
    highest_score = len(answer_key)
    highest_students = []
    while True:
        for student, score in student_marks.items():
            if score > highest_score:
                highest_score = score
                highest_students.append(student)
            elif score == highest_score:
                highest_students.append(student)
        if len(highest_students)==0:
            highest_score-=1
            continue
        else:
            break

    for student in highest_students:
        print(f"{student} got {highest_score}")

def display():
    for student, score in student_marks.items():
        print(f"{student} got : {score}/{amt_of_Q}")

def menu():
    
    print("----------------------")
    print("Grade Class = 1")
    print("Class Average = 2")
    print("Highest Scores = 3")
    print("Class Results = 4")
    print("End = 5")
    print("----------------------")
    while True:
        question = input("1,2,3,4,5")
        if question == "1":
            grading()
        elif question == "2":
            class_average()
        elif question == "3":
            high_score()
        elif question == "4":
            display()
        elif question == "5":
            print("bye bye")
            break
        else:
            continue

menu()