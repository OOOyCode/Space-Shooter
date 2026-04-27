import pygame
from os.path import join
from laser import Laser
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, groups, laser_sprites, meteor_sprites, all_sprites, player_sprite):
        super().__init__(groups)

        # base image
        self.base_image = pygame.image.load(join('images', 'player.png')).convert_alpha()
        self.image = self.base_image.copy()
        self.rect = self.image.get_frect(center=(WIDTH / 2, HEIGHT / 2))
        self.mask = pygame.mask.from_surface(self.image)

        # groups
        self.laser_sprites = laser_sprites
        self.meteor_sprites = meteor_sprites
        self.all_sprites = all_sprites
        self.player_sprite = player_sprite

        # movement
        self.direction = pygame.Vector2()
        self.speed = 300
        self.base_speed = 300

        # shooting
        self.can_shoot = True
        self.shoot_time = 0
        self.cooldown = 400
        self.base_cooldown = 400

        # state
        self.paused = False
        self.running = True
        self.game_over = False

        # effects system
        self.active_effect = None
        self.effect_end_time = 0
        self.reset_callback = None

        # shrink
        self.scale = 1
        self.shrink_anim = False
        self.shrink_start = 0
        self.shrinked = False

        # dash
        self.dashing = False
        self.dash_speed = 700
        self.dash_time = 0
        self.dash_duration = 150

        # stats
        self.lives = 5
        self.score = 0

        # input assets
        self.laser_surf = pygame.image.load(join('images', 'laser.png')).convert_alpha()
        self.laser_sound = pygame.mixer.Sound(join('audio', 'laser.wav'))

    # ---------------- EFFECT SYSTEM ----------------
    def set_effect(self, name, duration, apply_func, reset_func):
        self.active_effect = name
        self.effect_end_time = pygame.time.get_ticks() + duration
        self.reset_callback = reset_func
        apply_func()

    def update_effect(self):
        if self.active_effect:
            if pygame.time.get_ticks() >= self.effect_end_time:
                if self.reset_callback:
                    self.reset_callback()
                self.active_effect = None
                self.reset_callback = None

    # ---------------- INPUT ----------------
    def input(self):
        keys = pygame.key.get_pressed()
        recent = pygame.key.get_just_pressed()

        self.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
        self.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])

        if self.direction.length() > 0:
            self.direction = self.direction.normalize()

        if recent[pygame.K_ESCAPE]:
            self.running = False
            
        if recent[pygame.K_w]: 
            if not self.dashing and self.direction.length() > 0:
                self.dashing = True 
                self.dash_time = pygame.time.get_ticks()

        # shoot
        if recent[pygame.K_SPACE] and self.can_shoot:
            Laser(
                self.laser_surf,
                self.rect.midtop,
                (self.all_sprites, self.laser_sprites),
                self.meteor_sprites,
                self.all_sprites,
                self.player_sprite
            )
            self.can_shoot = False
            self.shoot_time = pygame.time.get_ticks()
            self.laser_sound.play()

    # ---------------- MOVEMENT ----------------
    def move(self, dt):
        self.rect.center += self.direction * self.speed * dt
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))

    # ---------------- EFFECTS (dash + shrink rendering) ----------------
    def apply_visuals(self, dt):
        now = pygame.time.get_ticks()

        # dash
        if self.dashing:
            if now - self.dash_time < self.dash_duration:
                self.rect.center += self.direction * self.dash_speed * dt
            else:
                self.dashing = False

        # shrink animation
        img = self.base_image.copy()

        size = (
            int(img.get_width() * self.scale),
            int(img.get_height() * self.scale)
        )

        center = self.rect.center
        self.image = pygame.transform.scale(img, size)
        self.rect = self.image.get_rect(center=center)
        self.mask = pygame.mask.from_surface(self.image)

    # ---------------- SHOOT COOLDOWN ----------------
    def cooldowns(self):
        if not self.can_shoot:
            if pygame.time.get_ticks() - self.shoot_time >= self.cooldown:
                self.can_shoot = True

    # ---------------- COLLISIONS ----------------
    def collisions(self):
        if pygame.sprite.spritecollide(self, self.meteor_sprites, True, pygame.sprite.collide_mask):
            self.lives -= 1
            if self.lives <= 0:
                self.game_over = True

    # ---------------- UPDATE ----------------
    def update(self, dt):
        self.update_effect()
        self.input()
        self.move(dt)
        self.apply_visuals(dt)
        self.cooldowns()
        self.collisions()