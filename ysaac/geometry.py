from math import sqrt


class Vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x:>+8.2e},{self.y:>+8.2e})"

    def __add__(self, other: 'Vector'):
        return Vector(self.x + other.x, self.y + other.y)

    def __radd__(self, other: 'Vector'):
        return self.__add__(other)

    def __sub__(self, other: 'Vector'):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, by: float):
        return Vector(self.x*by, self.y*by)

    def __rmul__(self, by: float):
        return self.__mul__(by)

    def __truediv__(self, by: float):
        return Vector(self.x/by, self.y/by)

    def norm(self) -> float:
        return sqrt(self.x**2 + self.y**2)

    def unit_v(self):
        return self / self.norm()


class HasPosition:
    position: Vector

    def __init__(self, position: tuple[float, float]):
        self.position = Vector(*position)

    def displacement_from(self, other: 'HasPosition') -> Vector:
        return self.position - other.position

    def distance_from(self, other: 'HasPosition') -> float:
        return (self.position - other.position).norm()
