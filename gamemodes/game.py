from network.server import Server
from gamemodes.gamemode import GameMode
from config.config import *

class Game:

    ###  Represents a main control of game.
    def __init__(self):
        self.gameMode: GameMode | None = None
        self.state: int = MENU
        self.stars: list = []
        self.screen: pygame.Surface | pygame.SurfaceType = pygame.display.set_mode((WIDTH, HEIGHT))
        self.server: Server | None = None
        self.interval: int = INTERVAL


    def run(self):
        FPSCLOCK = pygame.time.Clock()
        lastTime = 0
        pygame.init()
        pygame.display.set_caption("Space")
        self.stars = initStars(WIDTH, HEIGHT)

        while True:
            self.screen.fill(BLACK)
            drawStars(self.screen, self.stars, WIDTH, HEIGHT)

