from math import sqrt

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height

    @width.setter
    def width(self, value):
        self._width = value

    @height.setter
    def height(self, value):
        self._height = value

    def set_height(self, value):
        self._height = value

    def set_width(self, value):
        self._width = value

    def get_area(self):
        return (self._width * self._height)

    def get_perimeter(self):
        return 2 * (self._width + self._height)

    def get_diagonal(self):
        return sqrt((self._width ** 2) + (self._height ** 2))

    def get_picture(self):
        if self._width > 50 or self._height > 50:
            return 'Too big for picture.'
        else:
            star_list = []
            for i in range(0, (self._height)):
                star_list.append(self._width * '*')
                i += 1

            star_format = '\n'.join(star_list)
            return star_format + '\n'

    def get_amount_inside(self, shape):
        shape_area = shape.get_area()
        self_area = self.get_area()
        amount_inside = self_area // shape_area

        return amount_inside
           
            

    def __str__(self):
        return f'Rectangle(width={self._width}, height={self._height})'


class Square(Rectangle):
    def __init__(self, side):
        self.side = side
        super().__init__(side, side)

    @property
    def side(self):
        return self._side

    @side.setter
    def side(self, value):
        self._side = value

    def set_side(self, value):
        self._side = value
        self._width = value
        self._height = value

    def set_width(self, value):
        self._width = value
        self._height = value
        self._side = value

    def set_height(self, value):
        self._width = value
        self._height = value
        self._side = value

    def __str__(self):
        return f'Square(side={self._side})'
        
        
    

'''Test Cases'''

rect = Rectangle(10, 5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))

print(Rectangle(15,10).get_amount_inside(Square(5)))
print(Rectangle(4,8).get_amount_inside(Rectangle(3,6)))
print(Rectangle(2,3).get_amount_inside(Rectangle(3,6)))
