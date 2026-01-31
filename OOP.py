import pygame
pygame.init()

w_width = 500
w_height = 500


screen = pygame.display.set_mode((w_width, w_height))
screen.fill("white")

pygame.display.set_caption("OOP ")

clock = pygame.time.Clock()
#background Image
bg_image = pygame.image.load("Images/background.png")
bg_image = pygame.transform.scale(bg_image, (w_width, w_height))
#loading image from soldier for right walk
walkRight = [pygame.image.load(f'soldier/{i}.png') for i in range (1 , 10)]
#loading image from soldier for right walk
walkLeft = [pygame.image.load(f'soldier/L{i}.png') for i in range (1, 10)]
#standing character
character = pygame.image.load(f'soldier/standing.png')

class Player():

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity = 3
        self.is_jump = False
        self.jump_count = 10
        self.left = False
        self.right = False
        self.walkCount = 0
    def draw(self, screen):
        
        if self.walkCount +1 >= 27:
            self.walkCount = 0

        if self.right:
            screen.blit(walkRight[self.walkCount // 3], (self.x, self.y))
            self.walkCount += 1

        elif self.left:
            screen.blit(walkLeft[self.walkCount // 3], (self.x,self.y))
            self.walkCount += 1

        else:
            screen.blit(character, (self.x, self.y))       
            self.left = False
            self.right = False

def  DrawInGameLoop():
        screen.blit(bg_image, (0,0))
        # pygame.draw.rect(screen, "black", (x, y, width, height), 0)
        clock.tick(25)
        soldier.draw(screen)
        pygame.display.flip()

soldier = Player(50, 350, 64, 64)
done = True

while done: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT] and soldier.x < w_width-soldier.width:
        soldier.x += soldier.velocity
        soldier.left = False
        soldier.right= True

    elif keys[pygame.K_LEFT] and soldier.x > 0:
        soldier.x -= soldier.velocity
        soldier.right = False
        soldier.left = True

    else:
        soldier.left = False 
        soldier.right = False
        soldier.walkCount = 0

    

    if not(soldier.is_jump):
        if keys[pygame.K_UP] and soldier.y>0:
            soldier.y -= soldier.velocity

        if keys[pygame.K_DOWN] and soldier.y < w_height-soldier.height:
            soldier.y += soldier.velocity

        if keys[pygame.K_SPACE]:
            soldier.is_jump = True
            soldier.left = False
            soldier.right = False

    else:
        if soldier.is_jump:
            if soldier.jump_count >= -10:
                neg = 1
                if soldier.jump_count < 0 :
                    neg = -1
                soldier.y -= (soldier.jump_count ** 2) * 0.5 * neg
                soldier.jump_count -=1

            else :
                soldier.is_jump = False            
                soldier.jump_count = 10

    DrawInGameLoop()

