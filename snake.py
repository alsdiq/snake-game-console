import os
import sys
import time
import random
import threading

# Try to use platform-specific input handling
if os.name == 'nt':  # Windows
    import msvcrt
    def get_key():
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b'\xe0':
                key = msvcrt.getch()
                return {b'H': 'UP', b'P': 'DOWN', b'K': 'LEFT', b'M': 'RIGHT'}.get(key)
            return key.decode('utf-8', errors='ignore')
        return None
else:  # Unix/Linux/Mac
    import tty
    import termios
    import select
    def get_key():
        if select.select([sys.stdin], [], [], 0)[0]:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, termios.tcgetattr(sys.stdin))
            if ch == '\x1b':
                extra = sys.stdin.read(2) if select.select([sys.stdin], [], [], 0.05)[0] else ''
                return {('[A'): 'UP', '[B': 'DOWN', '[D': 'LEFT', '[C': 'RIGHT'}.get(extra)
            return ch
        return None

# ── Game Constants ─────────────────────────────────────────────────────────────
WIDTH  = 40
HEIGHT = 20
SNAKE  = 'O'
HEAD   = '@'
FOOD   = '*'
WALL   = '#'
EMPTY  = ' '

SPEED_NORMAL = 0.15
SPEED_FAST   = 0.08

UP    = ( 0, -1)
DOWN  = ( 0,  1)
LEFT  = (-1,  0)
RIGHT = ( 1,  0)

OPPOSITES = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

class SnakeGame:
    def __init__(self):
        self.reset()

    def reset(self):
        mid_x = WIDTH  // 2
        mid_y = HEIGHT // 2
        self.snake     = [(mid_x, mid_y), (mid_x - 1, mid_y), (mid_x - 2, mid_y)]
        self.direction = RIGHT
        self.next_dir  = RIGHT
        self.food      = self._place_food()
        self.score     = 0
        self.level     = 1
        self.game_over = False
        self.paused    = False
        self.speed     = SPEED_NORMAL

    def _place_food(self):
        snake_set = set(self.snake) if hasattr(self, 'snake') else set()
        while True:
            pos = (random.randint(1, WIDTH - 2), random.randint(1, HEIGHT - 2))
            if pos not in snake_set:
                return pos

    def _update_direction(self, new_dir):
        if new_dir and new_dir != OPPOSITES.get(self.direction):
            self.next_dir = new_dir

    def step(self):
        if self.game_over or self.paused:
            return

        self.direction = self.next_dir
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Wall collision
        if new_head[0] <= 0 or new_head[0] >= WIDTH - 1 or \
           new_head[1] <= 0 or new_head[1] >= HEIGHT - 1:
            self.game_over = True
            return

        # Self collision
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        # Food eaten
        if new_head == self.food:
            self.score += 10 * self.level
            self.food = self._place_food()
            # Level up every 50 points
            self.level = self.score // 50 + 1
            self.speed = max(0.05, SPEED_NORMAL - (self.level - 1) * 0.01)
        else:
            self.snake.pop()

    def render(self):
        grid = [[EMPTY] * WIDTH for _ in range(HEIGHT)]

        # Walls
        for x in range(WIDTH):
            grid[0][x] = WALL
            grid[HEIGHT - 1][x] = WALL
        for y in range(HEIGHT):
            grid[y][0] = WALL
            grid[y][WIDTH - 1] = WALL

        # Food
        fx, fy = self.food
        grid[fy][fx] = FOOD

        # Snake body
        for i, (x, y) in enumerate(self.snake):
            grid[y][x] = HEAD if i == 0 else SNAKE

        # Build output
        lines = []
        lines.append(f"  SNAKE GAME  |  Score: {self.score:>5}  |  Level: {self.level}  |  Length: {len(self.snake)}")
        lines.append("")
        for row in grid:
            lines.append(''.join(row))
        lines.append("")
        lines.append("  [W/↑] Up  [S/↓] Down  [A/←] Left  [D/→] Right  [P] Pause  [Q] Quit")

        if self.paused:
            lines.append("              *** PAUSED — press P to resume ***")
        if self.game_over:
            lines.append(f"          *** GAME OVER! Final Score: {self.score} ***  [R] Restart  [Q] Quit")

        os.system('cls' if os.name == 'nt' else 'clear')
        print('\n'.join(lines))

    def handle_input(self, key):
        if key is None:
            return
        key = key.upper() if isinstance(key, str) else key
        dir_map = {
            'W': UP,    'UP': UP,
            'S': DOWN,  'DOWN': DOWN,
            'A': LEFT,  'LEFT': LEFT,
            'D': RIGHT, 'RIGHT': RIGHT,
        }
        if key in dir_map:
            self._update_direction(dir_map[key])
        elif key == 'P':
            self.paused = not self.paused
        elif key == 'R' and self.game_over:
            self.reset()
        elif key == 'Q':
            sys.exit(0)

def main():
    game = SnakeGame()
    print("Welcome to Snake! Press any key to start...")
    time.sleep(1)

    last_step = time.time()

    while True:
        key = get_key()
        game.handle_input(key)

        now = time.time()
        if now - last_step >= game.speed:
            game.step()
            game.render()
            last_step = now

        time.sleep(0.01)

if __name__ == '__main__':
    main()
