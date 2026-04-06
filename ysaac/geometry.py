from math import sqrt
from typing import Protocol

from pydantic import BaseModel

from .basic_types import Scalar, NonNegativeScalar


class Vector(BaseModel):
    x: float
    y: float

    # Allow positional args
    def __init__(self, *args, **kwargs):
        if len(args) == 2:
            x, y = args
            kwargs.update(x=x, y=y)
        super().__init__(**kwargs)

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, by: Scalar):
        return Vector(self.x*by, self.y*by)

    def __truediv__(self, by: Scalar):
        return Vector(self.x/by, self.y/by)

    def norm(self) -> NonNegativeScalar:
        return sqrt(self.x**2 + self.y**2)

    def unit_v(self):
        return self / self.norm()

Position = Vector

class HasPosition(Protocol):
    position: Position

class Displacement(NonNegativeScalar):
    def __new__(cls, value):
        return super().__new__(cls, value)

    @classmethod
    def between(cls, a: HasPosition, b: HasPosition) -> Vector:
        return a.position - b.position

class Distance(NonNegativeScalar):
    def __new__(cls, value):
        return super().__new__(cls, value)

    @classmethod
    def between(cls, a: HasPosition, b: HasPosition) -> NonNegativeScalar:
        return (a.position - b.position).norm()
