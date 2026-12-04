import pygame

class Arena:
    def __init__(self):
        self.width=1200
        self.height=800
        self.background_color=(25,28,35) ###dark background
        self.walls = [
        # Upper maze
        pygame.Rect(300, 120, 250, 28),
        pygame.Rect(650, 130, 250, 28),
        

        # Left corridors
        pygame.Rect(180, 280, 220, 28),
        pygame.Rect(180, 308, 28, 120),
        pygame.Rect(180, 428, 220, 28),

        # Right corridors
        pygame.Rect(800, 280, 220, 28),
        pygame.Rect(992, 308, 28, 120),
        pygame.Rect(800, 428, 220, 28),

        # Central upper obstacles
        pygame.Rect(450, 220, 120, 28),
        pygame.Rect(630, 220, 120, 28),

        # Central lower obstacles
        pygame.Rect(450, 550, 120, 28),
        pygame.Rect(630, 550, 120, 28),
        ]
        self.blue_spawn = pygame.Rect(60, 60, 160, 130)
        self.red_spawn = pygame.Rect(980, 610, 160, 130)

        self.healing_stations = [
            pygame.Rect(990, 60, 120, 100),
            pygame.Rect(90, 640, 120, 100)
        ]

        self.capture_point = pygame.Rect(550, 350, 100, 100)
        
                
    def draw(self,screen):
        screen.fill(self.background_color)
        
        #spawn boxes
        pygame.draw.rect(screen,(20,70,150),self.blue_spawn)
        pygame.draw.rect(screen,(150,35,35),self.red_spawn)
        #healing stations
        for station in self.healing_stations:
            pygame.draw.rect(screen,(30,120,65),station)
        #capture points
        pygame.draw.rect(screen,(170,145,35),self.capture_point)
        
        wall_color=(75,82,96) 
        for wall in self.walls:
            pygame.draw.rect(screen,wall_color,wall)
        