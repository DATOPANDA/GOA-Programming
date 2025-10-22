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