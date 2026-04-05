from math import sqrt
from dataclasses import dataclass

Scalar = float

class NonNegative(Scalar):
    def __new__(cls, value):
        value = float(value)
        if value < 0:
            raise ValueError("must be non-negative")
        return super().__new__(cls, value)

G = NonNegative(1.0)
DELTA_T = NonNegative(0.0001)

Mass = NonNegative
Distance = NonNegative

@dataclass
class Vector:
    x: float
    y: float

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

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

Position = Vector

def distance(a: Position, b: Position) -> Distance:
    return Distance((a - b).norm())

Velocity = Vector
Acceleration = Vector

@dataclass
class GravitationalPointMass:
    mass: Mass
    position: Position

@dataclass
class InertialPointMass:
    position: Position
    velocity: Velocity

    def gravitational_acceleration_from(self, other: GravitationalPointMass) -> Acceleration:
        _displacement = self.position - other.position
        _distance = distance(self.position, other.position)
        return ( _displacement / _distance**3 ) * G * (-1)


R   = Distance( 1.0 )
M   = Mass(     1.0 )

V0  = Velocity( 0.1,    0.5 )


rocket = InertialPointMass(Position(R*4, 0.0), V0)
EARTH = GravitationalPointMass(M, Position(0.0, 0.0))
t = 0.0

for n in range(12000000):
    t += DELTA_T
    rocket.position += rocket.velocity * DELTA_T
    acceleration = rocket.gravitational_acceleration_from(EARTH)
    rocket.velocity += acceleration * DELTA_T

    if not n % 10000:
        print(f"{rocket.position.x}\t{rocket.position.y}", flush=True)

    if distance(rocket.position, EARTH.position) < R:
        print(rocket.position)
        print("Returned to EARTH")
        break





