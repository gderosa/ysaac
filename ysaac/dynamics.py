from pydantic import BaseModel

from .basic_types import NonNegativeScalar
from .geometry import Position, distance
from .kinematics import Velocity, Acceleration


G = 1.0

Mass = NonNegativeScalar

class GravitationalPointMass(BaseModel):
    mass: Mass
    position: Position

class InertialPointMass(BaseModel):
    position: Position
    velocity: Velocity

    def gravitational_acceleration_from(self, other: GravitationalPointMass) -> Acceleration:
        _displacement = self.position - other.position
        _distance = distance(self.position, other.position)
        return ( _displacement / _distance**3 ) * G * (-1)
