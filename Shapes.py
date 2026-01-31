import pygame
pygame.init()

screen = pygame.display.set_mode((500, 500))
screen.fill("white")

pygame.display.set_caption("Shapes drawing")

pygame.draw.line(screen, "black", (0, 0), (300, 300), 5)
pygame.draw.lines(screen, "orange", True, [(100, 100), (150, 150), (100, 90), (50,150)], 5)
pygame.draw.rect(screen, "red", (50, 50, 100, 100), 7)
pygame.draw.circle(screen, "yellow", (200, 150), 50, 5, True, False, True, )
pygame.draw.ellipse(screen, "purple", (150, 150, 50, 50), 4)
pygame.draw.polygon(screen, "blue", ((1, 300), (100, 200), (200, 300)), 0)


done = True

while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False


    pygame.display.flip()