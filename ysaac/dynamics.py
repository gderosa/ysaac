from attrs import define, field, setters, validators

from .geometry import Vector, HasPosition

G = 6.6743e-11


@define
class PointMass(HasPosition):
    mass: float = field(
        default=0.0,
        on_setattr=setters.frozen,
        validator=validators.ge(0)
    )
    velocity: Vector = field(
        default=Vector(0.0 ,0.0),
        converter=Vector.from_value
    )

    def __str__(self):
        return f"{self.position},v={self.velocity}"

    def gravitational_acceleration_from(self, other: 'PointMass') -> Vector:
        displacement:   Vector  = self.position - other.position
        distance:       float   = displacement.norm()
        return  -G * other.mass * displacement / distance**3

    def free_fall_step(self, time_interval: float, towards: list['PointMass']):
        self.position += self.velocity * time_interval
        acceleration = Vector(0.0, 0.0)
        for other in towards:
            acceleration += self.gravitational_acceleration_from(other)
        self.velocity += acceleration * time_interval
