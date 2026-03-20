import random
from circleshape import *
from constants import *
from main import *
from player import *
from logger import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
         pygame.draw.circle(screen, "white", (self.position), self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random.uniform(20, 50)
            first_new_asteroid = self.velocity.rotate(random.uniform(20, 50))
            second_new_asteroid = self.velocity.rotate(random.uniform(-20, -50))
            first_new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            second_new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, first_new_asteroid_radius)
            asteroid1.velocity = first_new_asteroid * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, second_new_asteroid_radius)
            asteroid2.velocity = second_new_asteroid * 1.2