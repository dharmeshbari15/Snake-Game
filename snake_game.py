import random
import tkinter as tk

"""Snake Game using Tkinter"""

row = 25
col = 25
tile_size = 25
window_width = col * tile_size
window_height = row * tile_size

# Tile class to represent the position of the snake and food
class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y


# Game window setup
window = tk.Tk()
window.title("Snake Game")
window.resizable(False, False)

canvas = tk.Canvas(window, width=window_width, height=window_height, bg="black", borderwidth=0, highlightthickness=0)
canvas.pack()

# Center the window on the screen
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
window.geometry(f"{window_width}x{window_height}+{(screen_width - window_width) // 2}+{(screen_height - window_height) // 2}")

# Initialize the snake and food
snake = Tile(5*tile_size,5*tile_size)
food = Tile(10*tile_size,10*tile_size)
snake_body = []
velocity_x = 0
velocity_y = 0
game_over = False
score = 0


# Function to change the direction of the snake based on key presses
def change_direction(event):
    global velocity_x, velocity_y, game_over

    if game_over:
        return

    if event.keysym == "Up" and velocity_y != 1:
        velocity_x = 0
        velocity_y = -1
    elif event.keysym == "Down" and velocity_y != -1:
        velocity_x = 0
        velocity_y = 1
    elif event.keysym == "Left" and velocity_x != 1:
        velocity_x = -1
        velocity_y = 0
    elif event.keysym == "Right" and velocity_x != -1:
        velocity_x = 1
        velocity_y = 0


# Function to move the snake and handle game logic
def move_snake():
    global snake, food, snake_body, game_over, score

    if game_over:
        return
    
    if snake.x < 0 or snake.x >= window_width or snake.y < 0 or snake.y >= window_height:
        game_over = True
        return
    
    for tile in snake_body:
        if snake.x == tile.x and snake.y == tile.y:
            game_over = True
            return

    #collision with food
    if snake.x == food.x and snake.y == food.y:
        snake_body.append(Tile(snake.x, snake.y))
        food.x = (random.randint(0, col - 1)) * tile_size
        food.y = (random.randint(0, row - 1)) * tile_size
        score += 1

    #update snake body
    for i in range(len(snake_body) - 1, -1, -1):
        tile = snake_body[i]
        if i == 0:
            tile.x = snake.x
            tile.y = snake.y    
        else:
            prev_tile = snake_body[i - 1]
            tile.x = prev_tile.x    
            tile.y = prev_tile.y

    snake.x += velocity_x*tile_size
    snake.y += velocity_y*tile_size


# Function to draw the snake, food, and game over message
def draw_snake():
    global snake, food, snake_body, game_over, score
    move_snake()
    canvas.delete("all")

    # Draw food and snake
    canvas.create_rectangle(food.x, food.y, food.x + tile_size, food.y + tile_size, fill="red")
    canvas.create_rectangle(snake.x, snake.y, snake.x + tile_size, snake.y + tile_size, fill="lime green")

    for tile in snake_body:
        canvas.create_rectangle(tile.x, tile.y, tile.x + tile_size, tile.y + tile_size, fill="lime green")

    if game_over:
        canvas.create_text(window_width // 2, window_height // 2, text="Game Over", fill="white", font=("Arial", 24))
    else:
        canvas.create_text(30, 20, font=("Arial", 10), fill="white", text=f"Score: {len(snake_body)}")


    window.after(100, draw_snake)

# Start the game loop
draw_snake()
window.bind("<KeyRelease>", change_direction)
window.mainloop()