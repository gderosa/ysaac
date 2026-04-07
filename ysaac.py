from ysaac.geometry import Vector
from ysaac.dynamics import GravitationalPointMass, InertialPointMass
from ysaac.plotting import Plotting


def main() -> None:
    # Physics and geometry settings
    R               = 1.0
    R_MOON          = 0.5
    M               = 1.0
    M_MOON          = M * 0.23
    V0              = Vector(0.73, 0.09)
    POS0            = Vector(R*3.1, 0.0)
    EARTH           = GravitationalPointMass(mass=M,        position=Vector(0.0,  0.0)                )
    MOON            = GravitationalPointMass(mass=M_MOON,   position=Vector(19*R, 0.0)                )

    # Computation and output settings
    DELTA_T         = 0.0001
    ITERATIONS      = 12_000_000
    OUTPUT_EVERY    = 3000

    # Initialisation
    spaceship = InertialPointMass(position=POS0, velocity=V0)
    t = 0.0
    trajectory = []

    # Plot setup
    plotting = Plotting(EARTH, R, MOON, R_MOON)
    plotting.start()

    for n in range(ITERATIONS):
        t += DELTA_T
        spaceship.position += spaceship.velocity * DELTA_T
        acceleration = spaceship.gravitational_acceleration_from(EARTH) + spaceship.gravitational_acceleration_from(MOON)
        spaceship.velocity += acceleration * DELTA_T

        if not n % OUTPUT_EVERY:
            print(f"{spaceship.position.x}\t{spaceship.position.y}")
            trajectory.append((spaceship.position.x, spaceship.position.y))
            plotting.update(trajectory)

        if spaceship.distance_from(EARTH) < R:
            print(spaceship.position)
            print("Returned to EARTH")
            break
        if  spaceship.distance_from(MOON) < R_MOON:
            print(spaceship.position)
            print("Crashed into MOON")
            break

    Plotting.finalize()


if __name__ == "__main__":
    main()
