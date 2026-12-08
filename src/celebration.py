import random
import pygame


class Particle():

    def __init__(self, pos=(0, 0), size = 3, life=1000):
        self.pos = pos
        self.size = size
        self.color = pygame.Color(random.randrange(0, 255), random.randrange(0, 255), random.randrange(0, 255))
        self.age = 0 # in milliseconds
        self.life = life # in milliseconds
        self.dead = False
        self.alpha = 255
        self.surface = self.update_surface()

    def update(self, dt):
        self.age += dt
        if self.age > self.life:
            self.dead = True
        self.alpha = 255 * (1 - (self.age / self.life))

    def update_surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill(self.color)
        return surf

    def draw(self, surface):
        if self.dead:
            return
        self.surface.set_alpha(self.alpha)
        surface.blit(self.surface, self.pos)


class ParticleTrail():

    def __init__(self, pos, size, life):
        self.pos = pos
        self.dx = random.uniform(-50, 50)
        self.dy = random.uniform(-50, 50)
        self.size = size
        self.life = life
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
        
        self.pos = (self.dx + x, self.dy + y)

    def draw(self, surface):
        for particle in self.particles:
            particle.draw(surface)

class Firework():

    def __init__(self, screen_res):
        self.screen_res = screen_res
        self.particle_size = 8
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
            life = random.randrange(500, 1000) #1000 = 1 second
            trail = ParticleTrail(pos, self.particle_size, life)
            self.trails.insert(0, trail)

    def draw(self, surface):
        for trail in self.trails:
            trail.draw(surface)

def main():

    pygame.init()
    pygame.font.init()
    text_font = pygame.font.SysFont("Arial", 80, bold = True)
    def draw_text(text, font, text_col, x, y): 
        img = font.render(text, True, text_col)
        screen.blit(img, (x, y))
    resolution = (1000, 750)
    screen = pygame.display.set_mode(resolution)     
    pygame.display.set_caption("You did it!")
    clock = pygame.time.Clock()
    dt = 0
    rocket = Firework(resolution)
    sun_xy = (165, 50)
    sun_color = (255, 239, 194)
    color = (255, 255, 255)
    sky_color = pygame.Color(0, 0, 30)
    ground_col = (0, 50, 0)
    ground_xy = (0, 600, 1000, 300)
    running = True
    while running:
        # Event Loop
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                color = (random.randrange(0, 255), random.randrange(100, 200), random.randrange(25, 255)) 
            if event.type == pygame.KEYDOWN:
                # changes background colors
                if event.key == pygame.K_a:
                    sky_color = (0, 0, 150)
                    sun_xy = (125, 100)
                    sun_color = (255, 223, 34) 
                    ground_col = (0, 175, 0)
                    print("Set time to day.")
                if event.key == pygame.K_b:
                    sky_color = (249, 115, 22)
                    sun_xy = (950, 100)
                    sun_color = (233, 33, 0)
                    ground_col = (0, 150, 0) 
                    print("Set time to evening.")
                if event.key == pygame.K_c:
                    sky_color = (0, 0, 30)
                    sun_xy = (165, 50)
                    sun_color = (255, 239, 194)
                    ground_col = (0, 50, 0) 
                    print("Set time to night.")       
            if event.type == pygame.QUIT:
                running = False     
        # Game Logic
        rocket.update(dt)
        # Render & Display
        screen.fill(sky_color)
        rocket.draw(screen)
        draw_text("Congratulations!", text_font, color, 235, 300)
        pygame.draw.circle(screen, sun_color, sun_xy, radius = 100, width = 0 )
        pygame.draw.rect(screen, ground_col, ground_xy, width = 0, border_radius = 0)
        pygame.display.flip()
        dt = clock.tick(30)      
    pygame.quit()

if __name__ == "__main__":
    main()