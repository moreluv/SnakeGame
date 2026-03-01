import customtkinter as ctk
import random

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("green")

WIDTH = 600
HEIGHT = 600
SPACE_SIZE = 30
SPEED = 150
SNAKE_COLOR = "#40ffa9"
APPLE_COLOR = "#ff002f"
BG_COLOR = "#2c3e50"

class Snake_Game(ctk.CTk):
    def __init__(self):
        super().__init__()
        #Окно
        self.title = "Snake Game"
        self.geometry(f"{WIDTH}x{HEIGHT + 50}")
        self.resizable(width=False, height=False)
        #Игровые переменные
        self.direction = "Right"
        self.score = 0
        self.health = 3
        self.snake_coords = []
        self.snake_squares = []
        self.food_coords = []
        self.food_squares = None

        self.score_label = ctk.CTkLabel(self, text=f"Score: {self.score}", font=("Arial", 32, "bold"))
        self.score_label.pack(pady=5)

        self.game_canvas = ctk.CTkCanvas(self, bg=BG_COLOR, width=WIDTH, height=HEIGHT, highlightthickness=0)
        self.game_canvas.pack()
        #Controls arrows
        self.bind("<Left>", lambda e: self.change_direction("Left"))
        self.bind("<Right>", lambda e: self.change_direction("Right"))
        self.bind("<Up>", lambda e: self.change_direction("Up"))
        self.bind("<Down>", lambda e: self.change_direction("Down"))
        #Controls wasd
        self.bind("<w>", lambda e: self.change_direction("Up"))
        self.bind("<a>", lambda e: self.change_direction("Left"))
        self.bind("<s>", lambda e: self.change_direction("Down"))
        self.bind("<d>", lambda e: self.change_direction("Right"))

        self.start_game()


app = Snake_Game()
app.mainloop()
