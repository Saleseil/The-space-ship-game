from network.server import Server
import pygame

###  Represents an abstraction for game modes.
class GameMode:

    def __init__(self, screen: pygame.Surface | pygame.SurfaceType, stars: list):
        self.server: Server | None = None
        self.screen: pygame.Surface | pygame.SurfaceType = screen
        self.stars: list = stars

    def setServer(self, server: Server | None):
        self.server = server

    def getServer(self):
        return self.server

    def setScreen(self, screen: pygame.Surface | pygame.SurfaceType):
        self.screen = screen

    def getScreen(self) -> pygame.Surface | pygame.SurfaceType:
        return self.screen

    def getStars(self) -> list:
        return self.stars

    def setStars(self, stars: list):
        self.stars = stars

    def run(self):
        pass



