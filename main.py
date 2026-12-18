import pygame
from pygame import mixer
import sys
import time
import random


SIZE = 40
SNAKE_LENGTH = 1
BACKGROUND_COLOR =(80, 251, 80)
# BACKGROUND_COLOR = (250, 250, 255)
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 800


class Apple:
    def __init__(self, perent_screen):
        self.appleImg = pygame.image.load("resources/images/apple.png")
        self.perent_screen = perent_screen
        self.x = SIZE * 3
        self.y = SIZE * 3

    def draw(self):
        self.perent_screen.blit(self.appleImg, (self.x, self.y))
        pygame.display.update()

    def move(self):
        self.x = random.randint(0, 24) * SIZE
        self.y = random.randint(0, 19) * SIZE


class Snake:
    def __init__(self, perent_screen, length):
        self.perent_screen = perent_screen
        self.length = length
        self.block = pygame.image.load("resources/images/square.png")
        self.direction = "down"
        self.x = [SIZE] * length
        self.y = [SIZE] * length

    def draw(self):
        self.perent_screen.fill(BACKGROUND_COLOR)
        for i in range(self.length):
            self.perent_screen.blit(self.block, (self.x[i], self.y[i]))
        pygame.display.update()

    def move_left(self):
        self.direction = "left"

    def move_right(self):
        self.direction = "right"

    def move_up(self):
        self.direction = "up"

    def move_down(self):
        self.direction = "down"

    def walk(self):

        for i in range(self.length - 1, 0, -1):
            self.x[i] = self.x[i - 1]
            self.y[i] = self.y[i - 1]

        if self.direction == "left":
            self.x[0] -= SIZE

        if self.direction == "right":
            self.x[0] += SIZE

        if self.direction == "up":
            self.y[0] -= SIZE

        if self.direction == "down":
            self.y[0] += SIZE

        self.draw()

    def increase_length(self):
        self.length += 1
        self.x.append(-1)
        self.y.append(-1)


class Game:

    def __init__(self):
        pygame.init()
        pygame.font.init()
        pygame.display.set_caption("Snake Bite")

        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.screen.fill((100, 152, 42))
        self.snake = Snake(self.screen, SNAKE_LENGTH)
        self.snake.draw()
        self.apple = Apple(self.screen)
        self.apple.draw()

    def Play(self):
        self.snake.walk()
        self.apple.draw()
        self.display_score()
        pygame.display.update()

        if self.isCollision(
            self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y
        ):
            self.play_sound("apple_bite")
            self.snake.increase_length()
            self.apple.move()

        for i in range(3, self.snake.length):
            if self.isCollision(
                self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]
            ):
                self.play_sound("snake_hiss")
                raise "Game Over"
        if not (
            0 <= self.snake.x[0] <= WINDOW_WIDTH
            and 0 <= self.snake.y[0] <= WINDOW_HEIGHT
        ):
            self.play_sound("snake_hiss")
            raise "Hit The Boundary Error"

    def isCollision(self, x1, y1, x2, y2):
        if x1 >= x2 and x1 <= x2 + SIZE - 10:
            if y1 >= y2 and y1 <= y2 + SIZE - 10:
                return True
        return False

    def play_sound(self, sound):
        sound = mixer.Sound(f"resources/sound/{sound}.mp3")
        mixer.Sound.play(sound)

    def display_score(self):
        score_text = pygame.font.Font("freesansbold.ttf", 24)
        score = score_text.render(f"Score: {self.snake.length - 1}", True, (0, 0, 0))
        self.screen.blit(score, (10, 10))

    def show_game_over(self):
        self.screen.fill(BACKGROUND_COLOR)
        over_text = pygame.font.Font("freesansbold.ttf", 32)
        over_text2 = pygame.font.Font("freesansbold.ttf", 18)
        line1 = over_text.render(
            f"Game Over!! Your Score is: {self.snake.length - 1}", True, (0, 0, 0)
        )
        self.screen.blit(line1, (250, 300))
        line2 = over_text2.render(
            f"To reset the game press 'Enter', To exit press 'Escape'", True, (0, 0, 0)
        )
        self.screen.blit(line2, (250, 350))
        pygame.display.update()

    def reset(self):
        self.snake = Snake(self.screen, SNAKE_LENGTH)
        self.apple = Apple(self.screen)

    def run(self):

        running = True
        pause = False
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        pause = False
                    if event.key == pygame.K_ESCAPE:
                        running = False
                        pygame.quit()
                        sys.exit()

                    if not pause:
                        if event.key == pygame.K_LEFT:
                            self.snake.move_left()

                        if event.key == pygame.K_RIGHT:
                            self.snake.move_right()

                        if event.key == pygame.K_UP:
                            self.snake.move_up()

                        if event.key == pygame.K_DOWN:
                            self.snake.move_down()

            try:
                if not pause:
                    self.Play()
            except Exception as e:
                self.show_game_over()
                pause = True
                self.reset()

            time.sleep(0.2)


if __name__ == "__main__":
    Game().run()
