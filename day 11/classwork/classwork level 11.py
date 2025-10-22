def greet(name):

# "greet" is the function's name.   
# "name" is the parameter.

   print('Hello ' + name)

greet("Dato")

greet("Luka")

print("-" * 50)

def add(num1, num2):
    
    total = num1 + num2

    
    print(f"The sum of {num1} and {num2} is: {total}")

add(5, 10)

add(100, 20)

def add(num1, num2):
    
    return num1 + num2

def multiply(num1, num2):
    
    return num1 * num2

add_result = add(10, 5)

multiply_result = multiply(4, 2)

result = add_result + multiply_result

print("-" * 50)

print(f"Sum of add resoult ({add_result}) and multiply Result ({multiply_result}):")

print(result)

print("-" * 50)

def filter_evens(limit):
    
    number = [] 
    
    for num in range(limit + 1):
        
        if num % 2 == 0:
            
            number.append(num)
            
    return number

evens_up_to_10 = filter_evens(10)
print(f"Even numbers up to 10: {evens_up_to_10}")