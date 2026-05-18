grades = {"Ram": 92, "Sita": 88}
student_name = input("Enter student name:  ")
if student_name in grades:
    if student_name == "Ram":
        print(grades["Ram"])
    elif student_name == "Sita":
        print(grades["Sita"])
    else:
        print("Grades is not available ")
else:
    print("Grades is not available ")
