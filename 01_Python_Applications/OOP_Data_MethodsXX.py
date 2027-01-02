class Circle:
    PI = 3.14               # Class variable

    def __init__(self,A):   # Instance method
        self.Radius = A     # Instance variable

    def Area(self):         # Instance method
        return Circle.PI * self.Radius * self.Radius

    @classmethod
    def DisplayInfo(cls):   # class method
        print("A circle is a closed, two-dimensional shape")

print("Value of PI is : ",Circle.PI)
Circle.DisplayInfo()

cobj = Circle(10.5)
print("Area is : ",cobj.Area())