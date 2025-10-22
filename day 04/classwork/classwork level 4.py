print("task 1:")

print("-" * 50)

while True:
        try:
            
            num1 = float(input("Please enter your first decimal number: "))
            num2 = float(input("Please enter your second decimal number: "))
            
            break
            
        except ValueError:
            print("Invalid input. Please enter a decimal number.")

print("\n--- Results ---")
print(f"Addition:       {num1 + num2}")
print(f"Subtraction:    {num1 - num2}")
print(f"Multiplication: {num1 * num2}")

try:
    print(f"Division:       {num1 / num2}")
except ZeroDivisionError:
    print("Division:       Cannot divide by zero.")

print("-" * 50)
print("-" * 50)

print("task 2:")

print("-" * 50)

print(int(10.0))
print(int("10"))
print("-" * 50)
# in first example we use int converter to convert float number to integer
# in secound example we use int converter to convert string number with value "10" to integer number

print(str(10))
print(str(10.0))
print("-" * 50)
# in first example we use str converter to convert integer number to a string
# in secound example we use str converter to convert float number to a string

print(float(10))
print(float("10.5"))
print("-" * 50)
# in first example we use float converter to change integer number to a float number
# in secound example we use float converter to change string decimal number to a float decimal number

print("-" * 50)
print("-" * 50)

print("task 3:")

while True:
        try:
            
            num1 = float(input("Please enter your first number: "))
            num2 = float(input("Please enter your second number: "))
            
            break
            
        except ValueError:
            print("Invalid input. Please enter a number.")

print("\n--- Results ---")
print(f"Addition:       {num1 + num2}")
print(f"Subtraction:    {num1 - num2}")
print(f"Multiplication: {num1 * num2}")

try:
    print(f"Division:       {num1 / num2}")
except ZeroDivisionError:
    print("Division:       Cannot divide by zero.")

# we started endless loop with command "while" and boolean logical operation with value "True" to make "while" command endless and put in his block "try" command to try ask from the user some number
# we used "try" command and puted in his block 2 variables to ask user enter a number what will be saved in this variables
# we maked 2 variables in try command block to make the work with users input value more comfortable in future
# we add to the variables float converter for convert users entered number to decimal number(float value)
# we used break command in try block to end the loop when user will enter valid numbers and code will go on
# we added with command except a value error in "while" command block to tell the user what type of error he got and told him in string format what he needs to do for escape the "while" command loop and "except ValueError" command to doesnt work
# if "try" command will work correctly user will not see the error messege becouse command "except ValueError" will not work without error in "try" command block and the code will go on without running the "except ValueError" command
# and if "try" command will not work correctly code will run "except" command becouse he located in "while" command block and becouse of that user will see the error messege everytime when he will enter not valid value in our input and resist to "try" command block work correctly
# when we finished our loop time to print the mathematical calculations with numbers thats users input
# we printed title for the resoults to make the resoults block more authentic for the user
# we printed with f-string the action what we doing with that numbers Addition, Subtraction or Multiplication
# and with curly braces after the action we puted our variables with all that operations what we writed before f-string with curly braces converting the variables to his values what makes the code writing more comfortable to us and look resoults more authentic to the user
# becouse we cant Division by zero and we can get and error we maked block of code for division with "try" command
# we used "try" command and add to the "try" command block command "print" to print whats we going to do and make the division process with devision operator
# we added "except ZeroDivisionError" command parallel to a "try" command for if the "try" command will not work correctly the code will run "except ZeroDivisionError" command
# for the end we added in "except ZeroDivisionError" command block "print" command that prints instead of error "Cannot divide by zero" to make the error more authentic for the user

# task 4:

# The Boolean data type in programming is logical operator that can represent only one of two possible values: True or False.
# Booleans are used to evaluate the condition in structures like "if-then-else" statements. 
# If the value of boolean logical operator is True, one block of code is executed otherwise if value is False, a different block or no code is executed.
# for example: if age >= 18: print("you are a adult")

# They starting and stoping a loop like a "while" loop or "for" loop should continue or stop.
# The loop continues as long as a specified Boolean condition remains True.
# For example: while True:
#                  try
#                      input("something")