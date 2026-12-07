import random
import pygame
import math


class Particle():

    def __init__(self, x, y, size=8, life=1000, radius=(3.0, 3.0)):
        self.x = x
        self.y = y
        self.size = size
        self.radius = radius
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(0.5, 1.5)
        self.color = pygame.Color(0, 0, 255)
        self.age = 0 # in milliseconds
        self.life = life # in milliseconds
        self.dead = False
        self.alpha = 255
        self.surface = self.update_surface()

    def update(self, dt):
        self.angle += 0.02
        self.d_xy += math.cos(self.angle) * self.speed
        self.d_xy += math.sin(self.angle) * self.speed
        self.xy = self.d_xy
        self.age += dt
        self.angle += 0.02
        if self.age > self.life:
            self.dead = True
        self.alpha = 200 * (1 - (self.age / self.life))

    def update_surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill(self.color)
        return surf

    def draw(self, surface):
        if self.dead:
            return
        self.surface.set_alpha(self.alpha)
        surface.blit(self.surface, self.pos)


class ParticleBurst():

    def __init__(self, pos, size, life):
        self.pos = pos
        self.size = size
        self.life = life
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(0.5, 1.5)
        self.particles = []
        
    def update(self, dt):
        particle = Particle(self.pos, size = self.size, life=self.life)
        self.particles.insert(0, particle)
        self._update_particles(dt)
        self._update_pos()

    def _update_particles(self, dt):
        for idx, particle in enumerate(self.particles):
            particle.update(dt)
            if particle.dead:
                del self.particles[idx]
    

    def _update_pos(self):
        x, y = self.pos
        y -= self.size
       
        x -= self.size
        self.pos = (x, y)

    def draw(self, surface):
        for particle in self.particles:
            particle.draw(surface)


class Firework():

    def __init__(self, screen_res):
        self.screen_res = screen_res
        self.particle_size = 15
        self.birth_rate = 1 #trails per frame
        self.trails = []

    def update(self, dt):
        self._birth_new_trails()
        self._update_trails(dt)

    def _update_trails(self, dt):
        for idx, trail in enumerate(self.trails):
            trail.update(dt)
            if self._trail_is_offscreen(trail):
                del self.trails[idx]

    def _trail_is_offscreen(self, trail):
        tail_is_offscreen = trail.particles[-1].pos[1] > self.screen_res[1]
        return tail_is_offscreen
    
    def _birth_new_trails(self):
        for count in range(self.birth_rate):
            screen_width = self.screen_res[0]
            screen_height = self.screen_res[0]
            x = random.randrange(0, screen_width, self.particle_size)
            y = random.randrange(0, screen_height, self.particle_size)
            pos = (x, y)
            life = random.randrange(500, 3000) #1000 = 1 second
            trail = ParticleBurst(pos, self.particle_size, life)
            self.trails.insert(0, trail)

    def draw(self, surface):
        for trail in self.trails:
            trail.draw(surface)

        

def main():
    pygame.init()
    pygame.display.set_caption("Congratulations")
    clock = pygame.time.Clock()
    dt = 0
    resolution = (1000, 400)
    screen = pygame.display.set_mode(resolution)
    firework = Firework(resolution)
    running = True
    while running:
        # Event Loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        # A random colored firework appears when space bar is clicked
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:

                    for i in range(24):
                        space_x = random.randrange(resolution, resolution)
                        space_y = random.randrange(0, 200)
                        color = random.randrange(0, 255)
                        Particle.append(Particle(space_x, space_y, color))
        # Game Logic
        firework.update(dt)
        # Render & Display
        black = pygame.Color(0, 0, 0)
        screen.fill(black)
        firework.draw(screen)
        pygame.display.flip()
        dt = clock.tick(12)
    pygame.quit()

if __name__ == "__main__":
    main()