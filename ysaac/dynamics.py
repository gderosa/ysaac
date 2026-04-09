from .geometry import Vector, HasPosition

G = 6.6743e-11

class PointMass(HasPosition):
    def __init__(self, position: tuple[float, float], mass: float = 0.0, velocity: tuple[float, float] = (0.0, 0.0)):
        # validation
        if mass < 0:
            raise ValueError('mass must be positive')

        super().__init__(position)

        # Immutable mass, non relativistic
        self._mass = mass

        # mutable
        self.velocity = Vector(*velocity)

    @property
    def mass(self):
        return self._mass

    def __str__(self):
        return f"pos={self.position},v={self.velocity}"

    def gravitational_acceleration_from(self, other: 'PointMass') -> Vector:
        displacement:   Vector  = self.displacement_from(other)
        distance:       float   = self.distance_from(other)
        return ( displacement / distance**3 ) * G * other.mass * (-1)
