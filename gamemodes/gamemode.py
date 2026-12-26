from network.server import Server
import pygame

###  Represents an abstraction for game modes.
class GameMode:

    ###  Creates a game mode.
    def __init__(self, screen: pygame.Surface | pygame.SurfaceType, stars: list, FPSCLOCK: pygame.Clock):
        self.server: Server | None = Server()
        self.screen: pygame.Surface | pygame.SurfaceType = screen
        self.stars: list = stars
        self.FPSCLOCK = FPSCLOCK

    ###  Sets a server.
    def setServer(self, server: Server | None):
        self.server = server

    ###  Returns a server.
    def getServer(self):
        return self.server

    ###  Sets a screen.
    def setScreen(self, screen: pygame.Surface | pygame.SurfaceType):
        self.screen = screen

    ###  Returns a screen.
    def getScreen(self) -> pygame.Surface | pygame.SurfaceType:
        return self.screen

    ###  Returns a star list.
    def getStars(self) -> list:
        return self.stars

    ###  Sets a star list.
    def setStars(self, stars: list):
        self.stars = stars

    ###  Returns a clock.
    def getFPSLOCK(self) -> pygame.Clock:
        return self.FPSCLOCK

    ###  Sets a clock.
    def setFPSCLOCK(self, FPSCLOCK: pygame.Clock):
        self.FPSCLOCK = FPSCLOCK

    ###  Runs a gamemode.
    def run(self) -> int:
        pass



