import pygame,random,pyautogui,time
pygame.init()
WIDTH,HEIGHT=pyautogui.size()
harry=pygame.transform.scale(pygame.image.load("harrypotter.jpeg"),(200,200))
vold=pygame.transform.scale(pygame.image.load("voldy.jpeg"),(200,200))
vold=pygame.transform.flip(vold,True,False)
castle=pygame.transform.scale(pygame.image.load("darkcastle.png"),(WIDTH+200,HEIGHT))
screen=pygame.display.set_mode((WIDTH,HEIGHT))
fence=pygame.transform.rotate(pygame.image.load("RainbowFence.png"),-90)
fence=pygame.transform.scale(fence,(80,HEIGHT*1.5))
border=pygame.Rect(WIDTH/2-40,0,80,HEIGHT)

def draw(hr,vr):
    screen.fill("white")
    screen.blit(castle,(-100,0))
    # pygame.draw.rect(screen,"Red",hr)
    # pygame.draw.rect(screen,"Green",vr)
    screen.blit(harry,(hr.x,hr.y))
    screen.blit(vold,(vr.x-25,vr.y))
    screen.blit(fence,(border.x,border.y-400))
def handle_movement(keys,hr,vr):
    #  if hr.x>0 and hr.x+hr.width<border.x and hr.y>0 and hr.y+hr.height<HEIGHT:
    #     print("HELLOOOOO")
        if keys[pygame.K_w] and hr.y>0:
            hr.y-=20
        if keys[pygame.K_s]:
            hr.y+=20
        if keys[pygame.K_a]:
            hr.x-=20
        if keys[pygame.K_d]:
            hr.x+=20

        
     
     
def main():
    hr=pygame.Rect(0,HEIGHT/2-100,200,200)
    vr=pygame.Rect(WIDTH-200,HEIGHT/2-100,150,200)

    while True:
        draw(hr,vr)
        for i in pygame.event.get():
                # print(i)
                if i.type==pygame.QUIT:
                    pygame.quit()

        keys=pygame.key.get_pressed()
        handle_movement(keys,hr,vr)
        pygame.display.update()

main()