import tkinter as tk


class Sprite:
    """A simple 2D sprite wrapper for a Tkinter Canvas."""

    def __init__(self, canvas, x, y, width, height, color="blue", tag=None):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.color = color
        self.tag = tag or f"sprite_{id(self)}"
        self.x = x
        self.y = y
        self._create_shape()

    def _create_shape(self):
        self.item = self.canvas.create_rectangle(
            self.x,
            self.y,
            self.x + self.width,
            self.y + self.height,
            fill=self.color,
            tags=self.tag,
        )

    def set_position(self, x, y):
        """Move the sprite to an absolute position."""
        dx = x - self.x
        dy = y - self.y
        self.x = x
        self.y = y
        self.canvas.move(self.item, dx, dy)

    def move(self, dx, dy):
        """Move the sprite by a delta amount."""
        self.x += dx
        self.y += dy
        self.canvas.move(self.item, dx, dy)

    def get_position(self):
        """Return the current top-left position of the sprite."""
        return self.x, self.y

    def set_color(self, color):
        """Change the sprite's fill color."""
        self.color = color
        self.canvas.itemconfigure(self.item, fill=color)


class Scene:
    """A simple 2D scene manager that updates sprites on a Canvas."""

    def __init__(self, width=640, height=480, title="Simple Sprite Demo"):
        self.root = tk.Tk()
        self.root.title(title)
        self.canvas = tk.Canvas(self.root, width=width, height=height, bg="white")
        self.canvas.pack()
        self.sprites = []
        self.running = False

    def add_sprite(self, sprite):
        self.sprites.append(sprite)
        return sprite

    def start(self, fps=60):
        self.running = True
        self._schedule_frame(int(1000 / fps))
        self.root.mainloop()

    def _schedule_frame(self, delay_ms):
        if not self.running:
            return
        self.update()
        self.root.after(delay_ms, lambda: self._schedule_frame(delay_ms))

    def update(self):
        """Override this method in subclasses to update sprite positions."""
        pass

    def stop(self):
        self.running = False
        self.root.quit()


class DemoScene(Scene):
    def __init__(self):
        super().__init__(width=640, height=480, title="Sprite Movement Example")
        self.player = self.add_sprite(Sprite(self.canvas, 50, 50, 40, 40, color="blue", tag="player"))
        self.enemy = self.add_sprite(Sprite(self.canvas, 250, 120, 40, 40, color="red", tag="enemy"))
        self.ball = self.add_sprite(Sprite(self.canvas, 400, 300, 30, 30, color="green", tag="ball"))
        self.ball_velocity = [3, 2]
        self.setup_controls()

    def setup_controls(self):
        self.root.bind("<Left>", lambda event: self.player.move(-10, 0))
        self.root.bind("<Right>", lambda event: self.player.move(10, 0))
        self.root.bind("<Up>", lambda event: self.player.move(0, -10))
        self.root.bind("<Down>", lambda event: self.player.move(0, 10))

    def update(self):
        px, py = self.player.get_position()
        if px < 0:
            self.player.set_position(0, py)
        if py < 0:
            self.player.set_position(px, 0)
        if px + self.player.width > 640:
            self.player.set_position(640 - self.player.width, py)
        if py + self.player.height > 480:
            self.player.set_position(px, 480 - self.player.height)

        bx, by = self.ball.get_position()
        vx, vy = self.ball_velocity
        new_x = bx + vx
        new_y = by + vy

        if new_x <= 0 or new_x + self.ball.width >= 640:
            vx = -vx
        if new_y <= 0 or new_y + self.ball.height >= 480:
            vy = -vy

        self.ball_velocity = [vx, vy]
        self.ball.move(vx, vy)

        self._check_collision()

    def _check_collision(self):
        if self._rect_collision(self.player, self.ball):
            self.ball.set_color("orange")
        else:
            self.ball.set_color("green")

    @staticmethod
    def _rect_collision(a, b):
        ax1, ay1 = a.get_position()
        ax2, ay2 = ax1 + a.width, ay1 + a.height
        bx1, by1 = b.get_position()
        bx2, by2 = bx1 + b.width, by1 + b.height
        return ax1 < bx2 and ax2 > bx1 and ay1 < by2 and ay2 > by1


if __name__ == "__main__":
    scene = DemoScene()
    scene.start(fps=60)
