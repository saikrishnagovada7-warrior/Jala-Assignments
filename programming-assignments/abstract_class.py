from abc import ABC, abstractmethod


# 1. Creating an abstract base class
class Polygon(ABC):  # base class / super class

    @abstractmethod
    def noofsides(self):
        pass


# 2. Creating Triangle subclass and overriding abstract method
class Triangle(Polygon):  # subclass

    def noofsides(self):
        print("Triangle: I have 3 sides")


# 3. Creating Pentagon subclass and overriding abstract method
class Pentagon(Polygon):  # subclass

    def noofsides(self):
        print("Pentagon: I have 5 sides")


# 4. Creating Hexagon subclass and overriding abstract method
class Hexagon(Polygon):  # subclass

    def noofsides(self):
        print("Hexagon: I have 6 sides")


# 5. Creating Quadrilateral subclass and overriding abstract method
class Quadrilateral(Polygon):  # subclass

    def noofsides(self):
        print("Quadrilateral: I have 4 sides")


# 6. Creating object of Triangle and calling method
R = Triangle()
R.noofsides()


# 7. Creating object of Quadrilateral and calling method
K = Quadrilateral()
K.noofsides()


# 8. Creating object of Pentagon and calling method
R = Pentagon()
R.noofsides()


# 9. Creating object of Hexagon and calling method
K = Hexagon()
K.noofsides()


#Output:
#Triangle: I have 3 sides
#Quadrilateral: I have 4 sides
#Pentagon: I have 5 sides
#Hexagon: I have 6 sides