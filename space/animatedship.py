from PIL import Image
import pygame

###  Represents a object that shows a picture in 'gif' format.
class AnimatedGif:

    ###  Initializes a gif object.
    def __init__(self, path):
        gif = Image.open(path)
        self.frames = []
        for i in range(gif.n_frames):
            gif.seek(i)
            frame = gif.convert("RGBA")
            surface = pygame.image.fromstring(
                frame.tobytes(),
                frame.size,
                "RGBA"
            )
            self.frames.append(surface)
        gif.close()
        self.width, self.height = gif.size
        self.current_frame: int = 0
        self.animation_speed: float = 0.2

    ###  Updates a speed.
    def update(self):
        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.frames):
            self.current_frame = 0

    ###  Shows a 'gif' object to the screen.
    def draw(self, screen, coordinates: tuple):
        x, y = coordinates
        screen.blit(
            self.frames[int(self.current_frame)],
            (x, y)
        )