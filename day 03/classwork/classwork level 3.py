print("task 1:")

print("-" * 50)

product = input("please enter first product:")

product_2 = input("please enter secound product:")

print(f"your first entered product is:{product}, and your secound entered product is {product_2}")

print("-" * 50)
print("-" * 50)

print("task 2:")

print("-" * 50)

products = []

while product != "exit":

    product = input("please enter your product when u will finish to add products enter exit:")

    if product != "exit":

        products.append(product)

print("\n--- Products List ---")

if products:
        
        for i, product in enumerate(products, 1):

            print(f"{i}. {product}")

print("-" * 50)
print("-" * 50)

print("task 3:")

print("-" * 50)

# task 3:

# in task 1

# we maked 2 variables when we let user to input his value as a string
# we printed both of the variables with f-string method to show user what products he chosed

# in task 2

# we maked variable with empty list when we will put values of all the products
# we maked variable with empty string for values of the product
# 