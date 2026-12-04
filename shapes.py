from abc import ABC, abstractmethod
import math

class Shape(ABC):
    def __init__(self, size: int):
        if (size > 0):
            self._size = size
        else:
            raise ValueError

    @property
    def size(self) -> float:
        return self._size

    @abstractmethod
    def area() -> float:
        pass


class Square(Shape):
    def __init__(self, size):
        super().__init__(size)

    def area(self):
        return self.size**2


class Circle(Shape):
    def __init__(self, size):
        super().__init__(size)

    def area(self):
        return math.pi*self.size**2 


def total_area(shapes: list) -> float:
    total = 0
    for i in shapes:
        total += i.area()
    return total

#test abstract class
# print(Square(3).size, Circle(0), Shape(3).area())

# test kế thừa
# print(Square(3).area(), Circle(2).area(), Square(-1))

# test đa hình
# shapes = [Square(3), Circle(2)]
# shapes = []
# print(total_area(shapes))