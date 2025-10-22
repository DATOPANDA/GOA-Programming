print("task 1:")

print("-" * 50)

import random

def is_even(n):
    return n % 2 == 0

for i in range(5):
    
    n = random.randint(1, 100)
    
    print(f"Number {i+1} is: {n:<3} | is Even: {is_even(n)}")

print("-" * 50)
print("-" * 50)

print("task 2:")

print("-" * 50)

def strong_pass(password):
    
    for p in password:
        
        if p.isdigit():
            
            return "ur password is strong"
        
    return "You should create a strong password"

password_1 = "Dato12345"

print(f"'{password_1}' -> {strong_pass(password_1)}")

password_2 = "DatoTatrishvili"

print(f"'{password_2}'-> {strong_pass(password_2)}")

print("-" * 50)
print("-" * 50)

print("task 3:")

print("-" * 50)

def check_array(array, number):
    
    for n in array:
        
        if n == number:

            return "The array contain ur number"
    
    return "the array doesnt contain ur number"

test_array = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

target_1 = 5

resoult_1 = check_array(test_array, target_1)

print(f"Array: {test_array}, Number {target_1} -> {resoult_1}")

target_2 = 15

resoult_2 =check_array(test_array, target_2)

print(f"Array: {test_array}, Number {target_2} -> {resoult_2}")

print("-" * 50)
print("-" * 50)

print("task 4:")

print("-" * 50)

def check_age():
    
    while True:
        try:
            
            age = int(input("Please enter your age: "))
            
            break
        except ValueError:
            
            print("Invalid input. Please enter a whole number of your age.")
            
    if age >= 18:
        return 'You are an adult'
    else:
        return 'You are a kid'
    
print(check_age())

print("-" * 50)
print("-" * 50)

print("task 5:")

print("-" * 50)

def compare_numbers():
    
    numbers = []
    
    while len(numbers) < 2:
        try:
            
            prompt_text = f"Please enter the {'first' if len(numbers) == 0 else 'second'} number: "
            
            user_input = input(prompt_text)
            number = int(user_input)
            
            numbers.append(number)
            
        except ValueError:
            
            print("Invalid input. Please enter a whole number.")
            
    num1 = numbers[0]
    num2 = numbers[1]
    
    if num1 > num2:
        return 'The first number is greater than the second'
    elif num2 > num1:
        return 'The second number is greater than the first'
    else:
        
        return 'The two numbers are equal'

print(compare_numbers())

print("-" * 50)
print("-" * 50)

print("task 6:")

print("-" * 50)

def check_name_length():
    
    name = input("Please enter your name: ")
    
    name_length = len(name)
    
    if name_length >= 5:
        
        print('The given name is long')

    else:
       
        print('The given name is short')


check_name_length()

print("-" * 50)
print("-" * 50)

print("task 7:")

print("-" * 50)

def check_grade():
   
    score = None
    
    while True:
        try:
           
            user_input = input("Please enter a score between 10 and 99: ")
            score = int(user_input)
            
            if 10 <= score <= 99:
                
                break
            else:
                
                print("Score is out of range. Please enter a number between 10 and 99.")
        
        except ValueError:
            
            print("Invalid input. Please enter a valid whole number for the score.")

    if score >= 90:
        print('A')
    elif score >= 80:
        print('B')
    elif score >= 70:
        print('C')
    elif score >= 60:
        print('D')
    else:
        print('F')


check_grade()