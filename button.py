import pygame
from constants import *

pygame.font.init()

class Button(pygame.sprite.Sprite):
    def __init__(self, game, x, y, width, height, text, font_size=30):
        self.groups = game.object_group
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.image = pygame.Surface((width, height))
        self.font = pygame.font.SysFont("Courier New", font_size)
        self.game = game
        self.width = width
        self.height = height
        self.text = text
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.text_color = 'white'
        self.bg_color = 'blue'
        self.hover_color = 'darkblue'
        self.selected = False
        self.selected_color = 'green'
        self.current_color = self.bg_color

    def mouse_over(self, mouse_x, mouse_y):
        return (self.rect.x <= mouse_x <= self.rect.x + self.width and
                self.rect.y <= mouse_y <= self.rect.y + self.height)

    def update(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if self.mouse_over(mouse_x, mouse_y):
            self.current_color = self.hover_color
        elif self.selected:
            self.current_color = self.selected_color
        else:
            self.current_color = self.bg_color

    def draw(self, screen):
        # Draw button background
        pygame.draw.rect(screen, self.current_color,
                        (self.rect.x, self.rect.y, self.width, self.height))
        # Draw border
        pygame.draw.rect(screen, 'black', (self.rect.x, self.rect.y, self.width, self.height), 3)
        # Draw text
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
