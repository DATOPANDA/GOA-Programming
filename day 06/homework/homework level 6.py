print("task 2:")

sum_of_squares = 0

print("Starting the calculation of the sum of squares of numbers from 1 to 10...")
print("-" * 50)

for number in range(1, 10+1):
    
    square = number ** 2

    sum_of_squares += square

    print(f"Number: {number}, Square: {square}, Current amount: {sum_of_squares}")

print("-" * 50)

print(f"Final Resoult (the sum of squares from 1 to 10): {sum_of_squares}")

print("-" * 50)
print("-" * 50)

print("task 3:")

total_count = 0

print("Starting the count of numbers divisible by 3 in the range from 1 to 100...")

print("-" * 50)

for number in range(1, 100+1):
    
    if number % 3 == 0:
        
        total_count += 1

print(f"The total number of numbers divisible by 3 in the range from 1 to 100: {total_count}")

print("-" * 50)
print("-" * 50)

print("task 4:")

odd_sum = 0

print("Starting the count of numbers divisible by 3 in the range from 1 to 100...")

for number in range(1, 100+1):
    
    if number % 2 != 0:
        
        odd_sum += number

print(f"The total sum of odd numbers in the range from 1 to 100: {odd_sum}")

print("-" * 50)
print("-" * 50)

print("task 5:")

try:
    end_number_str = input("Enter an Whole number up to which the series should be displayed:")
    end_number = int(end_number_str)

except ValueError:
    print("Error! Please enter a valid integer Number.")

    exit()

print("-" * 50)

print(f"We output the numbers from 1 to {end_number}:")

print("-" * 50)

for number in range(1, end_number + 1):
    
    print(number)

print("-" * 50)
print("The series is complete.")

print("-" * 50)
print("-" * 50)

print("task: 6")

try:
    repetition_count_str = input("Enter whole number (How many times to print 'Hello'): ")
    repetition_count = int(repetition_count_str)

except ValueError:
    print("Input error! Please enter a valid Number.")

    exit()


print("-" * 50)

print(f"Outputing 'Hello' {repetition_count} times:")

print("-" * 50)

for i in range(repetition_count):
    
    print("Hello")

print("-" * 50)
print("-" * 50)

# task:7

# WHAT IS A WHILE LOOP?
# A WHILE loop from word "While" repeatedly executes a block of code "as long as"
# the given logical condition remains TRUE 
# he will not stop untill logical condition will be FALSE

# WHEN DO WE USE THE WHILE LOOP?
# The WHILE loop is ideal for situations where The number of iterations is unknown in advance
# Example: Waiting for correct input from the user

# The loop should continue until a certain condition or event is reached which changes dynamically 
# Example: until a variable reaches a certain threshold value, or until the game ends

repetition_count = 5

print("task 8:")

print(f"1. Outputing 'Hello' {repetition_count} Times")

for i in range(repetition_count):
        print("Hello")

print("-" * 50)

word_list = ["apple", "banana", "cherry", "strawberry"]

total_length = 0
    
print(f"2. Calculating the total length of words in the list: {word_list}")
    
for word in word_list:
        
        total_length += len(word) 
        print(f"- Word '{word}' have length {len(word)}.")
        
print(f"The total combined length of all words: {total_length}")

print("-" * 50)
print("Examples are completed.")

print("-" * 50)
print("-" * 50)

print("task 9:")

current_number = 1

while current_number <= 10:  
        print(current_number)
        current_number += 1  
    
print("-" * 50)
print("-" * 50)

print("task 10")

print("Checking the sign of the entered number")

print("-" * 50)

try:
    number_str = input("Enter any number: ")
    
    check_number = float(number_str) 

except ValueError:
    print("Error! Please enter a valid numeric value")
    
else:
    
    if check_number < 0:
        
        print(f"Number {check_number} is negative")
        
    elif check_number > 0:
        
        print(f"Number {check_number} is positive")
        
    else:
        
        print("Number is 0")

print("-" * 50)