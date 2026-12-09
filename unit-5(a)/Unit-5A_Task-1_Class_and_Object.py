#Implement a Python program to create a class and object, and access attributes/methods

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)

s1 = Student("Abdul", 19)

print("Name:", s1.name)
print("Age:", s1.age)

s1.display()