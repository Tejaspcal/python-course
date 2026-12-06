print("Welcome to the Student Grade Book!")
grades ={"Alice": 100, "Bob": 95, "Charlie": 90, "David": 85, "Evan": 70}

class_average = sum(grades.values()) / len(grades)
print("Class average:", class_average)

top_name = "Alice"
top_score = grades[top_name]

lookup = str(input("Enter a student's name to check their grade: "))
print(f"{lookup}'s grade is: {grades.get(lookup, 'Not found')}")