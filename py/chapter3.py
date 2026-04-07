#INPUT/OUTPUT VALIDATION

name = input("Enter your name: ")
height = float(input("Enter your height: "))  #Convert to float

#Input validation
while True:
    try:
        age = int(input("Enter your age: ")) 
        if age > 0:
            break
        else:
            print("Age must be positive")
    except ValueError:
        print("Please enter a valid number!")
        
#Output validation
print(f"Hello, {name}!")
print(f"You are {age} years old and {height} feet tall.")

#Exercise 1: Create a simple calculator that takes two number and an operation from user.

while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")
        if operation == '+':
            print(f"{num1} + {num2} = {num1 + num2}")
            break
        elif operation == '-':
            print(f"{num1} - {num2} = {num1 - num2}")
            break
        elif operation == '*':
            print(f"{num1} * {num2} = {num1 * num2}")
            break
        elif operation == '/':
            if num2 != 0:
                print(f"{num1} / {num2} = {num1 / num2}")
                break
            else:
                 print("Cannot divide by zero!")
                
                
    except ValueError:
        print("Please enter a valid number!")
        
# Exercise 2: Create a simple quiz program with 3 questions. At the end of the quiz, display score.

while True:
    score = 0
    question1 = input("What is the name of the mission ? ")
    if question1.lower() == "project hail mary":
        score += 1
        question2 = input("What is the name of the planet where Rocky is from? ")
        if question2.lower() == "erid":     
            score += 1
            question3 = input("What is the name of the karaoke song that is sang by Stratton? ")
            if question3.lower() == "sign of the times":    
                score += 1
    print(f"Your score is {score}/3")
    play_again = input("Do you want to play again? (yes/no): ")
    if play_again.lower() != "yes":
        break