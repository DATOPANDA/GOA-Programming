#2

name = "Nino"
print(name + "3")

#3
# We need converters in programming primarily because different data types or representations 
# of information are necessary for specific operations but these representations arent always 
# compatible or the most useful format for a given task

# for example int/int always give us float data type resoult and if we need that resoult
# as int data type we can convert it like that if we have x = 6/2 its always 3.0 what is float data type
# and if we need it as int(whole number like 3) we can print it as integer print(int(x))

#4
# Debugging is the crucial process in programming of finding and fixing errors (bugs) 
# in software code so the program runs correctly and achieves its intended purpose

#5
# The values True and False belong to the Boolean 
# data type who have only 2 values "True" and "False"

# Checking equality and data type

actual_price = 49.99
expected_price = 49.99
price_as_text = "49.99"

# 1. Comparison of two floating-point numbers
is_price_ok = (actual_price == expected_price)

# 2. Comparing a floating-point number with a string
is_text_equal_to_number = (actual_price == price_as_text)

print(f"The price meets expectations? {is_price_ok}")
# Result: True

print(f"The numeric price is equal to the string price? {is_text_equal_to_number}")
# Result: False (different data types are not equal)

My_Name = "Dato Tatrishvii"
My_Age = 25

# printing my name 25 times
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)
print(My_Name)

#printing my name 25 times in short way

# Variable when full name is stored
my_full_name = "Dato Tatrishvili"

# Repeat count
number_of_repetitions = 25

print(f"outputing '{my_full_name}' {number_of_repetitions} times using a loop for:\n")

for i in range(number_of_repetitions):
    
    print(my_full_name)
                 