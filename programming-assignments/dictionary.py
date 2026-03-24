# Creating dictionary
# 1. Creating and displaying a dictionary
Dict = dict([(1, 'Karthika'), (2, 'Kalyani'), (3, 'Aanisha'), (4, 'Vidya'), (5, 'Nandini')])
print("Dictionary with each item as a pair:", Dict)


# 2. Adding a new element to the dictionary
Dict[6] = 'Noothana'
print("\nDictionary with new item added:", Dict)


# 3. Updating a value in the dictionary
Dict[3] = 'Priya'
print("\nDictionary with updated values:", Dict)


# 4. Accessing a value from the dictionary
print("\nAccessing one value in Dictionary:", Dict[1])


# 5. Deleting a value from the dictionary
del Dict[6]
print("\nDelete a value from a Dictionary:", Dict)


# 6. Creating a nested dictionary
Dict1 = {
    1: 'Karthika',
    2: 'Kalyani',
    3: {'Age': 21, 'Branch': 'CSE', 'Year': 'Third Year'}
}
print("\nNested Dictionary:", Dict1)


# 7. Accessing an element from a nested dictionary
print("\nAccessing an element of a Nested Dictionary:", Dict1[2])

#Output:
# Dictionary with each item as a pair: {1: 'Karthika', 2: 'Kalyani', 3: 'Aanisha', 4: 'Vidya', 5: 'Nandini'}

# Dictionary with new item added: {1: 'Karthika', 2: 'Kalyani', 3: 'Aanisha', 4: 'Vidya', 5: 'Nandini', 6: 'Noothana'}      

# Dictionary with updated values: {1: 'Karthika', 2: 'Kalyani', 3: 'Priya', 4: 'Vidya', 5: 'Nandini', 6: 'Noothana'}        

# Accessing one value in Dictionary: Karthika

# Delete a value from a Dictionary: {1: 'Karthika', 2: 'Kalyani', 3: 'Priya', 4: 'Vidya', 5: 'Nandini'}

# Nested Dictionary: {1: 'Karthika', 2: 'Kalyani', 3: {'Age': 21, 'Branch': 'CSE', 'Year': 'Third Year'}}

# Accessing an element of a Nested Dictionary: Kalyani