class School():
    def __init__(self, classroom, student, grade):
        self.classroom = classroom
        self.student = student
        self.grade = grade

s = School(input("Enter the classroom: "), input("Enter the student name: "), input("Enter the grade: "))


student = ('')
for i in s.student:
    student = i + student

print("The Original String = ", student[::-1])
print("\nThe Reversed String = ", student)