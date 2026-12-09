#Implement a Python program to demonstrate getter and setter methods

class Student:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    # Getter Method
    def get_age(self):
        return self.__age

    # Setter Method
    def set_age(self, age):
        self.__age = age

    def display(self):
        print("Name:", self.__name)
        print("Age:", self.__age)


s1 = Student("Abdul", 19)

s1.display()

s1.set_age(20)

print("Updated Age:", s1.get_age())