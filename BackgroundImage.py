import pygame
pygame.init()

w_width = 500
w_height = 500


screen = pygame.display.set_mode((w_width, w_height))
screen.fill("white")

pygame.display.set_caption("adding jump logic")

x = 0
y = 0
width = 50
height = 50
velocity = 3
clock = pygame.time.Clock()

# jump variable

is_jump = False
jump_count = 10

bg_image = pygame.image.load("Images/background.png")
bg_image = pygame.transform.scale(bg_image, (w_width, w_height))

done = True

def  DrawInGameLoop():
        screen.blit(bg_image, (0,0))
        pygame.draw.rect(screen, "black", (x, y, width, height), 0)
        clock.tick(60)
        pygame.display.flip()

while done: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT] and x < w_width-width:
        x += velocity

    if keys[pygame.K_LEFT] and x > 0:
        x -= velocity

    if keys[pygame.K_SPACE]:
        is_jump = True

    if not(is_jump):
        if keys[pygame.K_UP] and y>0:
            y -= velocity

        if keys[pygame.K_DOWN] and y < w_height-height:
            y += velocity

    else:
        if is_jump:
            if jump_count >= -10:
                neg = 1
                if jump_count < 0 :
                    neg = -1
                y -= (jump_count ** 2) * 0.5 * neg
                jump_count -=1

            else :
                is_jump = False            
                jump_count = 10

    DrawInGameLoop()

