print("Task 2:")

print("-" * 50)

Numbers = [10, 20, 30, 40, 50, 60]

print(f"Original Numbers:{Numbers}")

Sliced_Numbers = Numbers[2:-1]

print("-" * 50)

print(f"Sliced Peace {Sliced_Numbers}")

print("-" * 50)
print("-" * 50)

print("task 3:")

print("-" * 50)

Numbers = [10, 20, 30, 40, 50]

print(f"Original Numbers:{Numbers}")

print("-" * 50)

Sliced_Numbers = Numbers[0:-2]

print(f"Sliced Peace {Sliced_Numbers}")

print("-" * 50)
print("-" * 50)

print("task 4:")

print("-" * 50)

Numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print(f"Original Numbers are{Numbers}")

print("-" * 50)

Sliced_Numbers = Numbers[1::2]

print(f"Sliced Numbers are:{Sliced_Numbers}")

print("-" * 50)
print("-" * 50)

print("task 5:")

print("-" * 50)

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']

print(f"Original letters is:{letters}")

print("-" * 50)

letters[0:3] = ['h', 'i', 'j']

print(f"New value of letters with replace by slicing is:{letters}")

print("-" * 50)
print("-" * 50)

print("task 6:")

print("-" * 50)

try:
    my_string = "GOAprogramming"

    user_input = input("Please enter some number:")

    index = int(user_input)

    if 0 <= index < len(my_string):

     user_input = my_string[index]

    else:
         print(f"Error: Index {index} is out of range for the string of length 13.")

    print("-" * 50)
     
finally:

    print(f"The character at index {index} is: '{user_input}'")

print("-" * 50)
print("-" * 50)

print("task 7:")

print("-" * 50)

my_string = "Another Love"

user_input = input("Enter a number (index): ") 


    
index = int(user_input)
    
if 0 <= index <= len(my_string):

        result = my_string[:index]

print("-" * 50)
        
print(f"Resulting Slice: '{result}'")
    
print("-" * 50)
print("-" * 50)

print("task 8:")
print("-" * 50)

Numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print(f" original numbers is {Numbers}")

print("-" * 50)

Sliced_Numbers = Numbers[-3:]

print("-" * 50)

print(f" sliced numbers is {Sliced_Numbers}")

print("-" * 50)
print("-" * 50)

print("task 9:")

print("-" * 50)
    
user_input = input("Please enter a word: ")

reversed_word = user_input[::-1]

every_second_char = reversed_word[::2]

print("-" * 50)

print(f"Reversed Word:       {reversed_word}")

print(f"Every Second Character: {every_second_char}")

print("-" * 50)
print("-" * 50)

print("task 10:")

print("-" * 50)

my_name = "oto"

reversed_name = my_name[::-1]

if my_name == reversed_name:
    
    print(f"The given name '{my_name}' is palindrome.")
else:
    
    print(f"The given name '{my_name}' is not palindrome.")

my_name_2 = "Dato"

reversed_name_2 = my_name_2[::-1]

if my_name_2 == reversed_name_2:
    print(f"The given name '{my_name_2}' is palindrome.")
else:
    print(f"The given name '{my_name_2}' is not palindrome.")