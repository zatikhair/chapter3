#FUNCTIONS

#Reusable block of code that do specific task

#Functions with parameters

def greet_person(name):
    print(f"Hello {name}!")
    
greet_person("Alice")

#Functions with return values

def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result) # 8

#Default parameter

def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

print(greet_with_title("Smith")) # Hello, Mr. Smith!
print(greet_with_title("Johnson", "Dr.")) # Hello, Dr. Johnson!

# args and kwargs : allow functions to accept a unknown number of arguments.

#args: access by index: args[0]
#unpacking: func(*list)

def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3, 4, 5)) # 15



#kwargs: access by key: kwargs["key"]

#Exercise 1: Write a function that checks if a number is prime.

#Exercise 2: Build a temperature converter function. (Celsius to Fahrenheit)