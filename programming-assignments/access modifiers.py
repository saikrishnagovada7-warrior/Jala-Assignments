# super class

# 1. Defining a superclass with public, protected, and private members
class Super:
     
    # public data member
    var1 = None

    # protected data member
    _var2 = None
      
    # private data member
    __var3 = None
     
    # constructor
    def __init__(self, var1, var2, var3): 
        self.var1 = var1
        self._var2 = var2
        self.__var3 = var3
     
    # public member function  
    def displayPublicMembers(self):
        print("Public Data Member:", self.var1)
        
    # protected member function  
    def _displayProtectedMembers(self):
        print("Protected Data Member:", self._var2)
      
    # private member function  
    def __displayPrivateMembers(self):
        print("Private Data Member:", self.__var3)
 
    # public member function to access private members
    def accessPrivateMembers(self):    
        self.__displayPrivateMembers()


# 2. Creating a derived class (inheritance)
class Sub(Super):
  
    # constructor
    def __init__(self, var1, var2, var3):
        Super.__init__(self, var1, var2, var3)
           
    # public function to access protected members
    def accessProtectedMembers(self):
        self._displayProtectedMembers()


# 3. Creating object of derived class
obj = Sub("KG", 5, "KG !")


# 4. Accessing public member function
obj.displayPublicMembers()


# 5. Accessing protected member function using derived class method
obj.accessProtectedMembers()


# 6. Accessing private member function through public method
obj.accessPrivateMembers()


# 7. Accessing protected data member directly using object
print("Object is accessing protected member:", obj._var2)


# 8. Trying to access private member directly (will give error)
# print(obj.__var3)


#Output:
# Public Data Member: KG
# Protected Data Member: 5
# Private Data Member: KG !
# Object is accessing protected member: 5