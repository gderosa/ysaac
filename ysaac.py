import os
import shutil
import tomllib

from ysaac.dynamics import PointMass
from ysaac.plotting import Plotting

CONF_BASENAME = 'ysaac.cfg'

def main() -> None:
    # Config file
    conf = {}
    if not os.path.exists(f"{CONF_BASENAME}.toml"):
        shutil.copyfile(f"{CONF_BASENAME}.defaults.toml", f"{CONF_BASENAME}.toml")
    with open(f"{CONF_BASENAME}.toml", "rb") as f:
        conf = tomllib.load(f)

    # SI units

    # Physics and geometry settings
    R               = 6.371e6
    R_MOON          = 1.7374e6
    M               = 5.972e24
    M_MOON          = 7.34767309e22
    V0              = conf['spaceship']['V0']
    POS0            = conf['spaceship']['POS0']
    EARTH           = PointMass(mass=M,        position=(0.0,       0.0)                              )
    moon            = PointMass(mass=M_MOON,   position=(3.844e8,   0.0), velocity=(0.0,  1.02306e3)  )

    # Computation and output settings
    DELTA_T         = conf['general']['DELTA_T']
    ITERATIONS      = conf['general']['ITERATIONS']
    OUTPUT_EVERY    = conf['general']['OUTPUT_EVERY']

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
        spaceship   .free_fall_step(DELTA_T, towards=[EARTH, moon])
        moon        .free_fall_step(DELTA_T, towards=[EARTH])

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
