# 1. Creating a class with default constructor

from unicodedata import name

class A:
    # default constructor
    def __init__(self):
        self.name = "Krishna"

    # a method for printing data members
    def print_A(self):
        print(self.name)

# creating object of the class
obj = A()

# calling the instance method using the object obj
obj.print_A()


# 2. Inheritance example

class B(A):
    def __init__(self):
        self.name = "SS"

    def print_B(self):
        print(self.name)

obj1 = B()
obj1.print_B()


# 3. Demonstrating public, protected and private members

class C:
    # public data member
    name = None

    # protected data members
    _roll = None 

    # private data member
    __branch = None

    # constructor
    def __init__(self, name, roll, branch):
        self.name = name  
        self._roll = roll
        self.__branch = branch  

    def dsiplayName(self):
        print("Name:", self.name)

    # protected member function
    def _displayRoll(self):
        # accessing protected data members
        print("Roll:", self._roll)

    # private member function 
    def __displayBranch(self):
        # accessing private data members
        print("Branch:", self.__branch)

    # public member function
    def access__displayBranch(self):     
        # accessing private member function
        self.__displayBranch()


# 4. Inheriting class and accessing protected members

class D(C):
    def __init__(self, name, roll, branch):
        super().__init__(name, roll, branch)

    # public member function
    def access_displayRoll(self):            
        # accessing protected member functions of super class
        self._displayRoll()


# creating objects of the derived class    
obj = D("Sai", 28, "AIML")

# calling public member functions of the class  
obj.dsiplayName()
obj.access_displayRoll()
obj.access__displayBranch()

#Output:
# Krishna
# SS
# Name: Sai
# Roll: 28
# Branch: AIML

