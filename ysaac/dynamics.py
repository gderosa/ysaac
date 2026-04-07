from dataclasses import dataclass

from .geometry import distance, displacement, Vector

G = 1.0

@dataclass
class GravitationalPointMass:
    mass: float
    position: Vector

@dataclass
class InertialPointMass:
    position: Vector
    velocity: Vector

    def gravitational_acceleration_from(self, other: GravitationalPointMass) -> Vector:
        _displacement   = displacement( self, other)
        _distance       = distance(     self, other)
        return ( _displacement / _distance**3 ) * G * (-1)
