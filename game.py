import pygame
pygame.init()

screen_x=1200
screen_y=800

screen=pygame.display.set_mode((screen_x,screen_y))

pygame.display.set_caption("Snake Game")

white=(255,255,255)
blue=(0,100,255)
red=(255,0,0)

#character coordinates
x=375
y=275

#enemy coordinates
ex=375
ey=575

chunk=35
move=0.5
running=True
right=True

first_x=375
second_x=first_x-chunk
third_x=first_x-chunk-chunk
while running:
       for event in pygame.event.get():
              if event.type==pygame.QUIT:
                     running=False
                     
       keys=pygame.key.get_pressed()
       
       if keys[pygame.K_LEFT]:
              x-=move
       if keys[pygame.K_RIGHT]:
                     x+=move
       if keys[pygame.K_UP]:
                     y-=move
       if keys[pygame.K_DOWN]:
                     y+=move
                     
       screen.fill(white)
       
       
       # pygame.draw.rect(screen,blue,(x+35,y,35,35))
       # pygame.draw.rect(screen,blue,(x,y,35,35))
       # pygame.draw.rect(screen,blue,(x,y+35,35,35))
       
       #character design
       pygame.draw.rect(screen,blue,(first_x,first_y,35,35))
       pygame.draw.rect(screen,blue,(second_x,second_y,35,35))
       pygame.draw.rect(screen,blue,(third_x,third_y,35,35))
       
       
       #enemy design
       pygame.draw.rect(screen,red,(ex,ey,40,50))
       
       
       if right:
              ex+=1
              if ex>=700:
                     right=False
       else:
              ex-=1
              if ex<=250:
                     right=True
       
       
       pygame.display.update()
       
pygame.quit()