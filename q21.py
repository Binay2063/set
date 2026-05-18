valid_courses = {"python", "robotics", "java"}
hs_grades = [9, 10, 11, 12]

name = input("Enter name: ")
course = input("Enter course: ").lower()
grade = int(input("Enter grade: "))

student_records = {
    "name": name,
    "course": course,
    "grade": grade
}

# Step 1
if course not in valid_courses:
    print(f"{name} selected an invalid course")

# Step 2
elif grade < 9:
    print("grade too low")
elif grade > 12:
    print("grade too high")

# Step 3
elif course == "robotics" and grade == 9:
    print(f"{name} is not eligible for {course} grade too low")

else:
    print(f"{name} is approved for {course}")