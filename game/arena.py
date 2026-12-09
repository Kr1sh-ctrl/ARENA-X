import math
import pygame

class Arena:
    @staticmethod
    def _circle_intersects_polygon(center, radius, polygon):
        for i in range(len(polygon)):
            start = pygame.Vector2(polygon[i])
            end = pygame.Vector2(polygon[(i + 1) % len(polygon)])
            edge=end-start
            length_squared=edge.length_squared()
            to_center=center-start
            
            if(length_squared==0):
                closest=start
            else:
                t=to_center.dot(edge)/length_squared
            
                t=max(0,min(1,t))
            
                closest=start+t*edge
            distance=center.distance_to(closest)
            if distance<=radius:
                return True
        
        return False
            
            
    def __init__(self):
        self.width = 1200
        self.height = 800
        self.background_color = (25, 28, 35)  # dark background

        left_walls = [
            # Spawn courtyard & mid gates
            self._rect_wall(215, 275, 26, 90),
            self._rect_wall(215, 440, 26, 80),

            # Top route (A-lane & A-connector)
            self._rect_wall(120, 105, 175, 26),
            self._rect_wall(269, 131, 26, 80),
            self._rect_wall(355, 0, 26, 80),
            self._rect_wall(390, 195, 155, 26),
            self._rect_wall(450, 85, 42, 42),

            # Bottom route (B-tunnels maze & B-connector)
            self._rect_wall(95, 585, 26, 120),
            self._rect_wall(121, 679, 145, 26),
            self._rect_wall(240, 590, 26, 89),
            self._rect_wall(340, 625, 26, 100),
            self._rect_wall(335, 535, 145, 26),
            self._make_wall((505, 640), (575, 600), thickness=24),

            # Mid / centre approach & cover boxes
            self._make_wall((312, 345), (387, 305), thickness=26),
            self._rect_wall(325, 420, 44, 44),
            self._rect_wall(455, 295, 32, 60),
            self._rect_wall(455, 425, 42, 38),
        ]

        # Generate the 180-degree rotationally symmetrical opposite half
        self.walls = left_walls + [
            [(self.width - x, self.height - y) for x, y in wall]
            for wall in left_walls
        ]

        # Team spawns on opposite sides and neutral objectives across A / Mid / B
        self.blue_spawn = pygame.Rect(40, 330, 120, 140)
        self.red_spawn = pygame.Rect(1040, 330, 120, 140)

        self.healing_stations = [
            pygame.Rect(545, 45, 110, 80),
            pygame.Rect(545, 675, 110, 80),
        ]

        self.capture_point = pygame.Rect(545, 345, 110, 110)

    @staticmethod
    def _rect_wall(x, y, width, height):
        """Return a 4-vertex axis-aligned rectangular polygon."""
        return [(x, y), (x + width, y), (x + width, y + height), (x, y + height)]
        
                
    @staticmethod
    def _make_wall(start, end, thickness=28):
        """Return a 4-vertex rectangular polygon centered along start -> end."""
        x1, y1 = start
        x2, y2 = end
        dx, dy = x2 - x1, y2 - y1
        length = math.hypot(dx, dy)
        if length == 0:
            raise ValueError("Wall endpoints must be distinct")
        half_t = thickness / 2
        nx, ny = -dy / length * half_t, dx / length * half_t
        return [
            (round(x1 + nx), round(y1 + ny)),
            (round(x2 + nx), round(y2 + ny)),
            (round(x2 - nx), round(y2 - ny)),
            (round(x1 - nx), round(y1 - ny)),
        ]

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
        wall_border_color = (105, 118, 145)

        for wall in self.walls:
            pygame.draw.polygon(screen, wall_color, wall)
            pygame.draw.polygon(screen, wall_border_color, wall, 2)

        