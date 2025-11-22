# 📌 Snake Game - FULL WORKING VERSION (Movement + Food + Growth + Speed Control)

import random
import time

WIDTH = 600
HEIGHT = 600
CELL = 20

snake = [(10, 10)]
direction = "right"
score = 0

# Food
food = (random.randint(0, WIDTH//CELL - 1), random.randint(0, HEIGHT//CELL - 1))

# Movement timing
last_move = time.time()
speed = 0.15   # seconds per move (you can reduce to 0.10 to make it faster)


def update():
    """Runs every frame. But we only move the snake every 'speed' seconds."""
    global last_move

    if time.time() - last_move > speed:
        last_move = time.time()
        move_snake()
        check_food()
        check_death()


def move_snake():
    """Move the snake one cell in the current direction."""
    global snake, direction

    head_x, head_y = snake[0]

    # Move based on direction
    if direction == "right":
        head_x += 1
    elif direction == "left":
        head_x -= 1
    elif direction == "up":
        head_y -= 1
    elif direction == "down":
        head_y += 1

    new_head = (head_x, head_y)
    snake.insert(0, new_head)   # Add new head

    # Remove tail (unless eating)
    if new_head != food:
        snake.pop()


def check_food():
    """If snake touches food, grow + respawn food."""
    global food, score

    if snake[0] == food:
        score += 1
        food = (
            random.randint(0, WIDTH//CELL - 1),
            random.randint(0, HEIGHT//CELL - 1)
        )


def check_death():
    """Reset game if snake dies."""
    x, y = snake[0]

    # Hit wall
    if x < 0 or y < 0 or x >= WIDTH//CELL or y >= HEIGHT//CELL:
        reset_game()

    # Hit itself
    if snake[0] in snake[1:]:
        reset_game()


def reset_game():
    """Restart everything."""
    global snake, direction, score
    snake = [(10, 10)]
    direction = "right"
    score = 0


def draw():
    """Everything we see on screen."""
    screen.clear()

    # Draw snake
    for x, y in snake:
        screen.draw.filled_rect(Rect((x * CELL, y * CELL), (CELL, CELL)), "green")

    # Draw food
    fx, fy = food
    screen.draw.filled_rect(Rect((fx * CELL, fy * CELL), (CELL, CELL)), "red")

    # Draw score
    screen.draw.text(f"Score: {score}", (10, 10), color="white", fontsize=30)


def on_key_down(key):
    """Keyboard control for direction."""
    global direction

    if key == keys.RIGHT and direction != "left":
        direction = "right"
    elif key == keys.LEFT and direction != "right":
        direction = "left"
    elif key == keys.UP and direction != "down":
        direction = "up"
    elif key == keys.DOWN and direction != "up":
        direction = "down"
