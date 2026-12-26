import pygame.font
from config.Prepare import *
from pygame.locals import *
from config.button import *
from gamemodes.gameoffline import *
from network.server import *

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

def main():
    global state
    reachedScore = 0
    FPSCLOCK = pygame.time.Clock()
    interval = INTERVAL
    lastTime = 0
    pygame.init()
    Game = None
    GameServer = None
    SCREEN = pygame.display.set_mode((WIDTH,HEIGHT))
    gameOverSurface = pygame.font.Font(None, 60).render(gameOverText, True, WHITE)
    gameOverRect = gameOverSurface.get_rect()
    gameOverRect.center = (WIDTH//2, 200)
    scoreFont = pygame.font.Font(None, 50)
    startButton = Button(SCREEN,200,300,400,100, startText, WHITE, 40, WHITE, 6)
    quitButton = Button(SCREEN, 200,450,400,100, quitText, WHITE, 40, WHITE, 6)
    resumeButton = Button(SCREEN,200,200,400,100, resumeText, WHITE, 40, WHITE, 6)
    pauseButton = Button(SCREEN,20,20,100,60, pauseText, WHITE, 30, WHITE, 6)
    backButton = Button(SCREEN,200,400,400,100, backText, WHITE, 40, WHITE, 6)

    pygame.display.set_caption("Space")
    stars = initStars(WIDTH, HEIGHT)
    running = True
    while running:
        currentTime = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if state == MENU and quitButton.handle_event(event) == True or event.type == QUIT:
                running = False
                if Game != None: Game.endGame()
            if state == MENU and startButton.handle_event(event) == True:
                state = GAME
                Game = GameState(Spaceship(350, 470, shapeSpeed, "img/rocket.gif", None), WIDTH, HEIGHT)
                GameServer = Server()
                GameServer.server_thread.start()
                lastTime = pygame.time.get_ticks()
            if state == GAME and pauseButton.handle_event(event) == True:
                state = PAUSE
            if state == PAUSE and resumeButton.handle_event(event) == True:
                state = GAME
            if state == PAUSE and backButton.handle_event(event) == True:
                state = MENU
                Game.endGame()
                Game, GameServer = None, None
                interval = INTERVAL
            if state == GAME_OVER and backButton.handle_event(event) == True:
                state = MENU
        SCREEN.fill(BLACK)
        stars = drawStars(SCREEN, stars, WIDTH, HEIGHT)
        if state == MENU:
            showText(SCREEN, mainText, pygame.font.Font(None, 40), WHITE, WIDTH)
            startButton.drawButton()
            quitButton.drawButton()
        elif state == GAME:
            if currentTime - lastTime >= interval:
                Game.addComet()
                lastTime = currentTime
            if keys[pygame.K_LEFT] and Game.spaceship.checkLeftScreenBorder() == True:
                Game.spaceship.moveLeft()
            if keys[pygame.K_RIGHT] and Game.spaceship.checkRightScreenBorder(WIDTH) == True:
                Game.spaceship.moveRight()
            Game.draw(SCREEN, 660, 50, 670, 20, WHITE)
            Game.updateComets()
            if Game.checkReachComets() == True:
                Game.updateScoreStatus()
                if Game.getScore() > 0 and Game.getScore()% 10 == 0:
                    Game.updateCometSpeed()
                    Game.spaceship.updateSpeed()
                    if interval > 400: interval -= 200
            if Game.checkCrashedComets() == True:
                if Game.updateHealthStatus() == False:
                    reachedScore = Game.getScore()
                    Game.endGame()
                    state = GAME_OVER
                    interval = INTERVAL
                    Game, GameServer = None, None
            pauseButton.drawButton()
        elif state == PAUSE:
            resumeButton.drawButton()
            backButton.drawButton()
            lastTime = currentTime - 600
        elif state == GAME_OVER:
            scoreSurface = scoreFont.render(f"SCORE: {reachedScore}", True, WHITE)
            SCREEN.blit(gameOverSurface, gameOverRect)
            SCREEN.blit(scoreSurface, (320, 300))
            backButton.drawButton()
        pygame.display.update()
        FPSCLOCK.tick(FPS)
    pygame.quit()

if __name__  == "__main__":
    main()