#Implement a Python program to demonstrate operator overloading

class Addition:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Addition(self.value + other.value)

    def display(self):
        print("Sum:", self.value)


a = Addition(10)
b = Addition(20)

c = a + b

c.display()