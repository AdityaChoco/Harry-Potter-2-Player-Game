import pygame,random,pyautogui,time
pygame.init()
WIDTH,HEIGHT=pyautogui.size()
harry=pygame.transform.scale(pygame.image.load("harrypotter.jpeg"),(200,200))
vold=pygame.transform.scale(pygame.image.load("voldy.jpeg"),(200,200))
vold=pygame.transform.flip(vold,True,False)
castle=pygame.transform.scale(pygame.image.load("darkcastle.png"),(WIDTH+200,HEIGHT))
screen=pygame.display.set_mode((WIDTH,HEIGHT))

def draw(hr,vr):
    screen.fill("white")
    screen.blit(castle,(-100,0))
    pygame.draw.rect(screen,"Red",hr)
    pygame.draw.rect(screen,"Green",vr)
    screen.blit(harry,(hr.x,hr.y))
    screen.blit(vold,(vr.x,vr.y))

def main():
    hr=pygame.Rect(0,HEIGHT/2-100,200,200)
    vr=pygame.Rect(WIDTH-200,HEIGHT/2-100,200,200)

    while True:
        draw(hr,vr)
        for i in pygame.event.get():
                # print(i)
                if i.type==pygame.QUIT:
                    pygame.quit()

        pygame.display.update()

main()