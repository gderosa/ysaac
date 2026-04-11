from .geometry import Vector, HasPosition, distance

G = 6.6743e-11

class PointMass:
    def __init__(self, position: tuple[float, float], mass: float = 0.0, velocity: tuple[float, float] = (0.0, 0.0)):
        # validation
        if mass < 0:
            raise ValueError('mass must be positive')

        # immutable, internal value
        self._mass = mass

        # mutable
        self.position = Vector(*position)
        self.velocity = Vector(*velocity)

    @property
    def mass(self):  # Immutable mass, non relativistic
        return self._mass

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
