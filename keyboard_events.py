import pygame
pygame.init()

w_width = 500
w_height = 500

screen = pygame.display.set_mode((w_width, w_height))
screen.fill("white")

pygame.display.set_caption("Handling keyboard Events")

done = True

#creeating object  

while done: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False


    pygame.display.flip()