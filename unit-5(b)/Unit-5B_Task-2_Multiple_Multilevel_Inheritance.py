#Implement a Python program to demonstrate multiple and multilevel inheritance

class Father:
    def father(self):
        print("Father class")

class Mother:
    def mother(self):
        print("Mother class")

class Child(Father, Mother):
    def child(self):
        print("Child class")

c = Child()
c.father()
c.mother()
c.child()