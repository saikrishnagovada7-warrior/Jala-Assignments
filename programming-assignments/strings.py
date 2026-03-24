# 1. Different ways creating a string.

string = 'Hello'
print(string)

string = "Hello"
print(string)

string1 = '''World'''
print(string1)

string2 = """Welcome to
           the world of Python""" # triple quotes string can extend multiple lines
print(string2)
print()


# 2. Concatenating two strings using + operator

str1 = string + string1
print("Concatenated two different strings:", str1)
print()


# 3. Finding the length of the string.

print("length of the string:", len(str1))
print()


# 4. Extract a string using Substring.

# Searching in strings using index()
main_text = 'kakashi'
sub_text1 = 'shi'
sub_text2 = 'i'

print("Position of shi:", main_text.index(sub_text1))
print("Position of i:", main_text.index(sub_text2))
print()


# 5. Matching a String Against a Regular Expression With matches().

import re
pattern = 'Batman'
sentence = 'Batman  said- Men Are Brave'

print(re.match(pattern, sentence))
print()


# 6. Comparing strings.

str_a = 'Kick Buttowski'
str_b = 'Zenitsu Agatsuma'
str_c = str_a

print(str_a == str_b)
print(str_a == str_c)
print(str_b == str_c)
print(str_a != str_b)
print()


# 7. startsWith(), endsWith().

string = 'Eren Yeager'
print(string.startswith("Eren"))
print(string.endswith("ager"))
print()


# 8. Trimming strings with strip().

str7 = 'Hello World hi'
print(str7.strip("hi"))
print()


# 9. Replacing characters in strings with replace()

string = 'Hi World'
print(string.replace("Hi", "Hello"))
print()


# 10. Splitting strings with split()

str9 = 'hi-hello-bye'
print(str9.split("-"))
print()


# 11. Converting integer objects to Strings.

number_value = 10
string_number = str(number_value)

print(string_number)
print(type(string_number))
print()


# 12. Converting to uppercase and lowercase.

string = 'hello'
string1 = 'WORLD'

print(string.upper())
print(string1.lower())


#Output:
# Hello
# Hello
# World
# Welcome to
#            the world of Python

# Concatenated two different strings: HelloWorld

# length of the string: 10

# Position of shi: 4
# Position of i: 6

# <re.Match object; span=(0, 6), match='Batman'>

# False
# True
# False
# True

# True
# True

# Hello World

# Hello World

# ['hi', 'hello', 'bye']

# 10
# <class 'str'>

# HELLO
# world
