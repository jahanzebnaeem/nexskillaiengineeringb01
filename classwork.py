# # print(1+1)
# # print("Hello, World!")

# # # Variables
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
if age < 13:
    print("You are a child.")
elif age < 20:
    print("You are a teenager.")
else:
    print("You are an adult.")