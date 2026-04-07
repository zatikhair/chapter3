#SETS

#A set of data within curly brackets {...}
#Unordered collection of elements

#Sets operations

from ast import Add


fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 4, 5}

fruits.add("grape")                #Add an element to the set
fruits.remove("banana")              # Remove an element from the set
fruits.discard("kiwi")                 # Remove if exits (no error)

print(fruits)

#Sets mathematic operations

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))              # Combine two sets (no duplicates){1, 2, 3, 4, 5, 6}
print(set1.intersection(set2))       # Common elements in both sets {3, 4}
print(set1.difference(set2))         # Elements in set1 but not in set2 {1, 2}

#Exercise 1: Create a system that stores student grades as tuples (name, subject, grade) and uses sets to find unique subjects and students.

grades = {("Alice", "Math", 85), ("Bob", "Science", 90), ("Alice", "Science", 92), ("Charlie", "Math", 78)}