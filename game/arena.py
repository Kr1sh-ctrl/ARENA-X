import pygame

class Arena:
    def __init__(self):
        self.width=1200
        self.height=800
        self.background_color=(25,28,35) ###dark background
        
        self.walls = [
            # Upper-left angled wall
            [(300, 170), (470, 130), (480, 160), (310, 200)],

            # Left-side angled wall
            [(150, 300), (320, 260), (332, 290), (162, 330)],

            # Upper-centre wall
            [(430, 270), (510, 245), (520, 275), (440, 300)],

            # Lower-centre wall
            [(400, 520), (480, 490), (490, 520), (410, 550)],

            # Lower-left angled wall
            [(300, 630), (470, 670), (480, 640), (310, 600)],
        ]

        # Mirror the walls to create symmetry
        self.walls += [
            [(1200 - x, 800 - y) for x, y in wall]
            for wall in self.walls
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
        
        
        wall_color = (75, 85, 105)

        for wall in self.walls:
            pygame.draw.polygon(screen, wall_color, wall)

        