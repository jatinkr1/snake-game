
import pygame
import random

pygame.init()

# Create game window
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Snake Game")

# Colors
black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)
white = (255, 255, 255)

# Snake position
x = 100
y = 100

# Snake movement
dx = 0
dy = 0

# Food position
food_x = random.randint(0, 480)
food_y = random.randint(0, 380)

score = 0

clock = pygame.time.Clock()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Keyboard controls
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                dx = 0
                dy = -20

            if event.key == pygame.K_DOWN:
                dx = 0
                dy = 20

            if event.key == pygame.K_LEFT:
                dx = -20
                dy = 0

            if event.key == pygame.K_RIGHT:
                dx = 20
                dy = 0

    # Move snake
    x = x + dx
    y = y + dy

    # Check food collision
    if abs(x - food_x) < 20 and abs(y - food_y) < 20:

        score = score + 1

        food_x = random.randint(0, 480)
        food_y = random.randint(0, 380)

    # Check wall collision
    if x < 0 or x > 480 or y < 0 or y > 380:
        
        running = False

    # Draw background
    screen.fill(black)

    # Draw snake
    pygame.draw.rect(screen, green, (x, y, 20, 20))

    # Draw food
    pygame.draw.rect(screen, red, (food_x, food_y, 20, 20))

    # Display score
    font = pygame.font.SysFont(None, 30)
    text = font.render("Score: " + str(score), True, white)
    screen.blit(text, (10, 10))

    pygame.display.update()

    clock.tick(10)

pygame.quit()
