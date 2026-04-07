from dataclasses import dataclass
from typing import Protocol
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

Position = Vector

class HasPosition(Protocol):
    position: Position

class Displacement(float):
    def __new__(cls, value):
        return super().__new__(cls, value)

    @classmethod
    def between(cls, a: HasPosition, b: HasPosition) -> Vector:
        return a.position - b.position

class Distance(float):
    def __new__(cls, value):
        return super().__new__(cls, value)

    @classmethod
    def between(cls, a: HasPosition, b: HasPosition) -> float:
        return (a.position - b.position).norm()
