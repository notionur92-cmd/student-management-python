students = []

def check_score(score):
    if 0 <= score <= 100:
        if score >= 80:
            return "Excellent"
        elif score >= 50:
            return "Pass"
        else:
            return "Fail"
    else:
        return "Invalid Score"


num_students = int(input("Enter the number of students:\n"))

for i in range(num_students):
    print("\nStudent", i + 1)

    name = input("Enter Student name: ")
    age = int(input("Enter Age:\n"))
    score = float(input("Enter Score:\n"))
    percentage = int(input("Enter the percentage:\n"))

    student = {
        "name": name,
        "age": age,
        "score": score,
        "percentage": percentage
    }

    students.append(student)

passed = 0
failed = 0
excellent = 0

print("\nStudents Records:")

for student in students:
    result = check_score(student["score"])

    if result == "Pass":
        passed += 1
    elif result == "Fail":
        failed += 1
    elif result == "Excellent":
        excellent += 1

    print(
        "Name:", student["name"],
        "Age:", student["age"],
        "Score:", student["score"],
        "Percentage:", student["percentage"],
        "Result:", result
    )

print("\nSummary:")
print("Total Students:", num_students)
print("Passed:", passed)
print("Failed:", failed)
print("Excellent:", excellent)