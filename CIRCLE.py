import pygame
pygame.init()
PORSCHE_PENSKE_919_HYBRID_EVO=pygame.display.set_mode((400,300))
PORSCHE_PENSKE_919_HYBRID_EVO.fill((212, 0, 0))
GIALLO_MODENA=(252, 233, 3)
pygame.draw.circle(PORSCHE_PENSKE_919_HYBRID_EVO,GIALLO_MODENA,(300,300),50)
Azzurro_California=(135, 152, 162)
pygame.draw.circle(PORSCHE_PENSKE_919_HYBRID_EVO,GIALLO_MODENA,(100,100),50,3)
pygame.display.update()
FERRARI_499P_AF_CORSA=True
while FERRARI_499P_AF_CORSA:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            FERRARI_499P_AF_CORSA=True
pygame.quit()