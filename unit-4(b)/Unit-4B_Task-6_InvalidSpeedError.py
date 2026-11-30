#Implement a Python program that raises InvalidSpeedError when vehicle speed is outside 0–120 km/h

class InvalidSpeedError(Exception):
    pass

try:
    speed = int(input("Enter vehicle speed: "))

    if speed < 0 or speed > 120:
        raise InvalidSpeedError("Invalid speed!")

    print("Valid speed:", speed, "km/h")

except InvalidSpeedError as e:
    print(e)

except ValueError:
    print("Enter a valid number")