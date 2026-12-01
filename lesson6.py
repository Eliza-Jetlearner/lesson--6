import pygame
import os
pygame.font.init()
pygame.mixer.init()

WIDTH, HEIGHT = 900,500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
YELLOW = (255,255,0)
border = pygame.draw.rect(WIDTH//2 - 5,0,10,HEIGHT)

health_font = pygame.font.SysFont('comicsans',40)
winner_font = pygame.font.SysFont('comicsans',100)

FPS = 60
VEL = 5
VEL_BULLET = 7
MAX_BULLETS = 3
SPC_WIDTH, SPC_HEIGHT = 55,40

RED_SPACESHIP_IMAGE = pygame.image.load(os.path.join('Assets','spaceship_red.png'))
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(RED_SPACESHIP_IMAGE,(SPC_WIDTH,SPC_HEIGHT)),90)

YELLOW_SPACESHIP_IMAGE = pygame.image.load(os.path.join('Assets','spaceship_yellow.png'))
YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(YELLOW_SPACESHIP_IMAGE,(SPC_WIDTH,SPC_HEIGHT))90)

SPACE = pygame.transform.scale(pygame.image.load(os.path.join('Assets','space.png')),(WIDTH,HEIGHT))

def draw_window(red,yellow,red_health,yellow_health,red_bullets,yellow_bullets):
    screen.blit(SPACE, (0,0))
    red_health_text = health_font.render('Health: ' + str(red_health), True, WHITE)
    yellow_health_text = health_font.render('Health: ' + str(yellow_health), True, WHITE)
    screen.blit(red_health_text, (WIDTH - red_health_text.get_width() - 10, 10))
    screen.blit(yellow_health_text, (10,10))

    screen.blit(RED_SPACESHIP, (red.x, red.y))
    screen.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))

    for bullet in red_bullets:
        pygame.draw.rect(screen, RED, bullet)
    for bullet in yellow_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)