from dataclasses import dataclass

from .geometry import Position, Distance, Displacement
from .kinematics import Velocity, Acceleration

G = 1.0

@dataclass
class GravitationalPointMass:
    mass: float
    position: Position

@dataclass
class InertialPointMass:
    position: Position
    velocity: Velocity

    def gravitational_acceleration_from(self, other: GravitationalPointMass) -> Acceleration:
        _displacement   = Displacement  .between(self, other)
        _distance       = Distance      .between(self, other)
        return ( _displacement / _distance**3 ) * G * (-1)
