import pygame

pygame.init()
screen = pygame.display.set_mode((320, 200))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            print("key=", event.key, "name=", pygame.key.name(event.key),
                  "scancode=", event.scancode, "mod=", event.mod)
    screen.fill((20, 20, 20))
    pygame.display.flip()
pygame.quit()
