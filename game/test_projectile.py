import pygame
from player import Player
from projectile import Projectile

pygame.init()

player =Player(200,300,"blue",1)
player.aim_at((500,300))
projectile_data=player.shoot()

if projectile_data is not None:
    bullet = Projectile(
    projectile_data["position"],
    projectile_data["direction"],
    player.team
    )   
    print("Bullet created:",bullet.position)
    print("Bullet direction:",bullet.direction)

bullet.update(1.0)

print("Position after 1 second", bullet.position)

bullet.update(1.0)

print("Position:", bullet.position)
print("Active:", bullet.active)
