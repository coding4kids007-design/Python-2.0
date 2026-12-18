#ZeroDivisionError
try:
    num1 = 10
    num2 = 0
    result = num1 / num2
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

#Multiple exceptions
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
except ZeroDivisionError:
    print("Error: You can't divide by zero.")
except ValueError:
    print("Error: Invalid input, please enter a valid integer.")

#Nested Try-Except Blocks
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    try:
        result = num1 / num2
    except ZeroDivisionError:
        print("Error: Division by zero!")
    else:
        print("The result is {}".format(result))
except ValueError:
    print("Error: Invalid input. Please enter a valid number.")
    
#Raising Custom Exceptions
def check_age(age):
    if age < 0:
        raise ValueError("Age must be 0 or older.")
    else:
        print("Age is valid.")

try:
    check_age(-1)
except ValueError as e:
    print("Error: {}".format(e))