#Implement a Python program to demonstrate constructor (__init__ method) in a class

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)

s1 = Student("Abdul", 19)
s1.display()