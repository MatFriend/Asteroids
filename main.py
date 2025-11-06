import pygame
from logger import *
from shot import *
from asteroidfield import *
from constants import *
from circleshape import *
from player import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    print (f"Screen width: {SCREEN_WIDTH}")
    print (f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time1 = pygame.time.Clock()
    dt=0
    infinite=True


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    global player1
    player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers=(asteroids, updatable, drawable)
    AsteroidField.containers=(updatable)
    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers=(shots, updatable, drawable)

    while (infinite):
        player1.PLAYER_SHOOT_COOLDOWN = player1.PLAYER_SHOOT_COOLDOWN - dt
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        #player1.update(dt)
        #player1.draw(screen)

        updatable.update(dt)
        for item in drawable:
            item.draw(screen)
        
        pygame.display.flip()
        dt=time1.tick(60)/1000
        #dt = time.tick()
         
        for item in asteroids:
            if item.collision(player1):
                print("Game over!")
                return

        for item in asteroids:
            for item1 in shots:
                if item.collision(item1):
                    log_event("asteroid_shot")
                    item.split()
                    item1.kill()
        


if __name__ == "__main__":
    main()
