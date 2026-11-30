#Implement a Python program that validates student marks 0–100 with InvalidMarksError, prints Pass/Fail (≥40), and uses finally

class InvalidMarksError(Exception):
    pass

try:
    marks = int(input("Enter student marks: "))

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Invalid marks!")

    if marks >= 40:
        print("Pass")
    else:
        print("Fail")

except InvalidMarksError as e:
    print(e)

except ValueError:
    print("Enter valid marks")

finally:
    print("Program finished")