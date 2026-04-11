from ysaac.dynamics import PointMass
from ysaac.plotting import Plotting


def main() -> None:
    # SI units

    # Physics and geometry settings
    R               = 6.371e6
    R_MOON          = 1.7374e6
    M               = 5.972e24
    M_MOON          = 7.34767309e22
    V0              = (8.82e3, 0.0)
    POS0            = (0, -1e7)
    EARTH           = PointMass(mass=M,        position=(0.0,       0.0)                              )
    moon            = PointMass(mass=M_MOON,   position=(3.844e8,   0.0), velocity=(0.0,  1.02306e3)  )

    # Computation and output settings
    DELTA_T         = 1.0
    ITERATIONS      = 12_000_000
    OUTPUT_EVERY    = 900

    # Initialisation
    spaceship = PointMass(position=POS0, velocity=V0)
    t = 0.0
    trajectory = []

    # Plot setup
    plotting = Plotting(EARTH, R, moon, R_MOON, spaceship)
    plotting.start()

    def log(extra_msg=None):
        print(f"Ship:{spaceship} Moon:{moon} t={t}")
        if extra_msg:
            print(extra_msg)

    def update(extra_msg=None):
        trajectory.append((spaceship.position.x, spaceship.position.y))
        plotting.update(trajectory, t)
        log(extra_msg)

    for n in range(ITERATIONS):
        t += DELTA_T

        spaceship.position += spaceship.velocity * DELTA_T
        acceleration = spaceship.gravitational_acceleration_from(EARTH) + spaceship.gravitational_acceleration_from(moon)
        spaceship.velocity += acceleration * DELTA_T

        moon.position += moon.velocity * DELTA_T
        moon_acceleration = moon.gravitational_acceleration_from(EARTH)
        moon.velocity += moon_acceleration * DELTA_T

        if not n % OUTPUT_EVERY:
            update()

        if spaceship.distance_from(EARTH) < R:
            update("Returned to EARTH")
            break
        if  spaceship.distance_from(moon) < R_MOON:
            update("Crashed into MOON")
            break

    Plotting.finalize()


if __name__ == "__main__":
    main()
