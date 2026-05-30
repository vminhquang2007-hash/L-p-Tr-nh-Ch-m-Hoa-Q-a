import pygame
import random
from config import WIDTH, HEIGHT

class Bomb:
    def __init__(self, image):
        self.image = image
        self.rect = self.image.get_rect()

        self.rect.x = random.randint(100, WIDTH - 100)
        self.rect.y = HEIGHT + 50

        self.vx = random.randint(-3, 3)
        self.vy = random.randint(-18, -12)

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        self.vy += 0.4

    def draw(self, screen):
        screen.blit(self.image, self.rect)