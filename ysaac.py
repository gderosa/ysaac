from math import sqrt

from pydantic import NonNegativeFloat, BaseModel

import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from ysaac.universe import G


Scalar = float
Time = Scalar
NonNegativeScalar = NonNegativeFloat
Mass = NonNegativeScalar
Distance = NonNegativeScalar
GravitationalConstant = NonNegativeScalar

class Vector(BaseModel):
    x: float
    y: float

    # Allow positional args
    def __init__(self, *args, **kwargs):
        if len(args) == 2:
            x, y = args
            kwargs.update(x=x, y=y)
        super().__init__(**kwargs)

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, by: Scalar):
        return Vector(self.x*by, self.y*by)

    def __truediv__(self, by: Scalar):
        return Vector(self.x/by, self.y/by)

    def norm(self) -> NonNegativeFloat:
        return sqrt(self.x**2 + self.y**2)

    def unit_v(self):
        return self / self.norm()

Position = Vector
Velocity = Vector
Acceleration = Vector

def distance(a: Position, b: Position) -> Distance:
    return (a - b).norm()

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


def main() -> None:
    R:          Distance    = 1.0
    R_MOON:     Distance    = 0.5
    M:          Mass        = 1.0
    DELTA_T:    Time        = 0.0001

    V0          = Velocity(0.51, 0.36)
    EARTH       = GravitationalPointMass(mass=M,        position=Position(0.0,  0.0)                )
    MOON        = GravitationalPointMass(mass=M/4.0,    position=Position(11*R, 0.0)                )

    spaceship   = InertialPointMass(                    position=Position(R*3,  0.0),   velocity=V0 )
    t = 0.0
    trajectory = []

    plt.ion()
    fig, ax = plt.subplots()
    earth_circle =  Circle((EARTH.position.x,    EARTH.position.y), float(R),        color="blue", alpha=0.5, label="Earth")
    moon_circle =   Circle((MOON.position.x,     MOON.position.y ), float(R_MOON),   color="grey", alpha=0.5, label="Moon")
    ax.add_patch(earth_circle)
    ax.add_patch(moon_circle)
    spaceship_plot = ax.scatter([], [], c="red", s=6.6, label="Spaceship path")
    ax.set_aspect("equal", "box")
    ax.set_xlim(-4.0, 14.0)
    ax.set_ylim(-5.0, 5.0)
    ax.set_title("Spaceship trajectory")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend(loc="upper right")
    fig.canvas.draw()
    plt.pause(0.001)

    for n in range(12_000_000):
        t += DELTA_T
        spaceship.position += spaceship.velocity * DELTA_T
        acceleration = spaceship.gravitational_acceleration_from(EARTH) + spaceship.gravitational_acceleration_from(MOON)
        spaceship.velocity += acceleration * DELTA_T

        if not n % 1900:
            print(f"{spaceship.position.x}\t{spaceship.position.y}", flush=True)
            trajectory.append((spaceship.position.x, spaceship.position.y))
            spaceship_plot.set_offsets(trajectory)

            x0, y0 = spaceship.position.x, spaceship.position.y
            xlim = ax.get_xlim()
            ylim = ax.get_ylim()
            if x0 < xlim[0] + 0.5 or x0 > xlim[1] - 0.5:
                ax.set_xlim(min(xlim[0], x0 - 1.0), max(xlim[1], x0 + 1.0))
            if y0 < ylim[0] + 0.5 or y0 > ylim[1] - 0.5:
                ax.set_ylim(min(ylim[0], y0 - 1.0), max(ylim[1], y0 + 1.0))

            fig.canvas.draw_idle()
            plt.pause(0.001)

        if distance(spaceship.position, EARTH.position) < R:
            print(spaceship.position)
            print("Returned to EARTH")
            break
        if  distance(spaceship.position, MOON.position) < R_MOON:
            print(spaceship.position)
            print("Crashed into MOON")
            break

    plt.ioff()
    plt.show()


if __name__ == "__main__":
    main()





