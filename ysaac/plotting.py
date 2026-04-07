import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from .dynamics import GravitationalPointMass

class Plotting:
    def __init__(self, earth: GravitationalPointMass, r_earth: float, moon: GravitationalPointMass, r_moon: float) -> None:
        plt.ion()
        self.fig, self.ax = plt.subplots()
        earth_circle =  Circle((earth.position.x, earth.position.y), r_earth, color="blue", alpha=0.5, label="Earth")
        moon_circle =   Circle((moon.position.x, moon.position.y ), r_moon, color="grey", alpha=0.5, label="Moon")
        self.ax.add_patch(earth_circle)
        self.ax.add_patch(moon_circle)
        self.spaceship_plot = self.ax.scatter([], [], c="red", s=6.6, label="Spaceship path")
        self.ax.set_aspect("equal", "box")
        self.ax.set_xlim(-2*r_earth, moon.position.x + 2*r_moon)
        self.ax.set_ylim(-moon.position.x/8, moon.position.x/8)
        self.ax.set_title("Spaceship trajectory")
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.legend(loc="upper right")

    def start(self) -> None:
        self.fig.canvas.draw()
        plt.pause(3)  # give also some time to move the window manually in demos etc.

    def update(self, trajectory, t) -> None:
        self.spaceship_plot.set_offsets(trajectory)
        x0, y0 = trajectory[-1]
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        if x0 < xlim[0] + 0.5 or x0 > xlim[1] - 0.5:
            self.ax.set_xlim(min(xlim[0], x0 - 1.0), max(xlim[1], x0 + 1.0))
        if y0 < ylim[0] + 0.5 or y0 > ylim[1] - 0.5:
            self.ax.set_ylim(min(ylim[0], y0 - 1.0), max(ylim[1], y0 + 1.0))
        self.ax.set_title(f"Spaceship trajectory after {int(t/86400)} days" )
        self.fig.canvas.draw_idle()
        plt.pause(0.001)

    @classmethod
    def finalize(cls) -> None:
        plt.ioff()
        plt.show()