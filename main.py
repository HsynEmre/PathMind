import robot
import pygame
import math

pathRobot = robot.Robot(400,300,100,0)

#PYGAME
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
pygame.display.set_caption("PathMind")
running = True


barriers = [
    pygame.Rect(500, 200, 100, 150),
    pygame.Rect(100, 100, 150, 80),
    pygame.Rect(200, 450, 100, 50)
]
collisionArea = []
for barrier in barriers:
    collisionArea.append(barrier.inflate(60, 60))

#HEDEF
target_x = 700
target_y = 100


def safeMove(dt):
    old_x = pathRobot.x
    old_y = pathRobot.y
    pathRobot.move(dt)
    if pathRobot.x < 30 or pathRobot.x > 770:
        pathRobot.x = old_x
        pathRobot.y = old_y
        return False
    if 600 - pathRobot.y < 30 or 600 - pathRobot.y > 570:
        pathRobot.y = old_y
        pathRobot.x = old_x
        return False
    for collision in collisionArea:
        if collision.collidepoint(pathRobot.x, 600 - pathRobot.y):
            pathRobot.x = old_x
            pathRobot.y = old_y
            return False
    return True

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
        safeMove(dt)

    if keys[pygame.K_DOWN]:
        pass

    x = pathRobot.get_position()["x"]
    y = 600 - pathRobot.get_position()["y"]
    angle = math.radians(pathRobot.direction)
    left_angle = math.radians(pathRobot.direction+90)
    right_angle = math.radians(pathRobot.direction-90)
    end_x = x + math.cos(angle) * 40
    end_y = y - math.sin(angle) * 40
    sensor_x = x + math.cos(angle) * 100
    sensor_y = y - math.sin(angle) * 100
    leftsensor_x = x + math.cos(left_angle) * 100
    leftsensor_y = y - math.sin(left_angle) * 100
    rightsensor_x = x + math.cos(right_angle) * 100
    rightsensor_y = y - math.sin(right_angle) * 100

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

    n_distance = 70
    leftN_distance = 70
    rightN_distance = 70
    target_distance = math.dist((pathRobot.x, 600 - pathRobot.y), (target_x, target_y))

    ####
    dx = target_x - pathRobot.x
    dy = (600 - target_y) - pathRobot.y

    target_angle = math.degrees(math.atan2(dy, dx))

    ####
    angle_error = target_angle - pathRobot.direction
    avoiding = False

    for collision in collisionArea:
        if collision.clipline((x, y), (target_x, target_y)):
            avoiding = True
            break
    for barrier in barriers:
        hit = barrier.clipline((x, y), (sensor_x, sensor_y))
        left_hit = barrier.clipline((x, y), (leftsensor_x, leftsensor_y))
        right_hit = barrier.clipline((x, y), (rightsensor_x, rightsensor_y))
        if hit:
            distance = math.dist((x, y), hit[0])-30
            if distance < n_distance:
                n_distance = distance
        if left_hit:
            distance = math.dist((x, y), left_hit[0]) - 30
            if distance < leftN_distance:
                leftN_distance = distance
        if right_hit:
            distance = math.dist((x, y), right_hit[0]) - 30
            if distance < rightN_distance:
                rightN_distance = distance


    if target_distance < 40:
        pass
    elif avoiding:
        if n_distance <= 45:
            big = max(leftN_distance, rightN_distance)
            if big == leftN_distance:
                pathRobot.rotate(2)
            else:
                pathRobot.rotate(-2)
        else:
            if safeMove(dt) == False:
                pathRobot.rotate(2)
    else:
        pathRobot.rotate(angle_error)
        if safeMove(dt) == False:
            pathRobot.rotate(2)

    print(target_angle)

print(f"X koordinatı: {pathRobot.get_position()["x"]} \n Y koordinatı: {pathRobot.get_position()["y"]}")

