# 1. Handling Index Error while accessing list elements
a = [1, 2, 3]
try:
    print("Second element =", a[1])
    
    # Trying to access an element that does not exist
    print("Fourth element =", a[3])
    
except:
    print("An error occurred")

print()


# 2. Comparing two lists using try-except-else
b = [3, 2, 1]
try:
    result = (a == b)
except:
    print("They are not equal")
else:
    if result:
        print("Both Equal")
    else:
        print("They are not equal")

print()


# 3. Handling division by zero using try-except-finally
try:
    k = 5 / 0
    print(k)
except ZeroDivisionError:
    print("Can't divide by zero")
finally:
    print("This is always executed")

#Output:
# Second element = 2
# An error occurred

# They are not equal

# Can't divide by zero
# This is always executed