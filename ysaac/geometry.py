from dataclasses import dataclass
from math import sqrt

from attrs import define, field


@dataclass(slots=True, frozen=True)
class Vector:
    x: float
    y: float

    def __str__(self) -> str:
        return f"({self.x:>+8.2e},{self.y:>+8.2e})"

    def __add__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x + other.x, self.y + other.y)

    def __radd__(self, other: 'Vector') -> 'Vector':
        return self.__add__(other)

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

    @staticmethod
    def from_value(val: 'tuple[float, float] | Vector') -> 'Vector':
        if isinstance(val, tuple):
            return Vector(*val)
        elif isinstance(val, Vector):
            return val
        else:
            return NotImplemented


@define
class HasPosition:
    position: Vector = field(
        default=Vector(0.0 ,0.0),
        converter=Vector.from_value
    )

    def distance_from(self, other: 'HasPosition') -> float:
        return (self.position - other.position).norm()
