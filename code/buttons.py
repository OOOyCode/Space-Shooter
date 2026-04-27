import pygame

class Button:
    def __init__(self, text, pos, size, font):
        self.rect = pygame.Rect(pos, size)
        self.text = text
        self.font = font

        self.default_color = (60, 60, 60)
        self.hover_color = (100, 100, 100)

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()

        # hover
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.default_color

        pygame.draw.rect(surface, color, self.rect, border_radius=8)

        # texte
        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def is_clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN and
            event.button == 1 and
            self.rect.collidepoint(event.pos)
        )