from dataclasses import dataclass

from .geometry import Distance, Displacement, Vector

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
        _displacement   = Displacement  .between(self, other)
        _distance       = Distance      .between(self, other)
        return ( _displacement / _distance**3 ) * G * (-1)
