from space.comet import Comet
from space.spaceship import Spaceship
from config.button import Button
from config.config import WHITE, BLACK
from config.config import pauseText, backText, resumeText, PAUSE, GAME, GAME_OVER, WIDTH ,gameOverText
from gamemodes.gamemode import GameMode
import random
import pygame
import socket

###  Represents a game mode for single player.
class GameOfflineMode(GameMode):
    
    ###  Initializes a game mode.
    def __init__(self, spaceship: Spaceship, width: int, height: int, screen: pygame.Surface | pygame.SurfaceType):
        super().__init__(screen)
        self.spaceship: Spaceship = spaceship
        self.width: int = width
        self.height: int = height
        self.comets: list[Comet] = []
        self.healthimg: pygame.Surface = pygame.image.load("img/health.png")
        self.cometSpeed: int = 5
        self.socket: socket.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.health: int = 3
        self.score: int = 0
        self.pauseButton: Button = Button(screen, 20, 20, 100, 60,  pauseText, WHITE, 30, WHITE, 6)
        self.backButton: Button = Button(screen,200,400,400,100, backText, WHITE, 40, WHITE, 6)
        self.resumeButton: Button = Button(screen, 200, 200, 400, 100, resumeText, WHITE, 40, WHITE, 6)
        self.state: int = GAME
        self.gameOverSurface = pygame.font.Font(None, 60).render(gameOverText, True, WHITE)
        self.gameOverRect = self.gameOverSurface.get_rect()
        self.gameOverRect.center = (WIDTH // 2, 200)
        self.scoreFont = pygame.font.Font(None, 50)


    ###  Adds a comet in a list.
    def addComet(self):
        x = random.randint(0, self.width-50)
        y = 0
        self.comets.append(Comet(x, y, self.cometSpeed, "img/rock.png", None))

    ###  Draws the all elements of space.
    def draw(self, screen, hx, hy, sx, sy, colors):
        for comet in self.comets:
            comet.draw(screen)
        self.spaceship.draw(screen)
        self.drawScore(screen, sx, sy, colors)
        self.drawHealth(screen, hx, hy)

    ###  Checks if spaceship crashed in the comet.
    def checkCrashedComets(self):
        indexes = []
        for i in range(len(self.comets)):
            commetX, commetY = self.comets[i].getCoordinates()
            shipX, shipY = self.spaceship.getCoordinates()
            comet_rect = self.comets[i].cometimg.get_rect(topleft = (commetX, commetY))
            currshipframe = self.spaceship.getShipCurrentFrame()
            ship_rect = currshipframe.get_rect(topleft = (shipX, shipY))
            if comet_rect.colliderect(ship_rect):
                indexes.append(i)
        for i in indexes:
            self.socket.sendto(b"COMMETCRASH", ("127.0.0.1", 1000))
            del self.comets[i]
        if len(indexes) > 0: return True
        return False

    ###  Checks if comets reached the destination.
    def checkReachComets(self):
        indexes = []
        for i in range(len(self.comets)):
            x, y = self.comets[i].getCoordinates()
            if y > self.height: indexes.append(i)
        for i in indexes:
            self.socket.sendto(b"COMMETREACH", ("127.0.0.1", 1000))
            del self.comets[i]
        if len(indexes) > 0: return True
        return False

    ###  Updates a coordinates of all visible comets.
    def updateComets(self):
        for i in range(len(self.comets)):
            self.comets[i].updateCoor()

    ###  Updates a health status of a plauer.
    def updateHealthStatus(self):
        self.socket.sendto(b"HEALTHSTATUS", ("127.0.0.1", 1000))
        data, adress = self.socket.recvfrom(1000)
        data = int(data.decode())
        if data > 0:
            self.health = data
            return True
        return False

    ###  Updates a comet speed.
    def updateCometSpeed(self):
        if self.cometSpeed < 25: self.cometSpeed += 0.5

    ###  Updates a score of player.
    def updateScoreStatus(self):
        self.socket.sendto(b"SCORESTATUS", ("127.0.0.1", 1000))
        data, adress = self.socket.recvfrom(1000)
        data = data.decode()
        self.score = int(data)

    ###  Returns a player score.
    def getScore(self):
        return self.score

    ###  Shows a player score.
    def drawScore(self, screen, x, y, color):
        font = pygame.font.Font(None, 30)
        surface = font.render(f"SCORE: {self.score}", True, color)
        rect = surface.get_rect(topleft = (x, y))
        screen.blit(surface, rect)

    ###  Shows a player health.
    def drawHealth(self, screen, hx, hy):
        for i in range(self.health):
            screen.blit(self.healthimg, (hx+i*40, hy))

    ###  Ends the game.
    def endGame(self):
        self.socket.sendto(b"EXIT",("127.0.0.1", 1000))
        self.socket.close()

    def run(self):
        while True:
            currentTime = pygame.time.get_ticks()
            keys = pygame.key.get_pressed()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.endGame()
                    break
                if self.pauseButton.handle_event(event) == True:
                    self.state = PAUSE
                if self.state == PAUSE and self.resumeButton.handle_event(event) == True:
                    self.state = GAME
                if self.state == PAUSE and self.backButton.handle_event(event) == True:
                    self.endGame()
                    self.setServer(None)
                    break
                if self.state == GAME_OVER and self.backButton.handle_event(event) == True:
                    break
            self.screen.fill(BLACK)

            if currentTime - lastTime >= interval:
                self.addComet()
                lastTime = currentTime
            if keys[pygame.K_LEFT] and Game.spaceship.checkLeftScreenBorder() == True:
                Game.spaceship.moveLeft()
            if keys[pygame.K_RIGHT] and Game.spaceship.checkRightScreenBorder(WIDTH) == True:
                self.spaceship.moveRight()
            self.draw(SCREEN, 660, 50, 670, 20, WHITE)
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

