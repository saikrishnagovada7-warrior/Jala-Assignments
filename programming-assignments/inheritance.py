# 1. Creating base class A with methods

class A():  
    def display(dp):
        print("Display Inside class A ")

    # class A show method    
    def show(self):
        print("Show Inside class A")


# 2. Creating subclass B inheriting from A

# Inherited or Sub class (Note A in bracket) 
class B(A): 
    def print(pt):
        print("Print Inside class B")    

    # class B show method
    def show(self):
        print("Show Inside class B")


# 3. Creating subclass C inheriting from B

# Inherited or Sub class (Note B in bracket) 
class C(B): 
          
    # class C show method
    def show(self):
        print("Show Inside class C ")


# 4. Driver code to create objects and call methods

s = A()
s.display()

k = B()
k.print()

g = C()   
g.show()


#Output:
# Display Inside class A 
# Print Inside class B
# Show Inside class C 