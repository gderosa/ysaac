class Scalar(float):
    def __new__(cls, value):
        value = float(value)
        return super().__new__(cls, value)

class NonNegative(Scalar):
    def __new__(cls, value):
        value = float(value)
        if value < 0:
            raise ValueError("must be non-negative")
        return super().__new__(cls, value)

class Mass(NonNegative):
    pass

class Vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

class Position(Vector):
    pass

class Velocity(Vector):
    pass

class Acceleration(Vector):
    pass

class Force(Vector):
    pass

class PointMass:
    def __init__(self, mass: Mass, position: Position, velocity: Velocity):
        self.mass = mass
        self.position = position
        self.velocity = velocity



