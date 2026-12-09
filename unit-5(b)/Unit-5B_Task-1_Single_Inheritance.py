#Implement a Python program to demonstrate single inheritance

class Parent:
    def display(self):
        print("This is Parent class")

class Child(Parent):
    def show(self):
        print("This is Child class")

c = Child()
c.display()
c.show()