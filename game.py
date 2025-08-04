import pygame
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 900, 700
FPS = 60
GRAVITY = 1
JUMP_STRENGTH = +15
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
BROWN = (139, 69, 19)

# Screen Setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mario Poker")
clock = pygame.time.Clock()

# Player Setup
player_width, player_height = 30, 80
player = pygame.Rect(100, HEIGHT - 150, player_width, player_height)
player_velocity = pygame.Vector2(0, 0)
on_ground = False

# Platform Setup
platforms = [
    pygame.Rect(0, HEIGHT - 50, WIDTH, 50),
    pygame.Rect(300, HEIGHT - 150, 200, 20),
    pygame.Rect(550, HEIGHT - 250, 200, 20),
    pygame.Rect(150, HEIGHT - 300, 100, 20)
]

# Game Loop
running = True
while running:
    clock.tick(FPS)
    player(runs)

    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key Presses
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_velocity.x = -5
    elif keys[pygame.K_RIGHT]:
        player_velocity.x = 5
    else:
        player_velocity.x = 0

    if keys[pygame.K_SPACE] and on_ground:
        player_velocity.y = JUMP_STRENGTH
        on_ground = False

    # Gravity
    player_velocity.y += GRAVITY
    player.y += player_velocity.y
    player.x += player_velocity.x

    # Platform Collision
    on_ground = False
    for platform in platforms:
        if player.colliderect(platform):
            if player_velocity.y > 0:
                player.bottom = platform.top
                player_velocity.y = 0
                on_ground = False

    # Drawing
    screen.fill(WHITE)

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw platforms
    for platform in platforms:
        pygame.draw.rect(screen, BROWN, platform)

    # Update display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()
