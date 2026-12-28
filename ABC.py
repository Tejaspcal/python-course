from abc import ABC, abstractmethod


class abcClass(ABC):
    def print(self,x):
        print("Passed value:", x)

    @abstractmethod
    def my_method(self):
        print("we are inside the absclass")

class test_class(abcClass):
    def task(self):
        print("we are inside the test class fast")
    def my_method(self):
        print("we are inside the test class")
test_obj = test_class()
test_obj.task()
test_obj.print(100)