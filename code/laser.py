import pygame
from animations import AnimatedExplosion
from objects import Objects
from os.path import join

class Laser(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups, meteor_sprites, all_sprites, player_sprite):
        super().__init__(groups)

        self.image = surf
        self.rect = self.image.get_frect(midbottom=pos)

        self.meteor_sprites = meteor_sprites
        self.all_sprites = all_sprites
        self.player_sprite = player_sprite

        self.explosion_frames = [
            pygame.image.load(join('images', 'explosion', f'{i}.png')).convert_alpha()
            for i in range(21)
        ]

    def update(self, dt):
        self.rect.y -= 400 * dt

        collided = pygame.sprite.spritecollide(self, self.meteor_sprites, True)
        player = self.player_sprite.sprite
        if collided:
            self.kill()
            player.score += 10
            AnimatedExplosion(self.explosion_frames, self.rect.center, self.all_sprites)
            objects_sprites = pygame.sprite.Group()
            Objects((self.all_sprites, objects_sprites), self.rect.center, self.player_sprite)

        if self.rect.bottom < 0:
            self.kill()