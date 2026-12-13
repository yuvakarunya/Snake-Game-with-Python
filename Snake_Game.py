
from tkinter import *
import random

root = Tk()
root.title("Snake Game")
root.geometry("620x500")
root.resizable(False, False)
root.configure(bg="black")

width = 600
height = 400
size = 20

score = 0
snake = [[100, 100], [80, 100], [60, 100]]
food = [200, 100]
direction = "Right"
running = False

canvas = Canvas(
    root,
    width=width,
    height=height,
    bg="black",
    highlightthickness=0
)
canvas.pack(padx=10, pady=10)

score_text = Label(
    root,
    text="SCORE: 0",
    font=("Courier", 18, "bold"),
    bg="black",
    fg="#00ff00"
)
score_text.pack()

message = Label(
    root,
    text="PRESS SPACE TO START",
    font=("Courier", 12, "bold"),
    bg="black",
    fg="white"
)
message.pack(pady=5)


def draw_game():
    canvas.delete("all")

    for x, y in snake:
        canvas.create_rectangle(
            x, y, x + size, y + size,
            fill="#00ff00",
            outline="#003300"
        )

    canvas.create_rectangle(
        food[0], food[1],
        food[0] + size, food[1] + size,
        fill="red",
        outline="darkred"
    )


def make_food():
    global food

    positions = []

    for y in range(0, height, size):
        for x in range(0, width, size):
            if [x, y] not in snake:
                positions.append([x, y])

    if positions:
        food = random.choice(positions)


def move():
    global snake, score, running

    if not running:
        return

    head = snake[0].copy()

    if direction == "Up":
        head[1] -= size
    elif direction == "Down":
        head[1] += size
    elif direction == "Left":
        head[0] -= size
    elif direction == "Right":
        head[0] += size

    if (
        head[0] < 0 or head[0] >= width
        or head[1] < 0 or head[1] >= height
    ):
        end_game()
        return

    if head in snake[:-1] and head != food:
        end_game()
        return

    snake.insert(0, head)

    if head == food:
        score += 10
        score_text.config(text="SCORE: " + str(score))
        make_food()
    else:
        snake.pop()

    draw_game()

    root.after(120, move)


def change_direction(event):
    global direction

    key = event.keysym.lower()

    if key in ["up", "w"] and direction != "Down":
        direction = "Up"

    elif key in ["down", "s"] and direction != "Up":
        direction = "Down"

    elif key in ["left", "a"] and direction != "Right":
        direction = "Left"

    elif key in ["right", "d"] and direction != "Left":
        direction = "Right"


def start_game(event=None):
    global snake, score, direction, running

    if running:
        return

    snake = [[100, 100], [80, 100], [60, 100]]
    score = 0
    direction = "Right"
    running = True

    score_text.config(text="SCORE: 0")
    message.config(text="")

    make_food()
    draw_game()
    move()


def end_game():
    global running

    running = False

    canvas.create_text(
        width // 2,
        height // 2,
        text="GAME OVER",
        fill="red",
        font=("Courier", 30, "bold")
    )

    message.config(text="PRESS SPACE TO RESTART")


root.bind("<Up>", change_direction)
root.bind("<Down>", change_direction)
root.bind("<Left>", change_direction)
root.bind("<Right>", change_direction)

root.bind("<w>", change_direction)
root.bind("<a>", change_direction)
root.bind("<s>", change_direction)
root.bind("<d>", change_direction)

root.bind("<space>", start_game)

draw_game()

root.mainloop()
