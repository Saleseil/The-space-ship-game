from space.animatedship import AnimatedGif
from space.figure import Figure
import pygame

###  Represents a space ship which avoids the comets.
class Spaceship(Figure):

    ###  Creates a space ship object.
    def __init__(self, x: int, y: int, speed: int, pathImg: str, colorfill: tuple | None):
        super().__init__((x, y), speed, pathImg, colorfill)
        self.spaceimg: pygame.Surface | None = None
        self.spacegif: AnimatedGif | None = None
        self.initializesSpaceVision()

    ###  Initializes a space ship image object.
    def initializesSpaceVision(self):
        path = self.getImgPath()
        if path.find('.png', 0) > 0 or path.find('.jpg', 0) > 0:
            self.spaceimg = pygame.image.load(self.getImgPath())
        elif path.find('.gif', 0) > 0:
            self.spacegif = AnimatedGif(self.getImgPath())

    ###  Moves space ship to left.
    def moveLeft(self):
        x, y = self.getCoordinates()
        x -= self.getSpeed()
        self.setCoordinates((x, y))

    ###  Moves spaceship to right.
    def moveRight(self):
        x, y = self.getCoordinates()
        x += self.getSpeed()
        self.setCoordinates((x, y))

    ###  Increments a current speed of space ship.
    def updateSpeed(self):
        self.setSpeed(self.getSpeed() + 1)

    ###  Shows a space ship to the screen.
    def draw(self, screen):
        if self.spacegif != None:
            self.spacegif.update()
            self.spacegif.draw(screen, self.getCoordinates())
        elif self.spaceimg != None:
            screen.blit(self.spaceimg, self.getCoordinates())

    ###  Cheks if space ship reached the cornerns.
    def checkLeftScreenBorder(self):
        x, y = self.getCoordinates()
        if x - self.getSpeed() < 0: return False
        return True

    ###  Cheks if space ship reached the cornerns.
    def checkRightScreenBorder(self, widthScreen):
        x, y = self.getCoordinates()
        width = self.spacegif.width if self.spacegif != None else self.spaceimg.width
        if x + width + self.getSpeed() > widthScreen: return False
        return True

    ###  Gets the space ship currents gif frames.
    def getShipCurrentFrame(self):
        return self.spacegif.frames[int(self.spacegif.current_frame)]