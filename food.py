import pygame
import random


class Food:
    def __init__(self, width, height, size):
        self.width = width
        self.height = height
        self.size = size
        self.color = (255,0,0)
        self.spawn()

    def spawn(self):
        self.x = random.randrange(
            0, self.width - self.size, self.size
        )
        self.y = random.randrange(
            0, self.height - self.size, self.size
        )
    
    def draw(self, screen):

        pygame.draw.rect(
            screen,
            self.color,
            (self.x, self.y, self.size, self.size)
        )