#LISTS

#Lists: A set of data within square brackets [...]

fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]
empty_list = []

#Accessing Elements
print(fruits[0])     # "apple"
print(fruits[-1])    # "orange"
print(numbers[1:4])  # [2, 3, 4]
print(numbers[:3])   # [1, 2, 3]
print(numbers[2:])   # [3, 4, 5]

#Lists Operation: CRUD a list

fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]
empty_list = []

fruits.append("grape")        #Add to the end of the list
fruits.insert(1, "kiwi")     #Insert at index
fruits.remove("banana")      #Remove by value
fruits.pop()                #Remove last item
fruits.sort()               #Sort the list
fruits.reverse()            #Reverse the list

#List operations

len(fruits)                #Length of the list
"apple" in fruits          #Check if item is in the list
fruits + ["mango"]       #Concatenate lists
fruits * 2               #Repeat the list

print(len(fruits))         

#Exercise 1: Create a grocery list and perform various operations.
grocery_list = ["milk", "bread", "eggs", "cheese"]