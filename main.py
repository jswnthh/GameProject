import pygame
import sys

from bug import Bug
from food import Food


class Game:
    def __init__(self):

        pygame.init()

        self.width = 800
        self.height = 800

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )
        pygame.display.set_caption("Snake - Step 1")

        self.clock = pygame.time.Clock()

        self.snake = Bug(self.width, self.height)
        self.food = Food(self.width, self.height, self.snake.size)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    self.snake.direction = 'left'

                if event.key == pygame.K_RIGHT:
                    self.snake.direction = 'right'

                if event.key == pygame.K_UP:
                    self.snake.direction = 'up'

                if event.key == pygame.K_DOWN:
                    self.snake.direction = 'down'



    def run(self):
        while True:
            self.handle_events()

            self.snake.move()
            if self.snake.check_food_collision(self.food):
                self.food.spawn()

            self.screen.fill((0, 0, 0))

            self.snake.draw(self.screen)
            self.food.draw(self.screen)

            pygame.display.update()
            
            self.clock.tick(60)

if __name__ == "__main__":
    game = Game()
    game.run()