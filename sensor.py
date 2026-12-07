import math

def sensor_position(x, y, direction, length):
    angle = math.radians(direction)
    sensor_x = x + math.cos(angle) * length
    sensor_y = y - math.sin(angle) * length

    return sensor_x, sensor_y
def sensor_distance(x, y, sensor_x, sensor_y, barriers):
    n_distance = 70

    for barrier in barriers:
        hit = barrier.clipline((x, y), (sensor_x, sensor_y))

        if hit:
            distance = math.dist((x, y), hit[0]) - 30

            if distance < n_distance:
                n_distance = distance

    return n_distance