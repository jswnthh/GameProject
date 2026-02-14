import pygame
import sys

class Bug():
    def __init__(self, width, height):
        #position
        self.x = 100
        self.y = 100

        self.width = width
        self.height = height

        self.count = 0

        #print(f"I now see window width: {width} and height: {height}")

        #size
        self.size = 10

        #speed
        self.speed = self.size

        #color
        self.color = (0,255,0)

        #direction:
        self.direction = "right"

    def move(self):
        # the logic of the function; based on the direction, the block should move...
        if self.direction == "right":
            self.x = self.x + self.speed

        elif self.direction == "left":
            self.x = self.x - self.speed

        elif self.direction == "up":
            self.y = self.y - self.speed

        elif self.direction == "down":
            self.y = self.y + self.speed

        #wall collision
        if(
            self.x < 0 or
            self.x > self.width - self.size or
            self. y < 0 or
            self. y > self.height - self.size
        ):
            pygame.quit()
            sys.exit()

    #food collision
    def check_food_collision(self, food):
        if self.x == food.x and self.y == food.y:
            self.count = self.count + 1
            print(self.count)
            return True
        return False


    def draw(self, screen):
        pygame.draw.rect(
            screen, 
            self.color,
            (self.x, self.y, self.size, self.size)   
        )

