from .geometry import Vector, HasPosition

G = 6.6743e-11

class PointMass(HasPosition):
    def __init__(self, position: tuple[float, float], mass: float = 0.0, velocity: tuple[float, float] = (0.0, 0.0)):
        super().__init__(position)
        self.mass = mass
        self.velocity = Vector(*velocity)

    def gravitational_acceleration_from(self, other: 'PointMass') -> Vector:
        displacement:   Vector  = self.displacement_from(other)
        distance:       float   = self.distance_from(other)
        return ( displacement / distance**3 ) * G * other.mass * (-1)
