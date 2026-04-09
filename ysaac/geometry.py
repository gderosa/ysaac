from math import sqrt

class Vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x:>12.2e}, {self.y:>12.2e})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, by: float):
        return Vector(self.x*by, self.y*by)

    def __truediv__(self, by: float):
        return Vector(self.x/by, self.y/by)

    def norm(self) -> float:
        return sqrt(self.x**2 + self.y**2)

    def unit_v(self):
        return self / self.norm()

class HasPosition:
    def __init__(self, position: tuple[float, float]):
        self.position = Vector(*position)

    def displacement_from(self, other: 'HasPosition') -> Vector:
        return self.position - other.position

    def distance_from(self, other: 'HasPosition') -> float:
        return (self.position - other.position).norm()
