import pygame
from constants import *

pygame.font.init()

class Tile(pygame.sprite.Sprite):
    def __init__(self, game, x, y, text):
        self.groups = game.object_group
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.font = pygame.font.SysFont("Courier New", 20)
        self.game = game
        self.length = TILE_SIZE
        self.x, self.y = x, y
        self.text = text
        self.rect = self.image.get_rect()

    def mouse_over(self, mouse_x, mouse_y):
        return (mouse_y >= self.rect.y and mouse_y <= self.rect.y + TILE_SIZE and mouse_x >= self.rect.x and mouse_x <= self.rect.x + TILE_SIZE)
    

    def update(self):
        self.rect.x = self.x * TILE_SIZE
        self.rect.y = self.y * TILE_SIZE

    def draw(self, screen):
        text_surface = self.font.render(self.text, True, 'black')
        text_rect = text_surface.get_rect(center=self.rect.center)
        if self.text != 'empty':
            pygame.draw.rect(screen, 'blue', (self.rect.x, self.rect.y, self.length, self.length))
            screen.blit(text_surface, text_rect)
        pygame.draw.rect(screen, 'black', (self.rect.x, self.rect.y, TILE_SIZE, TILE_SIZE), 2) 

        