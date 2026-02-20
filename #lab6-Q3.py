#lab6-Q3
students = {}
for i in range(3):
    name = input("Enter student name: ")
    score = float(input("Enter score: "))
    students[name] = score

print("All students:", students)

highest_student = max(students, key=students.get)
print("Student with highest score:", highest_student, ":", students[highest_student])
