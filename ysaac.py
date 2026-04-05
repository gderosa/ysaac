from math import sqrt
from typing import cast
from dataclasses import dataclass

class Scalar(float):
    def __new__(cls, value):
        return super().__new__(cls, float(value))

class NonNegative(Scalar):
    def __new__(cls, value):
        value = float(value)
        if value < 0:
            raise ValueError("must be non-negative")
        return super().__new__(cls, value)

G = NonNegative(0.1)

class Mass(NonNegative):
    pass

class Distance(NonNegative):
    pass

@dataclass
class Vector:
    x: float
    y: float

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, by: Scalar|float):
        return Vector(self.x*by, self.y*by)

    def __truediv__(self, by: Scalar|float):
        return Vector(self.x/by, self.y/by)

    def norm(self) -> NonNegative:
        return NonNegative(sqrt(self.x**2 + self.y**2))

    def unit_v(self):
        return self / self.norm()

@dataclass
class Position(Vector):
    pass

def distance(a: Position, b: Position) -> Distance:
    return Distance((a - b).norm())

@dataclass
class Velocity(Vector):
    pass

@dataclass
class Acceleration(Vector):
    pass

@dataclass
class GravitationalPointMass:
    mass: Mass
    position: Position

@dataclass
class InertialPointMass:
    position: Position

    def gravitational_acceleration_from(self, other: GravitationalPointMass) -> Acceleration:
        _displacement = self.position - other.position
        _distance = distance(self.position, other.position)
        _result = ( _displacement / _distance**3 ) * G * (-1)
        return cast(Acceleration, _result)



R   = Distance( 1.0 )
M   = Mass(     1.0 )

V0  = Velocity( 1.0,    1.0 )





