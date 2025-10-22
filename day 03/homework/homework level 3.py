# print(input("please enter your name, surname, age, height:"))


# Converts integer to float

integer_value = float(20)  

print(integer_value)

# Converts string to integer

string_value = int("123")

print(string_value)

# asking from user 3 numbers
# try:
#   num2 = int(input("Enter Secound Number: "))
 #   num3 = int(input("Enter Third Number: "))

    # Calculating the arithmetic mean
  #  average = (num1 + num2 + num3) / 3
#finally:
    # showing resoult
   # print(f"the arithmetic {num1}, {num2}, и {num3} mean:{int(average)}")

try:
        num1 = int(input("Введите первое число: "))    
except:ValueError

operator = input("Enter Operator(+,-,*,/): ")

try:
    num2 = int(input("Enter Secound Number: "))

    result = None
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
finally:
    print(f"\nResoult: {num1} {operator} {num2} = {result}")