import pygame
pygame.init()

w_width = 500
w_height = 500


screen = pygame.display.set_mode((w_width, w_height))
screen.fill("white")

pygame.display.set_caption("oving and animating sprites")

x = 50
y = 350
width = 64
height = 64
velocity = 3
clock = pygame.time.Clock()

# jump variable

is_jump = False
jump_count = 10

bg_image = pygame.image.load("Images/background.png")
bg_image = pygame.transform.scale(bg_image, (w_width, w_height))

done = True

#Character 
left = False
right = False
walkCount = 0

#loading image from soldier for right walk
walkRight = [pygame.image.load(f'soldier/{i}.png') for i in range (1 , 10)]

#loading image from soldier for right walk
walkLeft = [pygame.image.load(f'soldier/L{i}.png') for i in range (1, 10)]

#standing character
character = pygame.image.load(f'soldier/standing.png')



def  DrawInGameLoop():
        screen.blit(bg_image, (0,0))
        # pygame.draw.rect(screen, "black", (x, y, width, height), 0)
        clock.tick(25)

        global walkCount, left, right
        if walkCount +1 >= 27:
            walkCount = 0
        if right:
            screen.blit(walkRight[walkCount // 3], (x, y))
            walkCount += 1

        elif left:
            screen.blit(walkLeft[walkCount // 3], (x,y))
            walkCount += 1


        else:
            screen.blit(character, (x, y))       
            left = False
            right = False
     

        pygame.display.flip()

while done: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT] and x < w_width-width:
        x += velocity
        left = False
        right= True

    elif keys[pygame.K_LEFT] and x > 0:
        x -= velocity
        right = False
        left = True

    else:
        left = False 
        right = False
        walkCount = 0

    

    if not(is_jump):
        if keys[pygame.K_UP] and y>0:
            y -= velocity

        if keys[pygame.K_DOWN] and y < w_height-height:
            y += velocity

        if keys[pygame.K_SPACE]:
            is_jump = True
            left = False
            right = False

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

