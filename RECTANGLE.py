import pygame
pygame.init()
PORSCHE_PENSKE_919_HYBRID_EVO=pygame.display.set_mode((400,300))
FERRARI_499P_AF_CORSA=False
while not FERRARI_499P_AF_CORSA:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            FERRARI_499P_AF_CORSA=True
    pygame.draw.rect(PORSCHE_PENSKE_919_HYBRID_EVO,(0,125,255,),pygame.Rect(30,30,60,60))
    pygame.display.flip()