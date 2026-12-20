import  pygame
from os.path import join

w,h = 1280,720
pygame.init()
screen = pygame.display.set_mode((w,h))
pygame.display.set_caption("Shooter Game")
running = True


#player image
path = join('images','player.png')
player_surf = pygame.image.load(path) .convert_alpha()
star_surf = pygame.image.load(join('images','star.png')).convert_alpha()
ground = pygame.Surface((10000,10))
ground.fill("Brown")
x = 100
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
#draw in the screen
    screen.fill("darkgrey")
    x += 0.01
    screen.blit(star_surf,(300,400))
    screen.blit(player_surf,(x,200))
    
    pygame.display.update()





#exit the game
pygame.quit()
        