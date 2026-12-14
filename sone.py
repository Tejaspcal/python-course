class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("Constructor is called")
    def display(self):
        print("student name:", self.name)
        print("student marks:", self.marks)

s1 = Student("Rahul", 90)
s1.display()

del s1

print("program is completed")