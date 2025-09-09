import pygame
import sys

pygame.init()

WINDOW_SIZE = (500, 500)
CAPTION = "My First game screen"
BG_COLOR = (58, 58, 58)
IMAGE_SIZE = (300, 300)

# Create the window
screen = pygame.display.set_mode(WINDOW_SIZE)
pygame.display.set_caption(CAPTION)

image = pygame.Surface(IMAGE_SIZE)
image.fill((200, 200, 200))

image_rect = image.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)
    screen.blit(image, image_rect)
    pygame.display.flip()

pygame.quit()
sys.exit()