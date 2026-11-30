#Implement a Python program that raises ValueError if the entered age is negative

try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative")

    print("Age:", age)

except ValueError as e:
    print("Error:", e)