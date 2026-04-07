from typing import Tuple

from .geometry import Vector, HasPosition

G = 6.6743e-11

class PointMass(HasPosition):
    def __init__(self, position: Tuple[float, float], mass: float = 0.0, velocity: Tuple[float, float] = (0.0, 0.0)):
        position_vec = Vector(*position)
        super().__init__(position_vec)
        self.mass = mass
        self.velocity = Vector(*velocity)

    def gravitational_acceleration_from(self, other: 'PointMass') -> Vector:
        displacement:   Vector  = self.displacement_from(other)
        distance:       float   = self.distance_from(other)
        return ( displacement / distance**3 ) * G * other.mass * (-1)
