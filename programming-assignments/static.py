# 1. Define a static variable and access that through a class.

class Python:
    # Access through class    
    staticVariable = 69 

print(Python.staticVariable)


# 2. Change within an class

Python.staticVariable = 22
print(Python.staticVariable) # Gives 22


# 3. Access through an instance

instance = Python()
print(instance.staticVariable) # Gives 22


# 4. Change within an instance

instance.staticVariable = 16
print(instance.staticVariable) # Gives 16
print(Python.staticVariable) #Gives 22


#Output:
# 69
# 22
# 22
# 16
# 22