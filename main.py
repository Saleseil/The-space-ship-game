from game import Game
import pygame


###  Entry point.
def main():
    pygame.init()
    Game().run()
    pygame.quit()

if __name__  == "__main__":
    main()