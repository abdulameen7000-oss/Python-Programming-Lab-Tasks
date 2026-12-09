#Implement a Python program to demonstrate method overriding using inheritance

class Parent:
    def display(self):
        print("This is Parent class")

class Child(Parent):
    def display(self):
        print("This is Child class")

p = Parent()
c = Child()

p.display()
c.display()