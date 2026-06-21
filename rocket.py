import pygame, random, pyautogui, time
W,H=pyautogui.size()
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Rocket")

bg=pygame.image.load("galaxy1.jpg")
bg=pygame.transform.scale(bg,(W,H))
rocket=pygame.transform.scale(pygame.image.load("rocket.png"),(300,300))
print(rocket)
rx,ry=W/3,H/3

while ry>0 and ry<=H and rx>=0 and rx<=W:
    screen.blit(bg,(0,0))
    screen.blit(rocket,(rx,ry))
    ry+=0.5
    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_UP:
                ry-=20
            if e.key==pygame.K_LEFT:
                rx-=20
            if e.key==pygame.K_RIGHT:
                rx+=20
    pygame.display.update()