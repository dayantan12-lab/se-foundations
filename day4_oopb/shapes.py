
from math import pi


class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement own area formula")

    def describe(self):
        return f"{type(self).__name__} with an area of {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)


square_1 = Square(2)
# print(square_1.area())


circle_1 = Circle(1)
# print(circle_1.area())
# print(circle_1.describe())
rectangle_1 = Rectangle(4, 5)

list_of_shapes = [circle_1, rectangle_1, square_1]

for shape in list_of_shapes:
    print(shape.describe())


print(isinstance(Square(2), Rectangle), isinstance(Square(2), Shape))
print(Square.__mro__)
Shape().area()
