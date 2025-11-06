from circleshape import CircleShape
import pygame
from constants import *

class Shot(CircleShape):
    def __init__(self, position):
        x = position.x 
        y=position.y
        print(str(y) + " s " + str(x))
        super().__init__(x, y, SHOT_RADIUS)


    def draw(self, screen):
        pygame.draw.circle(screen, "White", self.position, self.radius, 2)

    def update(self,dt):
        self.position = self.position + (self.velocity*dt)


