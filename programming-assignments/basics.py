# 1. Write a program to print your name.

print("Sai Krishna")


# 2. Write a program for a Single line comment and multi-line comments.

# This is a single-line comment

"""
This is a multi-line comment.
It can span across multiple lines.
Used to explain code in detail.
"""

# Read the input from the user
# Perform some operations on the input data
# Output the result



# 3. Define variables for different Data Types int, Boolean, char, float, double and print on the Console.

num = 10                # int
flag = True             # Boolean
char = 'A'              # char (in Python, it's a string of length 1)
decimal = 3.14          # float
double_val = 10.123456  # double (Python treats float as double precision)

print("Type of num:", type(num))
print("Type of flag:", type(flag))
print("Type of char:", type(char))
print("Type of decimal:", type(decimal))
print("Type of double_val:", type(double_val))


# 4. Define the local and Global variables with the same name and print both variables and understand the scope of the variables.

value = 100  # Global variable

def show_global():
    # Accessing global variable
    print("Inside show_global():", value)

def show_local():
    value = 50  # Local variable
    print("Inside show_local():", value)

def modify_global():
    global value
    value = 200  # Modifying global variable
    print("Inside modify_global():", value)

# Global scope
print("Global value before functions:", value)

show_global()
print("Global value after show_global():", value)

show_local()
print("Global value after show_local():", value)

modify_global()
print("Global value after modify_global():", value)

# Output:
# Sai Krishna
# Type of num: <class 'int'>
# Type of flag: <class 'bool'>
# Type of char: <class 'str'>
# Type of decimal: <class 'float'>
# Type of double_val: <class 'float'>
# Global value before functions: 100
# Inside show_global(): 100
# Global value after show_global(): 100
# Inside show_local(): 50
# Global value after show_local(): 100
# Inside modify_global(): 200
# Global value after modify_global(): 200