import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)
    def perimeter(self):
        return 2 * math.pi * self.radius
radius_value = float(input("Enter the radius of the circle: "))
circle1 = Circle(radius_value)
print(f"\nArea of the circle: {circle1.area():.2f}")
print(f"Perimeter (Circumference) of the circle: {circle1.perimeter():.2f}")
