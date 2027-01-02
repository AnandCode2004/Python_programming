class Circle:
    PI = 3.14               # Class variable

    def __init__(self,A):   # Instance method
        self.Radius = A     # Instance variable

    def Area(self):         # Instance method
        return Circle.PI * self.Radius * self.Radius

print("Value of PI is : ",Circle.PI)

cobj = Circle(10.5)
print("Area is : ",cobj.Area())