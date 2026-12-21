class student:
    _schoolname = "XYZ School"
    def __init__(self, name, age):
        self.name = name

    def display(self):
        print('This is private method.')

std=student("Bill", 25)
print(std._schoolname)