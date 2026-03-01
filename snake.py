import customtkinter
import random as rnd
import time

score = 0
high_score = 0
delay = 0.1
class Game(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.title("Snake Game")
        self.geometry("600x600")


app = Game()
app.mainloop()
