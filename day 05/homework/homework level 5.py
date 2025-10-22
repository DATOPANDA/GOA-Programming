#Why is the for loop needed? The for loop is a fundamental construct in 
#programming and is used to repeatedly execute a block of code

# Variable when full name is stored
my_full_name = "Dato Tatrishvili"

# Repeat count
number_of_repetitions = 25

print(f"outputing '{my_full_name}' {number_of_repetitions} times using a loop for:\n")

for i in range(number_of_repetitions):
    
    print(my_full_name)


#We output numbers from 1 to 10 using a for loop:

for number in range(1, 10+1):
  
    print(number)


try:
    user_number = int(input("Enter whole number: "))

    if user_number % 2 == 0:
    
        # if condition is true we activating this block:

        print(f"your number ({user_number}) - is even.")
    else:
        # if condition is false we activating this block:
        print(f"your number ({user_number}) - is odd.")

except ValueError:
    print("Error, please enter a Number!.")

print("Начало проверки чисел в диапазоне от 1 до 20:\n")

for number in range(1, 20+1):

    if number % 2 == 0:
        
        print(f"Number {number} — Even.")
    else:
        
        print(f"Number {number} — Odd.")

print("\nCheking is Done.")

#True and True = True|explain: if both values in logical operator "and" is True 
# then the resoult will be True
#True and False = False|explain: if One of values in logical operator "and" is False 
# then the resoult will be False
#False and True = False|explain: if One of values in logical operator "and" is False 
# then the resoult will be False
#False and False = False|explain: if Both values in logical operator "and" is False 
# then the resoult will be False

#True or True = True|explain: if both values in logical operator "or" is True 
# then the resoult will be True
#True or False = True|explain: if One of values in logical operator "or" is True 
# then the resoult will be True
#False or True = True|explain: if One of values in logical operator "or" is True 
# then the resoult will be True
#False or False = False|explain: if Both values in logical operator "or" is False 
# then the resoult will be False

#True and False or False or True = True|Explain: True and False = False, False or True = True
#False or True = True

