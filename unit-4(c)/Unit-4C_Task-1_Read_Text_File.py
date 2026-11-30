#Implement a Python program that reads sample.txt and displays its content

try:
    f = open("sample.txt", "r")
    print(f.read())
    f.close()

except FileNotFoundError:
    print("File not found")