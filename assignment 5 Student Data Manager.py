students = {}
for i in range(5):
    name = input(f"Enter name of student {i+1}: ")
    marks = int(input(f"Enter marks of {name}: "))
    students[name] = marks
topper = max(students, key=students.get)
top_marks = students[topper]
average = sum(students.values()) / len(students)
print("\n--- Student Grades ---")
for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "F"
    
    print(f"{name}: {marks} → Grade {grade}")
print("\nTopper:", topper, "-", top_marks)
print("Class Average:", round(average, 2))
