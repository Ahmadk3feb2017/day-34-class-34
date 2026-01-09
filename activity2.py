import pygame

pygame.init()

screen = pygame.display.set_mode((400, 300))

pygame.display.set_caption("Circles")

WHITE = (255, 255, 255)

RED = (255, 0, 0)

BLUE = (0, 0, 255)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

    screen.fill(WHITE)

# Solid Circle

    pygame.draw.circle(screen, RED, (120, 150), 40)

# Hollow Circle

    pygame.draw.circle(screen, BLUE, (280, 150), 40, 5)

    pygame.display.update()

pygame.quit()