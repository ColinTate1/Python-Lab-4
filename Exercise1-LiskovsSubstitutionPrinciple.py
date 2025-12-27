class Shape:

    def __init__(self, shape_type):
        self.__shape_type = shape_type

    def get_type(self):
        return self.__shape_type

    def draw(self):
        pass

    def get_area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        Shape.__init__(self, "Rectangle")

        self.__width = width
        self.__height = height

    def draw(self):
        print('Imagine that this draws a rectangle')

    def get_area(self):
        return self.__width * self.__height
