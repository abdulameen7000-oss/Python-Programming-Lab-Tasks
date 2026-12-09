#Implement a Python program to demonstrate encapsulation using private and protected attributes

class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self._age = age
        self.__marks = marks

    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)


s1 = Student("Abdul", 19, 90)

s1.display()

print("Protected Age:", s1._age)