import customtkinter as ctk
import random

# --- Настройки игры ---
WIDTH = 400  # Ширина игрового поля
HEIGHT = 400  # Высота игрового поля
SPACE_SIZE = 20  # Размер одной "клетки" на поле
SPEED = 150  # Скорость игры (задержка обновления в миллисекундах)
SNAKE_COLOR = "#2ecc71"  # Зеленый цвет змейки
FOOD_COLOR = "#e74c3c"  # Красный цвет еды
BG_COLOR = "#2c3e50"  # Темно-синий цвет фона поля


class SnakeGame(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Настройка главного окна CustomTkinter
        self.title("Змейка на CustomTkinter")
        self.geometry(f"{WIDTH}x{HEIGHT + 50}")  # +50 пикселей сверху для отображения счета
        self.resizable(False, False)  # Запрещаем менять размер окна

        # Игровые переменные
        self.direction = "Down"  # Начальное направление движения
        self.score = 0  # Стартовый счет
        self.snake_coords = []  # Список координат всех частей змейки
        self.snake_squares = []  # Список визуальных квадратиков змейки (id на холсте)
        self.food_coords = []  # Координаты еды [x, y]
        self.food_square = None  # Визуальный объект еды

        # --- UI Элементы ---
        # Текст со счетом
        self.score_label = ctk.CTkLabel(self, text=f"Счет: {self.score}", font=("Arial", 20, "bold"))
        self.score_label.pack(pady=5)

        # Игровое поле (Canvas)
        self.canvas = ctk.CTkCanvas(self, width=WIDTH, height=HEIGHT, bg=BG_COLOR, highlightthickness=0)
        self.canvas.pack()

        # Привязка клавиш клавиатуры к функциям изменения направления
        self.bind("<Left>", lambda e: self.change_direction("Left"))
        self.bind("<Right>", lambda e: self.change_direction("Right"))
        self.bind("<Up>", lambda e: self.change_direction("Up"))
        self.bind("<Down>", lambda e: self.change_direction("Down"))

        # Альтернативное управление (W, A, S, D)
        self.bind("a", lambda e: self.change_direction("Left"))
        self.bind("d", lambda e: self.change_direction("Right"))
        self.bind("w", lambda e: self.change_direction("Up"))
        self.bind("s", lambda e: self.change_direction("Down"))

        # Запускаем игру
        self.start_game()

    def start_game(self):
        """Инициализация стартового состояния игры."""
        # Создаем змейку из 3 сегментов
        self.snake_coords = [[60, 60], [40, 60], [20, 60]]

        for x, y in self.snake_coords:
            square = self.canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR,
                                                  outline="black")
            self.snake_squares.append(square)

        self.spawn_food()
        self.next_turn()  # Запуск игрового цикла

    def spawn_food(self):
        """Генерация еды в случайном месте."""
        # Вычисляем случайные координаты, кратные размеру клетки
        x = random.randint(0, (WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, (HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE

        self.food_coords = [x, y]
        # Рисуем кружок еды (oval)
        self.food_square = self.canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR,
                                                   outline="black")

    def next_turn(self):
        """Основная логика каждого 'шага' игры."""
        # Получаем координаты головы змейки
        x, y = self.snake_coords[0]

        # Вычисляем новые координаты головы в зависимости от направления
        if self.direction == "Up":
            y -= SPACE_SIZE
        elif self.direction == "Down":
            y += SPACE_SIZE
        elif self.direction == "Left":
            x -= SPACE_SIZE
        elif self.direction == "Right":
            x += SPACE_SIZE

        # Добавляем новую голову в начало списка
        self.snake_coords.insert(0, [x, y])
        square = self.canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, outline="black")
        self.snake_squares.insert(0, square)

        # Проверяем, съела ли змейка еду
        if x == self.food_coords[0] and y == self.food_coords[1]:
            self.score += 1
            self.score_label.configure(text=f"Счет: {self.score}")
            self.canvas.delete(self.food_square)  # Удаляем съеденную еду с экрана
            self.spawn_food()  # Создаем новую
        else:
            # Если еда не съедена, удаляем последний сегмент хвоста,
            # чтобы змейка "двигалась", а не просто росла
            del self.snake_coords[-1]
            self.canvas.delete(self.snake_squares[-1])
            del self.snake_squares[-1]

        # Проверка на столкновения
        if self.check_collisions():
            self.game_over()
        else:
            # Запускаем эту же функцию снова через SPEED миллисекунд
            self.after(SPEED, self.next_turn)

    def change_direction(self, new_direction):
        """Изменение направления движения с защитой от разворота на 180 градусов."""
        if new_direction == "Left" and self.direction != "Right":
            self.direction = new_direction
        elif new_direction == "Right" and self.direction != "Left":
            self.direction = new_direction
        elif new_direction == "Up" and self.direction != "Down":
            self.direction = new_direction
        elif new_direction == "Down" and self.direction != "Up":
            self.direction = new_direction

    def check_collisions(self):
        """Проверка, врезалась ли змейка в стену или саму себя."""
        x, y = self.snake_coords[0]

        # Столкновение со стенами
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            return True

        # Столкновение со своим телом
        for body_part in self.snake_coords[1:]:
            if x == body_part[0] and y == body_part[1]:
                return True

        return False

    def game_over(self):
        """Окончание игры."""
        self.canvas.delete(ctk.ALL)  # Очищаем весь холст
        self.canvas.create_text(
            self.canvas.winfo_width() / 2,
            self.canvas.winfo_height() / 2,
            font=("Arial", 30, "bold"),
            text=f"ИГРА ОКОНЧЕНА\nВаш счет: {self.score}",
            fill="white",
            justify="center"
        )


# Точка входа в программу
if __name__ == "__main__":
    app = SnakeGame()
    app.mainloop()