from environment import safeMove

def navigate(pathRobot, dt, target_distance, angle_error,
             avoiding, n_distance, leftN_distance, rightN_distance):
    if target_distance < 40:
        pass
    elif avoiding:
        if n_distance <= 15:
            big = max(leftN_distance, rightN_distance)
            if big == leftN_distance:
                pathRobot.rotate(2)
            else:
                pathRobot.rotate(-2)
        else:
            if safeMove(pathRobot, dt) == False:
                pathRobot.rotate(2)
    else:
        pathRobot.rotate(angle_error)
        if safeMove(pathRobot, dt) == False:
            pathRobot.rotate(2)

    print(avoiding)