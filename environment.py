import pygame

barriers = [
    pygame.Rect(500, 200, 100, 150),
    pygame.Rect(100, 100, 150, 80),
    pygame.Rect(300, 200, 100, 50),
]
collisionArea = []
for barrier in barriers:
    collisionArea.append(barrier.inflate(60, 60))

def safeMove(pathRobot,dt):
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
def is_path_blocked(x, y, target_x, target_y):
    for collision in collisionArea:
        if collision.clipline((x, y), (target_x, target_y)):
            return True

    return False