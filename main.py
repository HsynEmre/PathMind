import robot
import pygame
import math
from environment import barriers, collisionArea,safeMove,is_path_blocked
from sensor import sensor_position, sensor_distance
from navigation import navigate


pathRobot = robot.Robot(400,300,100,0)

#PYGAME
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
pygame.display.set_caption("PathMind")
running = True


#HEDEF
target_x = 700
target_y = 100



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()


    dt = clock.tick(60)/1000

    if keys[pygame.K_LEFT]:
        pathRobot.rotate(-2)
    if keys[pygame.K_RIGHT]:
        pathRobot.rotate(2)
    if keys[pygame.K_UP]:
        safeMove(pathRobot,dt)

    if keys[pygame.K_DOWN]:
        pass

    x = pathRobot.get_position()["x"]
    y = 600 - pathRobot.get_position()["y"]
    angle = math.radians(pathRobot.direction)
    left_angle = math.radians(pathRobot.direction+90)
    right_angle = math.radians(pathRobot.direction-90)
    end_x = x + math.cos(angle) * 40
    end_y = y - math.sin(angle) * 40
    sensor_x, sensor_y = sensor_position(x, y, pathRobot.direction, 100)
    leftsensor_x, leftsensor_y = sensor_position(x, y, pathRobot.direction+90, 100)
    rightsensor_x, rightsensor_y = sensor_position(x, y, pathRobot.direction-90, 100)

    # OBJELER
    screen.fill((30,30,30))
    for barrier in barriers:
        pygame.draw.rect(screen, (100, 100, 100), barrier)
    pygame.draw.circle(screen, (255,0,0), (x,y), 30)
    pygame.draw.circle(screen, (255,255,0), (700,100), 10)
    pygame.draw.line(screen, (0, 255, 0), (x, y), (sensor_x, sensor_y), 1)
    pygame.draw.line(screen, (0, 255, 0), (x, y), (leftsensor_x, leftsensor_y), 1)
    pygame.draw.line(screen, (0, 255, 0), (x, y), (rightsensor_x, rightsensor_y), 1)
    pygame.draw.line(screen, (0, 0, 255), (x, y), (target_x, target_y), 1)
    pygame.draw.line(screen, (255, 255, 255), (x, y), (end_x, end_y), 4)
    pygame.display.flip()


    target_distance = math.dist((pathRobot.x, 600 - pathRobot.y), (target_x, target_y))

    ####
    dx = target_x - pathRobot.x
    dy = (600 - target_y) - pathRobot.y

    target_angle = math.degrees(math.atan2(dy, dx))

    ####
    angle_error = target_angle - pathRobot.direction
    avoiding = is_path_blocked(x,y,target_x,target_y)
    n_distance = sensor_distance(x, y, sensor_x, sensor_y, barriers)
    leftN_distance = sensor_distance(x, y, leftsensor_x, leftsensor_y, barriers)
    rightN_distance = sensor_distance(x, y, rightsensor_x, rightsensor_y, barriers)

    navigate(pathRobot,dt,target_distance,angle_error,avoiding,n_distance,leftN_distance,rightN_distance)


print(f"X koordinatı: {pathRobot.get_position()["x"]} \n Y koordinatı: {pathRobot.get_position()["y"]}")

