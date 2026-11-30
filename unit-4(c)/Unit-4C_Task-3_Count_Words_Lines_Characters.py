#Implement a Python program that counts lines, words and characters in a text file

f = open("sample.txt", "r")

text = f.read()

lines = text.splitlines()
words = text.split()
characters = len(text)

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", characters)

f.close()