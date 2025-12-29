class AgeError(Exception):
    pass
try:
    age = int(input("enter your age: "))
    if age <=18:
        raise AgeError
except AgeError:
    print("Age must be 18 or above")
