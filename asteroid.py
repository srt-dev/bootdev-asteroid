import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_state, log_event

# Base class for game objects
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(surface=screen, color='white', center=self.position, radius=self.radius, width=LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        angle_change = random.uniform(20, 50)
        pos_vector = self.velocity.rotate(angle_change)
        neg_vector = self.velocity.rotate(-angle_change)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = pos_vector
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = neg_vector
