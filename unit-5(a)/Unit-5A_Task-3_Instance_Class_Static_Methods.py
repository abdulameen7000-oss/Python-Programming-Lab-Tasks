#Implement a Python program to demonstrate instance methods, class methods and static methods

class Student:
    college = "NRIIT"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    # Class Method
    @classmethod
    def college_name(cls):
        print("College:", cls.college)

    # Static Method
    @staticmethod
    def message():
        print("Welcome to Python Programming")


s1 = Student("Abdul", 19)

s1.display()
Student.college_name()
Student.message()