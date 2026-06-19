students = []


def check_score(score):
    if 0 <= score <= 100:
        if score >= 80:
            return "Excellent"
        elif score >= 50:
            return "Pass"
        else:
            return "Fail"
    return "Invalid Score"


def prompt_int(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if min_value is not None and value < min_value:
            print(f"Please enter a value >= {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Please enter a value <= {max_value}.")
            continue
        return value


num_students = prompt_int("Enter the number of students:\n", min_value=0)

for i in range(num_students):
    print("\nStudent", i + 1)

    name = input("Enter student name: ").strip()
    age = prompt_int("Enter age:\n", min_value=0)

    subject_count = prompt_int("Enter the number of subjects:\n", min_value=1)
    total_marks = 0

    for j in range(subject_count):
        subject_score = prompt_int(
            f"Enter marks for subject {j + 1} (out of 100):\n",
            min_value=0,
            max_value=100
        )
        total_marks += subject_score

    percentage = (total_marks / (subject_count * 100)) * 100
    score = percentage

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
invalid = 0

print("\nStudents Records:")

for student in students:
    result = check_score(student["score"])

    if result == "Pass":
        passed += 1
    elif result == "Fail":
        failed += 1
    elif result == "Excellent":
        excellent += 1
    else:
        invalid += 1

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
print("Invalid scores:", invalid)