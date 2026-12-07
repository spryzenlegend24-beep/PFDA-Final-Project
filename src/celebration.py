import random
import pygame
import math

pygame.init()

particles = []
rockets = []

class FireworkRocket:
    def __init__(self):
        self.x = random.randint(100, 800)
        self.y = 1000
        self.vy = random.uniform(-14, -24)
        self.color = (random.randrange(0, 255), random.randrange(0, 255), random.randrange(0, 255))
    


clock = pygame.time.Clock()
screen = pygame.display.set_mode((1000, 600))
if __name__ == "__main__":
    main()