import  pygame

w,h = 1280,720
pygame.init()
screen = pygame.display.set_mode((w,h))
pygame.display.set_caption("Shooter Game")

running = True

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
#draw in the screen
    screen.fill("blue")
    pygame.display.update()





#exit the game
pygame.quit()
        