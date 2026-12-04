import pygame
import math

class Player:
    def __init__(self, x, y, team, player_id):
        self.position=pygame.Vector2(x,y)
        self.team = team
        self.player_id=player_id
        self.health=100
        
        self.radius=18
        self.speed=220 ###220 pizels per frame
        self.velocity=pygame.Vector2(0,0)
        self.alive=True
        
        self.angle=0
        self.cooldown=0
        self.shoot_delay=0.4
        
    def move(self,direction,dt):
        if not self.alive:
            return
        
        if direction.length_squared()>0:
            direction=direction.normalize()
        self.velocity= direction* self.speed
        self.position+= self.velocity * dt
        
        self.cooldown=max(0,self.cooldown-dt)
    
    
    def aim_at(self,target):
        
        direction=pygame.Vector2(target)-self.position    

        if direction.length_squared() > 0:
            self.angle = math.atan2(direction.y,direction.x)
            
    def shoot(self):
        if not self.alive or self.cooldown >0:
            return None  
        direction=pygame.Vector2(math.cos(self.angle),math.sin(self.angle))
        self.cooldown=self.shoot_delay 
        projectile_position=self.position + direction * (self.radius+5) ###for the projectile to spawn away from player
        
        return{
            "position":projectile_position,
            "direction":direction}

    def take_damage(self,amount):
        self.health=max(0,self.health-amount)
        
        if self.health==0:
            self.alive=False

    def draw(self, screen):
            if self.team=="blue":
                color=(0,100,255)
            else:
                color=(255,50,50)
            pygame.draw.circle(screen,color,self.position,self.radius) ###player
            
            direction=pygame.Vector2(math.cos(self.angle),math.sin(self.angle)) 
            start_position=self.position
            distance=self.radius+25
            end_position=start_position + direction*distance
            grey=(128,128,128)
            pygame.draw.line(screen,grey,start_position,end_position,3) ###(screen, color, start, end, width)
            
            