import pygame
 
class Projectile:
    def __init__(self,position,direction,team):
        self.position=pygame.Vector2(position)
        self.direction=pygame.Vector2(direction).normalize()
        
        self.team=team
        self.speed=500
        self.damage=20
        self.radius=3
        
        self.active=True
        
    def update(self,dt):
        self.position += self.speed * self.direction * dt
        self.check_bounds()
        
    def draw(self,screen):
        if not self.active:
            return 
        if self.team=="blue":
            color=(0,100,255)
        else:
            color=(255,50,50)
            
        pygame.draw.circle(screen,color,self.position,self.radius) 
    
    def check_bounds(self):
        if self.position.x>1200 or self.position.x<0 or self.position.y>800 or self.position.y<0:
            self.active=False