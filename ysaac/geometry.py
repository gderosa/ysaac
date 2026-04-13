from typing import Sequence
from math import sqrt

from attrs import define, field

from .algebra import Summable

@define(slots=True, frozen=True)
class Vector(Summable):
    x: float
    y: float

    # Operations

    @classmethod
    def zero(cls) -> 'Vector':
        return Vector(0.0, 0.0)

    def __add__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x + other.x, self.y + other.y)

    def __radd__(self, other: 'Vector') -> 'Vector':
        return self.__add__(other)

    def __neg__(self) -> 'Vector':
        return Vector(-self.x, -self.y)

    def __sub__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, by: float) -> 'Vector':
        return Vector(self.x * by, self.y * by)

    def __rmul__(self, by: float) -> 'Vector':
        return self.__mul__(by)

    def __truediv__(self, by: float) -> 'Vector':
        return Vector(self.x / by, self.y / by)

    def norm(self) -> float:
        return sqrt(self.x ** 2 + self.y ** 2)

    def unit_v(self) -> 'Vector':
        return self / self.norm()

    # Converters

    def __str__(self) -> str:
        return f"({self.x:>+8.2e},{self.y:>+8.2e})"

    @staticmethod
    def from_value(val: 'Sequence[float] | Vector') -> 'Vector':
        if isinstance(val, Sequence):
            return Vector(*val)
        elif isinstance(val, Vector):
            return val
        else:
            raise NotImplementedError(f"cannot convert {val} to Vector")


@define
class HasPosition:
    position: Vector = field(
        default=Vector(0.0 ,0.0),
        converter=Vector.from_value
    )

    def distance_from(self, other: 'HasPosition') -> float:
        return (self.position - other.position).norm()
