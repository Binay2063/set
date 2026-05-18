class_list = ['ram', 'laxman', 'sita']
class_list2=set(class_list)
new_student = input("Enter your name:  ")
if not new_student in class_list:
    class_list2.add(new_student)
    print(class_list2)
else:
    print("They are already on the list")