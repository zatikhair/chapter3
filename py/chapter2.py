#STRING MANIPULATION

#String Creation
#Single quote (One liner) = 'Hello'

#Double quote (One liner) = "World"

#Triple quote (Multiline) =  """Multiline
#String"""  

#String Indexing and Slicing:
# Indexing: number (position) for each character
# Slicing: grabbing multiple characters [start:stop:step]

text = "Python Programming"

print(text[0])    #(first character)
print(text[-1])   #(last character) 
print(text[0:6])  #(slice 0 to 5)
print(text[:6])   #(slice from start to 5)
print(text[7:])   #(slice from 7 to end)    

#String Methods:
#len() - length
#strip() - remove whitespace
#upper() - convert to uppercase
#lower() - convert to lowercase
#title() - convert to title case
#replace() - replace a substring with another

name = "bob the builder"

print(len(name))          #length
print(name.strip())       #remove whitespace    
print(name.upper())       #convert to uppercase
print(name.lower())       #convert to lowercase 
print(name.title())       #convert to title case
print(name.replace("bob", "jane"))  #replace a substring with another


#String Formatting:
#f-string
#str.format()
#%-formatting

name = "John Doe"
age = 30

message_1 = f"My name is {name} and I am {age} years old."  #f-string
message_2 = "My name is {} and I am {} years old.".format(name, age)  #str.format()
message_3 = "My name is %s and I am %d years old." % (name, age)  #%-formatting

print(message_1)
print(message_2)
print(message_3)

#Exercise 1: Build a simple text analyzer that counts words, characters, and sentences in a given text.

text= """Python is a powerful programming language. It's easy to learn and versatile!
You can use Python for web development, data science, and automation. The syntax is clean and readable.
This makes Python perfect for beginners and expersts alike."""

word_count = len(text.split())  # Count words
char_count = len(text)          # Count characters
sentence_count = text.count('.') + text.count('!') + text.count('?')  # Count sentences

print(f"Words count: {word_count}")
print(f"Characters count: {char_count}")
print(f"Sentence count: {sentence_count}")
