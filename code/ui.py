import pygame
from buttons import Button

class UI:
    def __init__(self):
        self.display_surface = pygame.display.get_surface()
        self.font = pygame.font.Font(None, 50)

        self.state = "menu"

        # boutons menu principal
        self.start_btn = Button("Commencer", (540, 250), (200, 60), self.font)
        self.quit_btn = Button("Quitter", (540, 410), (200, 60), self.font)

    def handle_event(self, event):
        if self.state == "menu":
            if self.start_btn.is_clicked(event):
                return "start"

            if self.quit_btn.is_clicked(event):
                return "quit"

    def draw(self):
        if self.state == "menu":
            self.start_btn.draw(self.display_surface)
            self.quit_btn.draw(self.display_surface)
