import random
import tkinter as tk

N = 21          # board size (cells)
CELL = 22       # cell size (pixels)
SPEED = 120     # milliseconds per move (lower = faster)

DIRS = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0),
        "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}


class Snake:
    def __init__(self, root):
        self.root = root
        root.title("Snake")
        root.resizable(False, False)
        self.label = tk.Label(root, font=("Verdana", 14))
        self.label.pack(pady=6)
        self.canvas = tk.Canvas(root, width=N * CELL, height=N * CELL,
                                bg="#0b1a17", highlightthickness=0)
        self.canvas.pack(padx=10, pady=(0, 10))
        root.bind("<Key>", self.on_key)
        self.best = 0
        self.reset()
        self.tick()

    def reset(self):
        self.snake = [(10, 10), (9, 10), (8, 10)]
        self.dir = self.next = (1, 0)
        self.score = 0
        self.over = False
        self.paused = False
        self.place_food()
        self.draw()

    def place_food(self):
        free = [(x, y) for x in range(N) for y in range(N)
                if (x, y) not in self.snake]
        self.food = random.choice(free)

    def on_key(self, e):
        key = e.keysym if e.keysym in DIRS else e.char
        if key in DIRS:
            d = DIRS[key]
            if (d[0] + self.dir[0], d[1] + self.dir[1]) != (0, 0):
                self.next = d
        elif e.keysym == "space":
            self.paused = not self.paused
            self.draw()
        elif e.keysym in ("r", "Return") and self.over:
            self.reset()

    def tick(self):
        if not self.over and not self.paused:
            self.step()
        self.root.after(SPEED, self.tick)

    def step(self):
        self.dir = self.next
        head = (self.snake[0][0] + self.dir[0], self.snake[0][1] + self.dir[1])
        if (not 0 <= head[0] < N or not 0 <= head[1] < N
                or head in self.snake):
            self.over = True
            self.best = max(self.best, self.score)
        else:
            self.snake.insert(0, head)
            if head == self.food:
                self.score += 1
                self.place_food()
            else:
                self.snake.pop()
        self.draw()

    def draw(self):
        c = self.canvas
        c.delete("all")
        for i in range(N):
            for j in range(N):
                if (i + j) % 2:
                    c.create_rectangle(i * CELL, j * CELL,
                                       (i + 1) * CELL, (j + 1) * CELL,
                                       fill="#13302a", outline="")
        fx, fy = self.food
        c.create_oval(fx * CELL + 3, fy * CELL + 3,
                      (fx + 1) * CELL - 3, (fy + 1) * CELL - 3,
                      fill="#ff7a59", outline="")
        for i, (x, y) in enumerate(self.snake):
            c.create_rectangle(x * CELL + 1, y * CELL + 1,
                               (x + 1) * CELL - 1, (y + 1) * CELL - 1,
                               fill="#e8fff3" if i == 0 else "#7be0b0",
                               outline="")
        if self.over or self.paused:
            text = "Game over\nPress R to restart" if self.over else "Paused"
            c.create_text(N * CELL / 2, N * CELL / 2, text=text,
                          fill="white", font=("Verdana", 20, "bold"),
                          justify="center")
        self.label.config(text=f"Score: {self.score}    Best: {self.best}")


if __name__ == "__main__":
    root = tk.Tk()
    Snake(root)
    root.mainloop()
