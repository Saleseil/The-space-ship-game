import pygame

from gamemodes.gamemode import GameMode
from gamemodes.gameoffline import GameOfflineMode
from config.config import *
from config.button import Button
class Game:

    ###  Represents a main control of game.
    def __init__(self):
        self.gameMode: GameMode | None = None
        self.state: int = MENU
        self.stars: list = []
        self.screen: pygame.Surface | pygame.SurfaceType = pygame.display.set_mode((WIDTH, HEIGHT))
        self.interval: int = INTERVAL
        self.startButton = Button(self.screen, 200, 300, 400, 100, startText, WHITE, 40, WHITE, 6)
        self.quitButton = Button(self.screen, 200, 450, 400, 100, quitText, WHITE, 40, WHITE, 6)
        self.FPSCLOCK = pygame.time.Clock()

    ###  Runs an application.
    def run(self):
        pygame.display.set_caption("Space")
        self.stars = initStars(WIDTH, HEIGHT)
        running = True
        while running:
            for event in pygame.event.get():
                if self.quitButton.handle_event(event) == True or event.type == pygame.QUIT:
                    running = False
                    break
                if self.startButton.handle_event(event) == True:
                    self.gameMode = GameOfflineMode(WIDTH, HEIGHT, self.screen, self.stars, self.FPSCLOCK)
                    if self.gameMode.run() < 0:
                        running = False
                    else:
                        self.gameMode = None
            self.screen.fill(BLACK)
            drawStars(self.screen, self.stars, WIDTH, HEIGHT)
            showText(self.screen, mainText, pygame.font.Font(None, 40), WHITE, WIDTH)
            self.startButton.drawButton()
            self.quitButton.drawButton()
            pygame.display.update()
            self.FPSCLOCK.tick(FPS)

