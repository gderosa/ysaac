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

class Mass(NonNegative):
    pass

@dataclass
class Vector:
    x: float
    y: float

@dataclass
class Position(Vector):
    pass

@dataclass
class Velocity(Vector):
    pass

@dataclass
class Acceleration(Vector):
    pass

@dataclass
class Force(Vector):
    pass

@dataclass
class PointMass:
    mass: Mass
    position: Position
    velocity: Velocity
