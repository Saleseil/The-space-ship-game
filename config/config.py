import pygame
import random

MENU, GAME, PAUSE, GAME_OVER = 0, 1, 2, 3
shapeSpeed = 8
state = MENU
FPS = 30
WIDTH = 800
HEIGHT = 650
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
INTERVAL = 3200
mainText = [
    "Welcome to my game!",
    "Press left and right arrows to move your spaceship.",
    "Avoid as many incoming comets as possible.",
    "Press Start to begin"
]
startText = "START"
quitText = "QUIT"
resumeText = "RESUME"
pauseText = "PAUSE"
backText = "BACK TO MENU"
gameOverText = "GAME OVER"

def initStars(width, height):
    stars = []
    for _ in range(200):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(1, 3)
        stars.append([x, y, size])
    return stars

def addStar(stars, width):
    x = random.randint(0,width)
    y = 1
    size = random.randint(1,3)
    stars.append([x,y,size])
    return stars

def drawStars(disp, stars, width, height):
    toRemove = []
    for star in stars:
        pygame.draw.circle(disp, WHITE,(star[0], star[1]), star[2])
    for i in range(len(stars)):
        if(stars[i][1]+3>height): toRemove.append(i)
    for i in range(len((toRemove))):
        del stars[toRemove[i]]
    for star in stars:
        star[1]+=2
    return addStar(stars,width)

def showText(disp, text, font, color, width):
    for i, line in enumerate(text):
        surface = font.render(line, True, color)

        rect = surface.get_rect(
            center=(width // 2, 100 + i * 40)
        )

        disp.blit(surface, rect)