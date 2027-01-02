# # print(1+1)
# # print("Hello, World!")

# # Variables
# # firstName = "Jahanzeb"
# # print(firstName)

# # Data Types
# age = 25 # Integer
# print(age) 
# print(type(age))

# height = 5.9 # Float    
# print(height)
# print(type(height))

# isStudent = True # Boolean  
# print(isStudent)
# print(type(isStudent))

# name = "Jahanzeb" # String
# print(name)
# print(type(name))

# # Naming Conventions
# # camelCase
# firstName = "Jahanzeb"
# print(firstName)

# # PascalCase
# FirstName = "Jahanzeb"
# print(FirstName)

# # snake_case
# first_name = "Jahanzeb"
# print(first_name)

# # kebab-case (not allowed in Python variable names)

# # Conditional Statements
# # if else statements
# age = 19
# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are not an adult.")

# # if elif else statements
# age = 20
# if age < 13:
#     print("You are a child.")
# elif age < 20:
#     print("You are a teenager.")
# else:
#     print("You are an adult.")
print("Please enter your age:")
age = int(input())
# if age < 13:
#     print("You are a child.")
# elif age < 20:
#     print("You are a teenager.")
# else:
#     print("You are an adult.")

# You have to create a grade calculator using if-elif-else statements. The program should take a score as input and print the corresponding grade based on the following criteria:
# Score >= 90: Grade A
# Score >= 80 and < 90: Grade B
# Score >= 70 and < 80: Grade C
# Score >= 60 and < 70: Grade D
# Score < 60: Grade F

# Switch Case (Python 3.10+)
match age:
    case age if age < 13:
        print("You are a child.")
    case age if age < 20:
        print("You are a teenager.")
    case _:
        print("You are an adult.")


# Create a grade calculator using match-case statements. The program should take a score as input and print the corresponding grade based on the following criteria:
# Score >= 90: Grade A
# Score >= 80 and < 90: Grade B
# Score >= 70 and < 80: Grade C
# Score >= 60 and < 70: Grade D
# Score < 60: Grade F