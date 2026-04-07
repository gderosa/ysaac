from dataclasses import dataclass
from math import sqrt

@dataclass
class Vector:
    x: float
    y: float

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

@dataclass
class HasPosition:
    position: Vector

    def displacement_from(self, other: 'HasPosition') -> Vector:
        return self.position - other.position

    def distance_from(self, other: 'HasPosition') -> float:
        return (self.position - other.position).norm()
