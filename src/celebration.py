import random
import pygame
import math

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((1000, 600))

particles = []
rockets = []

class FireworkRocket:
    def __init__(self):
        self.x = random.randint(100, 800)
        self.y = 1000
        self.vy = random.uniform(-14, -24)
        self.color = (255, 0, 0)

    # Moves position of firework
    def update(self):
        self.y+=self.vy
        return self.y < random.randint(300, 700)
    
    def draw(self):
       pygame.draw(screen, self.color, (int(self.x), int(self.y)))

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        angle = random.uniform(0, 2 * math.pi) 
        sp = random.uniform(2, 8)
        # Makes particles fall
        self.vx = math.cos(angle) * sp
        self.vy = math.sin(angle) * sp
        self.size = random.randint(3, 6)
        self.life = random.randint(30, 60)
        self.color = (random.randrange(0, 255), random.randrange(0, 255), random.randrange(0, 255))

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.05
        self. life -= 3
        self.size = max(0, self.size -0.05)

    def draw(self):
        pygame.draw(screen, self.color, (int(self.x), int(self.y), int()))

running = True
while running:
   background = screen.fill((0, 0, 0))
   for event in pygame.event.get():
       if event.type == pygame.QUIT:
           running = False    
       if random.random() < 0.03:
           rockets.append(FireworkRocket())
       for rocket in rockets[:]:
           if rocket.update():
                for i in range(80):
                    particles.append()
                    rockets.remove(rocket)
            


def main():



if __name__ == "__main__":
    main()