import pygame

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PyGame")

x = 400
y = 300

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= 2

    screen.fill((30, 30, 30))
    pygame.draw.circle(screen, (0, 255, 0), (x, y), 20)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()