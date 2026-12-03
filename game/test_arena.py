import pygame
from arena import Arena

pygame.init()
screen=pygame.display.set_mode((1200,800))
pygame.display.set_caption("ARENA-X")

running =True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False