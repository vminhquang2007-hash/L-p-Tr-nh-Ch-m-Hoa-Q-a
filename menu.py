import pygame

def show_menu(screen):
    font = pygame.font.SysFont("Arial", 50)
    small = pygame.font.SysFont("Arial", 30)

    running = True

    while running:
        screen.fill((20, 20, 40))

        title = font.render("FRUIT NINJA", True, (255, 255, 255))
        start = small.render("Click to Start", True, (200, 200, 200))

        screen.blit(title, (250, 200))
        screen.blit(start, (300, 300))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                return True