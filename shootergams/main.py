import  pygame

w,h = 1280,720
pygame.init()
screen = pygame.display.set_mode((w,h))
pygame.display.set_caption("Shooter Game")

running = True

#player image
player_surf = pygame.image.load('images/player.png')

x = 1

ground = pygame.Surface((10000,10))
ground.fill("Brown")
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
#draw in the screen
    screen.fill("darkgrey")
    screen.blit(ground,(100,210))
    x +=1
    screen.blit(player_surf,(x,200))
    
    pygame.display.update()





#exit the game
pygame.quit()
        