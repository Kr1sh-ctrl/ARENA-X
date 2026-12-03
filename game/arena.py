import pygame

class Arena:
    def __init__(self):
        self.width=1200
        self.height=800
        self.background_color=(25,28,35) ###dark background
        
    def draw(self,screen):
        screen.fill(self.background_color)