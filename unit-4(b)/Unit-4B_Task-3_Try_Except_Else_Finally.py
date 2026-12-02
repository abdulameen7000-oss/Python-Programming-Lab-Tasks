#Implement a Python program that converts text to an integer, prints its square in else, and always prints Program finished in finally

try:
    n = int(input("Enter a number: "))

except ValueError:
    print("Invalid input")

else:
    print("Square:", n * n)

finally:
    print("Program finished")
