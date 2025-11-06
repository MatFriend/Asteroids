import random
from logger import log_event
import pygame
from constants import *
from circleshape import *
from player import *
from main import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
        

    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius, 2)

    def update(self,dt):
        self.position = self.position + (self.velocity*dt)

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        
        
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        new_vec1=pygame.math.Vector2.rotate(self.velocity, angle)
        new_vec2=pygame.math.Vector2.rotate(self.velocity, -angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        
        asteroid1 = Asteroid(self.position.x, self.position.y, new_rad)
        asteroid1.velocity = new_vec1 * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, new_rad)
        asteroid2.velocity = new_vec2 * 1.2
        self.kill()

        
        

