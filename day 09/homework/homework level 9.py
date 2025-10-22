print("task 2:")

my_list = ["apple", "banana", "cherry", "date", "elderberry", "fig"]

print("--- List Manager ---")
print(f"Current List: {my_list}")
print(f"List Length: {len(my_list)}")
print("-" * 50)

while True:
    try:
        
        max_index = len(my_list) - 1
        
        index_input = input(f"Enter an index (0 to {max_index}) to remove the item: ")
        
        index_to_remove = int(index_input)

        if 0 <= index_to_remove <= max_index:
            
            removed_item = my_list.pop(index_to_remove)

            print("-" * 50)
            
            print(f"\nSUCCESS: Removed '{removed_item}' from index {index_to_remove}.")

            print("-" * 50)

            print(f"New List: {my_list}")
            
            break
            
        else:
          
            print(f"ERROR: Index {index_to_remove} is out of bounds. Please enter a number between 0 and {max_index}.")

    except ValueError:

        print("ERROR: Invalid input Please enter a whole number.")

print("-" * 50)
print("-" * 50)

print("task 3:")

print("-" * 50)

numbers = [1, 2, 3, 8, 90, 101, 1090, 909, 10001, 1009, 1008]

if numbers:
    largest_number = numbers[0]

for number in numbers:
    
    if number > largest_number:
        
        largest_number = number

print(f"The given array is: {numbers}")

print("-" * 50)

print(f"The largest number in the array is: {largest_number}")

print("-" * 50)
print("-" * 50)

print("task 4:")

print("-" * 50)

my_array = [10, 15, 3, 28, 69]

start_index = 1  
stop_index = 5   

result_slice = my_array[start_index:stop_index]

print(f"Original Array: {my_array}")

print("-" * 50)

print(f"Elements from 2nd to 5th: {result_slice}")

print("-" * 50)
print("-" * 50)

print("task 5:")

print("-" * 50)

original_array = [2, 25, 15, 36, 41, 69]

print(f"Original Array: {original_array}")
print("-" * 50)

reversed_array = original_array[::-1]

print(f"Reversed Array (using slicing): {reversed_array}")

print("-" * 50)
print("-" * 50)

print("task 6:")

print("-" * 50)

my_list = ["Ball", 5, 6.9, True, "Apple"]

my_list.append("basket",)

print(my_list)

print("-" * 50)

# The append() method adds a single element to the end of a list.

data = ["Dato", "Proger", "Pro", "Big", "Eggs", "Dato"]

resoult = data.count("Dato")

print(resoult)

# The count() method returns the number of times a specified element appears in a list

print("-" * 50)

places = ['first', 'second', 'third']

places.pop()

print(places)

print("-" * 50)

numbers = [3, 1, 4, 2]

numbers.sort()

print(numbers)

print("-" * 50)