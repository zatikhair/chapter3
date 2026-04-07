#CONDITIONAL STATEMENTS

#if-else: 2 conditions

age = 18

if age >= 18:
    print("You are an adult.")  
else:
    print("You are a minor.")
    
#if-elif-else: more than 2 conditions

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D" 
else:
    grade = "F"
    
print(f"Your grade is: {grade}")

#Conditional Statements

# and: both conditions must be True

user_age = 25
has_license = True

if user_age >= 18 and has_license:
    print("You are allowed to drive.")
else:
    print("You are not allowed to drive.")
    
# or: at least one condition must be True

day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")
else:
    print("It's a weekday.")
    
# Nested conditions: Condition within condition

weather = "sunny"
temperature = 75

if weather == "sunny":
    if temperature > 70:
        print("It's sunny and warm.")
    else:
        print("It's sunny but cool.")
        
# Operators:

# = : assignment operator
# == : equal to
# === : strictly equal to (not used in Python)
# != : not equal to
# > : greater than
# < : less than
# >= : greater than and equal to
# <= : less than and equal to


# Exercise 1: Write a program that categorizes BMI (Body Mass Index) into underweight (< 18.5), normal weight (<24.9), overweight (<29.9), and obesity (<30.0). (formula = weight (kg) / height (m)^2)

weight = float(input("What is your weight in kg? "))
height = float(input("What is your height in m? "))
bmi = weight/(height**2) 

if bmi < 18.5:
    status = "underweight"
elif bmi < 24.9:
    status = "normal weight"
elif bmi < 29.9:
    status = "overweight"
else:
    status = "obesity"

print(f"Your weight is {weight}kg. Your height is {height}m. Your BMI is {bmi}. You are {status}.")