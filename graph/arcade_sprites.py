import arcade


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Arcade Sprite Demo"
PLAYER_SPEED = 5


class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.DARK_SLATE_GRAY)

        self.player_sprite = None
        self.enemy_sprite = None
        self.ball_sprite = None
        self.all_sprites = None

        self.move_left = False
        self.move_right = False
        self.move_up = False
        self.move_down = False

    def setup(self):
        self.all_sprites = arcade.SpriteList()

        self.player_sprite = arcade.SpriteSolidColor(40, 40, arcade.color.BLUE)
        self.player_sprite.center_x = 100
        self.player_sprite.center_y = 100
        self.all_sprites.append(self.player_sprite)

        self.enemy_sprite = arcade.SpriteSolidColor(40, 40, arcade.color.RED)
        self.enemy_sprite.center_x = 300
        self.enemy_sprite.center_y = 200
        self.all_sprites.append(self.enemy_sprite)

        self.ball_sprite = arcade.SpriteSolidColor(30, 30, arcade.color.GREEN)
        self.ball_sprite.center_x = 500
        self.ball_sprite.center_y = 400
        self.all_sprites.append(self.ball_sprite)

        self.ball_velocity = [3, 2]

    def on_draw(self):
        self.clear()
        self.all_sprites.draw()

    def on_update(self, delta_time):
        self._move_player()
        self._move_ball()
        self._clamp_player()
        self._check_collision()

    def _move_player(self):
        if self.move_left:
            self.player_sprite.center_x -= PLAYER_SPEED
        if self.move_right:
            self.player_sprite.center_x += PLAYER_SPEED
        if self.move_up:
            self.player_sprite.center_y += PLAYER_SPEED
        if self.move_down:
            self.player_sprite.center_y -= PLAYER_SPEED

    def _clamp_player(self):
        self.player_sprite.left = max(self.player_sprite.left, 0)
        self.player_sprite.right = min(self.player_sprite.right, SCREEN_WIDTH)
        self.player_sprite.bottom = max(self.player_sprite.bottom, 0)
        self.player_sprite.top = min(self.player_sprite.top, SCREEN_HEIGHT)

    def _move_ball(self):
        self.ball_sprite.center_x += self.ball_velocity[0]
        self.ball_sprite.center_y += self.ball_velocity[1]

        if self.ball_sprite.left <= 0 or self.ball_sprite.right >= SCREEN_WIDTH:
            self.ball_velocity[0] *= -1
        if self.ball_sprite.bottom <= 0 or self.ball_sprite.top >= SCREEN_HEIGHT:
            self.ball_velocity[1] *= -1

    def _check_collision(self):
        if arcade.check_for_collision(self.player_sprite, self.ball_sprite):
            self.ball_sprite.color = arcade.color.ORANGE
        else:
            self.ball_sprite.color = arcade.color.GREEN

    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.move_left = True
        elif key == arcade.key.RIGHT:
            self.move_right = True
        elif key == arcade.key.UP:
            self.move_up = True
        elif key == arcade.key.DOWN:
            self.move_down = True
        elif key == arcade.key.ESCAPE:
            arcade.close_window()

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.move_left = False
        elif key == arcade.key.RIGHT:
            self.move_right = False
        elif key == arcade.key.UP:
            self.move_up = False
        elif key == arcade.key.DOWN:
            self.move_down = False


def main():
    window = GameWindow(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
