import pygame
from arena import Arena
from player import Player

pygame.init()
screen=pygame.display.set_mode((1200,800))
pygame.display.set_caption("ARENA-X")

arena = Arena()
player = Player(*arena.blue_spawn.center, "blue", 1)
clock = pygame.time.Clock()

running =True

while running:
    dt=clock.tick(144)/1000
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
            
    keys = pygame.key.get_pressed()
    direction=pygame.Vector2(0,0)
    
    mouse_position = pygame.mouse.get_pos()
    player.aim_at(mouse_position)
    
    if keys[pygame.K_w]:
        direction.y -= 1

    if keys[pygame.K_s]:
        direction.y += 1

    if keys[pygame.K_a]:
        direction.x -= 1

    if keys[pygame.K_d]:
        direction.x += 1
    
    player.move(direction,dt)
    arena.draw(screen)
    player.draw(screen)
    pygame.display.flip()
pygame.quit()