import pygame
from pygame.sprite import Sprite
class Alien(Sprite):
    def __init__(self,ai_settings,screen):
        """Initialize the alien"""
        super(Alien,self).__init__()
        self.screen=screen
        self.ai_settings=ai_settings

        self.image=pygame.image.load('images/alien.bmp')
        w, h = self.image.get_size()
        self.image = pygame.transform.smoothscale(self.image, (w // 7, h // 7))
        self.rect=self.image.get_rect()
        self.screen_rect=screen.get_rect()


        self.rect.x=self.rect.width
        self.rect.y=self.rect.height

        self.x=float(self.rect.x)

    def blitme(self):
        self.screen.blit(self.image,self.rect)