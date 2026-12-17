from pdb import run

import  pygame

w,h = 1280,720
pygame.init()
screen = pygame.display.set_mode((w,h))
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
        