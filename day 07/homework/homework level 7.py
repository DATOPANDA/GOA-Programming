# task 2:

# The difference between for and while loops lies in their primary use case 
# and how they manage the iteration process

# "for" loops are generally used for definite iteration—when you know the number of times the loop should run
# or when you are iterating over a fixed sequence of items like a list, string, or range

# "while" loops are used for indefinite iteration—when the number of times the loop will run is unknown
# and depends on a specific condition being met. The loop continues as long as the condition remains True

print("task 3:")

print("-" * 50)

x = 1

print(f"Starting value of x: {x}")
print("-" * 50)

while x < 100:
    x = x * 2 
    print(f"x is now: {x}")

print("-" * 50)
print(f"Final value of x is: {x}")

print("-" * 50)
print("-" * 50)

print("task 4:")

print("-" * 50)

number = -1

while number < 9:
    number = number + 1
    print(number)

print("-" * 50)
print("-" * 50)

print("task 5:")

print("-" * 50)

for number in range(1, 11):
    
    print(number)

    
    if number == 7:
        print("-" * 50)
        
        print("Reached 7. Stopping the loop.")
        break

print("-" * 50)
print("-" * 50)

print("task 6:")

print("-" * 50)

for number in range(1, 11):
    
    if number % 4 == 0:
        print(number)

print("-" * 50)
print("-" * 50)

print("task7:")

print("-" * 50)

first_name = input("Please enter your first name: ")

last_name = input("Please enter your last name: ")

age = input("Please enter your age: ")

country = input("Please enter your country of residence: ")

print("\n--- Your Information ---")

print("-" * 50)

print(f"You are {first_name}")
print(f"Your last name is {last_name}")
print(f"You are {age} years old")
print(f"You live in {country}")

print("-" * 50)
print("-" * 50)

print("taask 8:")

print("-" * 50)

current_number = 1

total_sum = 0

while current_number <= 11:
    
    if current_number % 2 == 0:
        
        total_sum = total_sum + current_number

    current_number = current_number + 1

print(f"The sum of all even numbers from 1 to 11 is: {total_sum}")

print("-" * 50)
print("-" * 50)

print("task 9:")

try:
    num = int(input("Enter a non-negative number to calculate its factorial: "))
except ValueError:
    print("Invalid input. Please enter a whole number")
    
    exit()

if num < 0:
    print("Factorial is not defined for negative numbers")
elif num == 0:
    
    print("The factorial of 0 is 1")
else:
    
    factorial = 1
    
    for i in range(1, num + 1):
        factorial = factorial * i

    print(f"The factorial of {num} is {factorial}")

print("-" * 50)
print("-" * 50)

print("task 10:")

print("-" * 50)

print("Welcome to Guess the Number!")
print("I'm thinking of a number between 1 and 20.")
print("-" * 50)

Number = 12
guess = None
attempts = 0

while guess != Number:
    try:
        
        guess_input = input("Enter your guess: ")
        guess = int(guess_input)
        attempts += 1
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        continue

    if guess > Number:
        print('The number is too high, try again!')
    elif guess < Number:
        print('The number is too low, try again!')

print("-" * 50)
    
print(f"Congratulations! You have guessed the number ({Number}) in {attempts} attempts!")