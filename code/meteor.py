import pygame
from random import randint, uniform

class Meteor(pygame.sprite.Sprite):
    def __init__(self, all_sprites, surf, pos, groups):
        super().__init__(groups)

        self.original_surf = surf
        self.image = surf
        self.rect = self.image.get_frect(center=pos)

        self.all_sprites = all_sprites

        self.direction = pygame.Vector2(uniform(-0.5, 0.5), 1)
        self.speed = randint(400, 500)

        self.rotation = 0
        self.rotation_speed = randint(40, 80)

        self.spawn_time = pygame.time.get_ticks()
        self.lifetime = 3000

    def update(self, dt):
        self.rect.center += self.direction * self.speed * dt

        # rotation
        self.rotation += self.rotation_speed * dt
        self.image = pygame.transform.rotozoom(self.original_surf, self.rotation, 1)
        self.rect = self.image.get_frect(center=self.rect.center)

        # disparition
        if pygame.time.get_ticks() - self.spawn_time > self.lifetime:
            self.kill()