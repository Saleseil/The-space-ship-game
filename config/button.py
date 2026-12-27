import pygame.rect
import pygame

###  Represents a button object.
class Button:

    ###  Creates a button.
    def __init__(self, screen: pygame.Surface, x: int, y: int, width: int, height: int, text: str, text_color: tuple, text_size: int, button_color: tuple, border: int):
        self.screen = screen
        self.rect = pygame.Rect(x,y,width,height)
        self.text = text
        self.text_size = text_size
        self.font = pygame.font.Font(None, self.text_size)
        self.text_color = text_color
        self.text_surf = self.font.render(self.text, True, self.text_color)
        self.text_rect = self.text_surf.get_rect(center=self.rect.center)
        self.buttonColor = button_color
        self.border = border

    ###  Draw a button to the screen.
    def drawButton(self):
        pygame.draw.rect(self.screen, self.buttonColor, self.rect, self.border)
        self.screen.blit(self.text_surf, self.text_rect)

    ###  Checks if a button is being clicked.
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False
