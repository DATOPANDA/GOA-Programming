# task 2:

# What is a List?
# A list is used to store multiple items in a single variable
# we can store different data types in a single list.

print("task 3:")

print("-" * 50)

user_numbers = []

NUM_TIMES = 5
print(f"Please enter a number {NUM_TIMES} times.")

print("-" * 50)

for i in range(NUM_TIMES):
    while True:
        try:
            
            num_input = input(f"Enter number #{i}: ")
            
            number = float(num_input)
            
            user_numbers.append(number)
            
            break
        except ValueError:
            
            print("That's not a valid number. Please try again.")

total_sum = sum(user_numbers)

print("-----------------Result----------------------")
print(f"Numbers entered: {user_numbers}")
print(f"The total sum of these numbers is: {total_sum}")

print("-" * 50)
print("-" * 50)

# task 4:

# Indexing refers to the process of assigning and using a numerical position
# to locate and retrieve a specific item in a data structure
# We use indexing for three main purposes: Retrieval, Modification, and Iteration

print("task 5:")

print("-" * 50)

family_members = ["Nino", "Merabi", "Elene", "Sandro", "Anri"]

num_members = len(family_members)

print("--- Family Members (Accessed by Index) ---")

print("-" * 50)

for i in range(num_members):
    
    name = family_members[i]
    print(f"Index {i}: {name}")

print("-" * 50)
print("-" * 50)

# task 6:

# name = 'Nino'
# name[1] = 'a'

# Yes, there is an error in the code provided.
# The error occurs because Python strings are immutable.
# The code line name[1] = 'a' attempts to change the character at index 1
# which is currently 'i' to 'a'. Since the string is immutable, Python raises a TypeError

print("task 7:")

print("-" * 50)

my_numbers = [1, 2, 3, 4, 5]

print(f"Original array: {my_numbers}")

print("-" * 50)

new_value = 25
my_numbers[-1] = new_value

print(f"Modified array: {my_numbers}")

print("-" * 50)
print("-" * 50)

print("task 8:")

print("-" * 50)

fruits = ["apple", "banana", "cherry", "elderberry"]

list_length = len(fruits)

print(f"The list of fruits is: {fruits}")

print("-" * 50)

print(f"The length of the array is: {list_length}")

print("-" * 50)
print("-" * 50)

print ("task 9:")

print("-" * 50)

mixed_data_list = ["Dato", 42, 3.14159, True, ["A", "B"], {"color": "red"}  ]

print("--- Iterating through the Mixed Data List ---")

for item in mixed_data_list:
    
    print(f"Value: {item} | Type: {type(item)}")

print("-" * 50)
print("-" * 50)

print("task 10:")

text = "Dato Tatrishvili"

print(f"1. text[0:6]:   {text[0:6]}")

print(f"2. text[:7]:    {text[:7]}")

print(f"3. text[8:]:    {text[8:]}")

print(f"4. text[-5:-2]: {text[-5:-2]}")

print(f"5. text[:]:     {text[:]}")