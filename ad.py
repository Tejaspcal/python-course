name1 = [1,2,3]
name2 = [4,5,6]
result = map(lambda x, y: x + y, name1, name2)
print("Add of two lists:")
print(list(result))

numbers = [1, 2, 3, 4, 5]
def sq(n):
    return n * n
squared_numbers = list(map(sq, numbers))
print("Square of numbers:")
print(squared_numbers)