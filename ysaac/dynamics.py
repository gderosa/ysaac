from dataclasses import dataclass

from .geometry import Vector, HasPosition

G = 6.6743e-11

@dataclass
class GravitationalPointMass(HasPosition):
    mass: float

@dataclass
class InertialPointMass(HasPosition):
    velocity: Vector

    def gravitational_acceleration_from(self, other: GravitationalPointMass) -> Vector:
        displacement:   Vector  = self.displacement_from(other)
        distance:       float   = self.distance_from(other)
        return ( displacement / distance**3 ) * G * other.mass * (-1)
