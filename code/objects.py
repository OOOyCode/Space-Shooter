import pygame
from os.path import join
from random import choice

class Objects(pygame.sprite.Sprite):
    def __init__(self, groups, pos, player_sprite):
        super().__init__(groups)

        base = pygame.image.load(join("images", "explosion", "0.png")).convert_alpha()

        self.type = choice(["Speed", "Size", "Shoot"])
        self.bonus = choice([True, False])

        # color per type
        colors = {
            "Speed": (0, 255, 0),
            "Size": (0, 150, 255),
            "Shoot": (255, 255, 0)
        }

        color = colors[self.type]
        if not self.bonus:
            color = (color[0] // 2, color[1] // 2, color[2] // 2)

        self.image = base.copy()
        self.image.fill(color, special_flags=pygame.BLEND_RGB_ADD)
        self.rect = self.image.get_frect(center=pos)

        self.speed = 120
        self.player_sprite = player_sprite

    def update(self, dt):
        self.rect.y += self.speed * dt

        player = self.player_sprite.sprite

        if player and self.rect.colliderect(player.rect) and player.active_effect is None:

            if self.type == "Speed":
                def apply():
                    player.speed = player.base_speed + (200 if self.bonus else -200)

                def reset():
                    player.speed = player.base_speed

                player.set_effect(
                    "Speed BOOST" if self.bonus else "Speed MALUS",
                    5000,
                    apply,
                    reset
                )

            elif self.type == "Shoot":
                def apply():
                    player.cooldown = 150 if self.bonus else 600

                def reset():
                    player.cooldown = player.base_cooldown

                player.set_effect(
                    "Fast Shoot" if self.bonus else "Slow Shoot",
                    5000,
                    apply,
                    reset
                )

            elif self.type == "Size":
                def apply():
                    player.scale = 0.5 if self.bonus else 1.2

                def reset():
                    player.scale = 1

                player.set_effect(
                    "Size Change",
                    3000,
                    apply,
                    reset
                )

            self.kill()

        if self.rect.top > 720:
            self.kill()