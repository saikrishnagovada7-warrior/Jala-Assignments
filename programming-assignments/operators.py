# 1. Write a function for arithmetic operators(+,-,*,/)

def arithmetic_operations(num1, num2):
    add = num1 + num2
    sub = num1 - num2
    mul = num1 * num2
    div = num1 / num2

    print(f"The sum of {num1} and {num2} is {add}")
    print(f"The subtraction of {num1} and {num2} is {sub}")
    print(f"The multiplication of {num1} and {num2} is {mul}")
    print(f"The division of {num1} and {num2} is {div}")

# Taking input
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

arithmetic_operations(n1, n2)


# 2. Write a method for increment and decrement operators(++, --)

# Increment example
a = 0
a += 1
a = a + 1
print("The value of a is", a)

print("INCREMENTED FOR LOOP")
for i in range(0, 5):
    print(i)

# Decrement example
print("\nDECREMENTED FOR LOOP")
for i in range(4, -1, -1):
    print(i)


# 3. Write a program to find the two numbers equal or not.

num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

if num1 == num2:
    print("Both numbers are equal")
else:
    print("Both numbers are not equal")


# 4. Program for relational operators (<,<==, >, >==)

a = 4
b = 5

print("a < b :", a < b)
print("a <= b:", a <= b)
print("a > b :", a > b)
print("a >= b:", a >= b)
print("a == b:", a == b)
print("a != b:", a != b)


# 5. Print the smaller and larger number.

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

# To print larger number
if x > y:
    print(x, "is greater")
else:
    print(y, "is greater")

# To print smaller number
if x < y:
    print(x, "is smaller")
else:
    print(y, "is smaller")


#Output:
# Enter first number: 6
# Enter second number: 7
# The sum of 6.0 and 7.0 is 13.0
# The subtraction of 6.0 and 7.0 is -1.0
# The multiplication of 6.0 and 7.0 is 42.0
# The division of 6.0 and 7.0 is 0.8571428571428571
# The value of a is 2
# INCREMENTED FOR LOOP
# 0
# 1
# 2
# 3
# 4

# DECREMENTED FOR LOOP
# 4
# 3
# 2
# 1
# 0
# Enter first number: 8
# Enter second number: 69
# Both numbers are not equal
# a < b : True
# a <= b: True
# a > b : False
# a >= b: False
# a == b: False
# a != b: True
# Enter first number: 69
# Enter second number: 696
# 696.0 is greater
# 69.0 is smaller