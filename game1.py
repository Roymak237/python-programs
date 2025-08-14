import pygame
from pygame.locals import *

# Initialize Pygame
pygame.init()

# Create a resizable window
screen = pygame.display.set_mode((900, 700), pygame.RESIZABLE)
pygame.display.set_caption("My Game App")

clock = pygame.time.Clock()
running = True

while running:
    screen.fill((200, 0, 0))  # Fill the background with red

    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()
