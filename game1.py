import pygame

from pygame.locals import *

pygame.init

screen = pygame.display.set_mode((900,700))
pygame.display.set_caption("my game app")

clock= pygame.time.Clock()
running=True
while running:
    screen.fill((200, 0, 0))
    for event in pygame.event.get():
        if event.type == QUIT:
            running= False

    pygame.display.update
    clock.tick(60)
pygame.quit()