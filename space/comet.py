import pygame
from space.figure import Figure

###  Represents a comet.
class Comet(Figure):

    ###  Creates a comet.
    def __init__(self, x: int, y: int, speed: int, pathImg: str, colorfill: tuple | None):
        super().__init__((x, y), speed, pathImg, colorfill)
        self.cometimg: pygame.Surface = pygame.image.load(pathImg)

    ###  Updates a coordinates of comet.
    def updateCoor(self):
        x, y = self.getCoordinates()
        y += self.getSpeed()
        self.setCoordinates((x,y))

    ###  Shows a comet to the screen.
    def draw(self, screen):
        screen.blit(self.cometimg, self.getCoordinates())
