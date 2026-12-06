import math
class Robot:
    def __init__(self,x,y,speed,direction):
        self.x = x
        self.y = y
        self.speed = speed
        self.direction = direction%360

    def move(self,dt):
        angle = math.radians(self.direction)
        self.x = self.x + (math.cos(angle) * self.speed)*dt
        self.y = self.y + (math.sin(angle) * self.speed)*dt
    def rotate(self,angle):
        self.direction = (self.direction + angle) % 360
    def get_position(self):
        position = {"x":self.x,"y":self.y}
        return position