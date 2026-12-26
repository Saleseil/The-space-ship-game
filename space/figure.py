
###  Represents a abstraction of all figures.
class Figure:
    def __init__(self, coordinates: tuple, speed: int, img: str, colorfill: tuple | None):
        self.coordinates = coordinates
        self.speed = speed
        self.img = img
        self.colorfill = colorfill

    ###  Returns a coordinates of a figure.
    def getCoordinates(self) -> tuple:
        return self.coordinates

    ###  Sets a coordinates for a figure.
    def setCoordinates(self, coordinates: tuple):
        self.coordinates = coordinates

    ###  Returns a speed of the figure.
    def getSpeed(self) -> int:
        return self.speed

    ###  Sets a speed of the figure.
    def setSpeed(self, speed: int):
        self.speed = speed

    ###  Returns a image path of the figure.
    def getImgPath(self) -> str:
        return self.img

    ###  Sets a imaga path of the figure.
    def setImgPath(self, img: str):
        self.img = img

    ###  Returns a color of the figure.
    def getFigureColor(self) -> tuple:
        return self.colorfill

    ###  Sets a color of the figure.
    def setFigureColor(self, colorfill: tuple | None):
        self.colorfill = colorfill