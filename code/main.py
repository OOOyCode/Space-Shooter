import pygame
from os.path import join
from random import randint

from player import Player
from meteor import Meteor
from stars import Star
from ui import UI
from settings import *

pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Shooter")

clock = pygame.time.Clock()

star_surf = pygame.image.load(join('images', 'star.png')).convert_alpha()
meteor_surf = pygame.image.load(join('images', 'meteor.png')).convert_alpha()
font = pygame.font.Font(join('images', 'Oxanium-Bold.ttf'), 40)

all_sprites = pygame.sprite.Group()
laser_sprites = pygame.sprite.Group()
meteor_sprites = pygame.sprite.Group()
player_sprite = pygame.sprite.GroupSingle()

for _ in range(20):
    Star(all_sprites, star_surf)

player = Player((all_sprites, player_sprite), laser_sprites, meteor_sprites, all_sprites, player_sprite)
ui = UI()

meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 200)

def display_score_lives():
    text = font.render(str(player.score), True, (240, 240, 240))
    rect = text.get_frect(midbottom=(WINDOW_WIDTH / 2, WINDOW_HEIGHT - 50))
    screen.blit(text, rect)

    text = font.render(str(player.lives), True, (240, 240, 240))
    rect = text.get_frect(midbottom=((WINDOW_WIDTH / 2)+ 100, WINDOW_HEIGHT - 50))
    screen.blit(text, rect)

def draw_effect_hud(screen, player):
    if player.active_effect:
        font = pygame.font.Font(None, 40)

        # fade out after 2 seconds
        if pygame.time.get_ticks() - player.effect_end_time > 5000:
            player.active_effect = None
            return

        text = font.render(player.active_effect, True, (255, 255, 255))

        rect = text.get_rect(topleft=(20, 20))

        bg_rect = rect.inflate(20, 15)

        pygame.draw.rect(screen, (30, 30, 30), bg_rect, border_radius=8)
        pygame.draw.rect(screen, (200, 200, 200), bg_rect, 2, border_radius=8)

        screen.blit(text, rect)

while player.running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            player.running = False

        if event.type == meteor_event:
            x = randint(0, WINDOW_WIDTH)
            y = randint(-200, -100)
            Meteor(all_sprites, meteor_surf, (x, y), (all_sprites, meteor_sprites))
 
    screen.fill("#3a2e3f")
    if not player.paused:
        all_sprites.update(dt)
        all_sprites.draw(screen)
        display_score_lives()
    else:
        all_sprites.draw(screen)
        ui.draw()
        display_score_lives()
        player.input()

    draw_effect_hud(screen, player)

    if player.game_over:
        player.running = False
    
    match ui.handle_event(event) :
        case "quit": player.running = False
        case "start": player.paused = False

    pygame.display.update()

pygame.quit()