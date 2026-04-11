import matplotlib.pyplot as plt
from matplotlib.patches import Circle, RegularPolygon

from .geometry  import HasPosition

class Plotting:
    def __init__(self, earth: HasPosition, r_earth: float, moon: HasPosition, r_moon: float, spaceship: HasPosition) -> None:
        plt.ion()
        self.fig, self.ax = plt.subplots()
        self.earth_circle =  Circle((earth.position.x, earth.position.y), r_earth, color="blue", alpha=0.5, label="Earth")
        self.moon_circle = Circle((moon.position.x, moon.position.y ), r_moon, color="black", alpha=0.5, label="Moon")
        self.spaceship_icon = RegularPolygon((spaceship.position.x, spaceship.position.y ), 3, radius=r_earth*0.3, color="green", alpha=0.9, label="Spaceship")
        self.ax.add_patch(self.earth_circle)
        self.ax.add_patch(self.moon_circle)
        self.ax.add_patch(self.spaceship_icon)
        self.moon = moon
        self.r_earth = r_earth
        self.r_moon = r_moon
        self.spaceship_plot = self.ax.scatter([], [], c="red", s=0.05, alpha=0.5, label="Spaceship path")
        self.ax.set_aspect("equal", "box")
        self.ax.set_xlim(-2*r_earth, moon.position.x + 2*r_moon)
        self.ax.set_ylim(-moon.position.x/8, moon.position.x/8)
        self.ax.set_title("Spaceship and Moon trajectory")
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.legend(loc="upper right")

    def start(self) -> None:
        self.fig.canvas.draw()
        plt.pause(1.5)  # give also some time to move the window manually in demos etc.

    def update(self, trajectory, t) -> None:
        self.spaceship_plot.set_offsets(trajectory)
        self.moon_circle.set_center((self.moon.position.x, self.moon.position.y))
        x, y = trajectory[-1]
        self.spaceship_icon.xy = (x, y)
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        x_min = min(xlim[0], x - 1.0, self.moon.position.x - 2*self.r_moon)
        x_max = max(xlim[1], x + 1.0, self.moon.position.x + 2*self.r_moon)
        y_min = min(ylim[0], y - 1.0, self.moon.position.y - 2*self.r_moon)
        y_max = max(ylim[1], y + 1.0, self.moon.position.y + 2*self.r_moon)
        self.ax.set_xlim(x_min, x_max)
        self.ax.set_ylim(y_min, y_max)
        self.ax.set_title(f"Spaceship and Moon after {int(t/86400)} days" )
        self.fig.canvas.draw_idle()
        plt.pause(0.001)

    @classmethod
    def finalize(cls) -> None:
        plt.ioff()
        plt.show()