# 1. Write a program to print “Bright IT Career” ten times using for loop.

# Declaring variable
text = "Bright IT Career"

# Using loop to print 10 times
for i in range(10):
    print(text)


# 2. Write a program to print 1 to 20 numbers using the while loop.

i = 1

# Using while loop
while i <= 20:
    print(i)
    i += 1


# 3. Program to equal operator and not equal operators.

x = 5
y = 10

print("Equal operator result:", x == y)      # Equal operator
print("Not Equal operator result:", x != y)  # Not Equal operator


# 4. Write a program to print the odd and even numbers.

numbers = [1,2,3,4,5,6,7,8,9,10]

print("Even Numbers:")
for num in numbers:
    if num % 2 == 0:
        print(num, end=" ")

print("\nOdd Numbers:")
for num in numbers:
    if num % 2 != 0:
        print(num, end=" ")
print()


# 5. Write a program to print largest number among three numbers.

a = 40
b = 50
c = 90

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("Largest number is:", largest)


# 6. Write a program to print even number between 10 and 20 using while.

start = 10
end = 20

print("Even Numbers Between 10 to 20:", end=" ")

while start <= end:
    if start % 2 == 0:
        print(start, end=" ")
    start += 1
print()


# 7. Write a program to print 1 to 10 using the do-while loop statement.

num = 1

print("Print 1 to 10 using the do-while loop statement:", end=" ")

while True:
    print(num, end=" ")
    num += 1
    if num > 10:
        break
print()


# 8. Write a program to find Armstrong number or not.

num = int(input("Enter a number to check if it's Armstrong or not: "))

sum_of_cubes = 0
temp = num

while temp > 0:
    digit = temp % 10
    sum_of_cubes += digit ** 3
    temp //= 10

if num == sum_of_cubes:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")


# 9. Write a program to find the prime or not.

number = int(input("Enter any number to check prime number or not: "))

if number > 1:
    for i in range(2, number):
        if number % i == 0:
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")
else:
    print(number, "is not a prime number")


# 10. Write a program to palindrome or not.

n = int(input("Enter number to check palindrome or not: "))

temp = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if temp == reverse:
    print("The number is a palindrome!")
else:
    print("The number isn't a palindrome!")


# 11. Program to check whether a number is EVEN or ODD.

num = int(input("Enter Number to check EVEN or ODD: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

#Output:
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# Bright IT Career
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
# 11
# 12
# 13
# 14
# 15
# 16
# 17
# 18
# 19
# 20
# Equal operator result: False
# Not Equal operator result: True
# Even Numbers:
# 2 4 6 8 10
# Odd Numbers:
# 1 3 5 7 9
# Largest number is: 90
# Even Numbers Between 10 to 20: 10 12 14 16 18 20
# Print 1 to 10 using the do-while loop statement: 1 2 3 4 5 6 7 8 9 10
# Enter a number to check if it's Armstrong or not: 2
# 2 is not an Armstrong number
# Enter any number to check prime number or not: 7
# 7 is a prime number
# Enter number to check palindrome or not: 131
# The number is a palindrome!
# Enter Number to check EVEN or ODD: 7
# 7 is Odd