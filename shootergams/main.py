import  pygame
from os.path import join
from random import randint
w,h = 1280,720
pygame.init()
screen = pygame.display.set_mode((w,h))
pygame.display.set_caption("Shooter Game")
running = True


#player image
path = join('images','player.png')
player_surf = pygame.image.load(path) .convert_alpha()
player_rect = player_surf.get_frect(center = (w/2,h/2 ))
star_surf = pygame.image.load(join('images','star.png')).convert_alpha()
star_positions = [(randint(0,w),randint(0,h)) for i in range(20)]   


while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            running = False
#draw in the screen
    screen.fill("darkgrey")
    for pos in star_positions:
        screen.blit(star_surf,pos)
    player_rect.left +=0.1
    screen.blit(player_surf,player_rect)
    
    pygame.display.update()





#exit the game
pygame.quit()
        