student = {}
count = int(input("How many students? (at least 3): "))
while count < 3:
    print("Please enter at least 3 students.")
    count = int(input("How many students? (at least 3): "))

for i in range(count):
    name = input("Enter student name: ")
    grades = []
    for j in range(3):
        grade = int(input(f"Enter grade {j+1} for {name}: "))
        grades.append(grade)
    student[name] = grades

print()
print("Averages:")

highest_name = ""
highest_average = -1.0

for student_name, grade_list in student.items():
    average = sum(grade_list) / len(grade_list)
    print(f"{student_name}: {average:.2f}")
    if average > highest_average:
        highest_average = average
        highest_name = student_name

print()
print(f"Highest average: {highest_name} with {highest_average:.2f}")