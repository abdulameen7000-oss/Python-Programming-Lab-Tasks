#Implement a Python program that reads numerator and denominator and handles ZeroDivisionError and ValueError

try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))

    print("Result:", a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")