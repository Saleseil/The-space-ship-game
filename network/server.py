import threading
from socket import socket
from socket import AF_INET
from socket import SOCK_DGRAM


###  Represents a server which maintains information about player score and health points.
class Server:

    ###  Initializes a server.
    def __init__(self):
        self.running: bool = True
        self.server_thread: threading.Thread = threading.Thread(
            target=self.run,
            daemon=True
        )
        self.score: int = 0
        self.scoreIncr: int = 2
        self.health: int = 3
        self.socket: socket = socket(AF_INET, SOCK_DGRAM)
        self.socket.bind(("127.0.0.1", 1000))

    ###  Updates the current player score.
    def updateScore(self):
        self.score += self.scoreIncr

    ###  Updates the current player health points.
    def updateHealth(self):
        self.health -= 1

    ###  Notifies a current player about his current health points.
    def sendHealth(self, adress):
        self.socket.sendto(str(self.health).encode(), adress)

    ###  Notifies a current player about his curent score.
    def sendScore(self, adress):
        self.socket.sendto(str(self.score).encode(), adress)

    ###  Raises a score increment.
    def updateScoreIncr(self, relscore):
        self.scoreIncr += relscore

    ###  Runs a server.
    def run(self):
        while self.running:
            data, adress = self.socket.recvfrom(1000)
            data = data.decode()
            if data == "SCORESTATUS":
                self.sendScore(adress)
            elif data == "HEALTHSTATUS":
                self.sendHealth(adress)
            elif data == "COMMETREACH":
                self.updateScore()
            elif data == "COMMETCRASH":
                self.updateHealth()
            elif data == "EXIT":
                self.running = False
        self.socket.close()