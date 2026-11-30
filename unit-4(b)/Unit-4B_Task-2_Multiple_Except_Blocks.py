#Implement a Python program that reads a list index and handles ValueError and IndexError separately

list1 = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter index: "))
    print("Element:", list1[index])

except ValueError:
    print("Please enter a valid number")

except IndexError:
    print("Index is out of range")