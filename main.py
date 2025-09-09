import pygame
import numpy as np
import random
from os import listdir
from os.path import join, isfile

pygame.init()

window = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
timer = 18000
running = True
font = pygame.font.Font(None, 48)
alert_text = ""
alert_timer = 0 
show_timer = 0

card_images = [pygame.image.load(join("assets", image)) for image in listdir("assets") if isfile(join("assets", image))]

cards_pos = []
cards = []

class Card:
    def __init__(self, x, y, integer):
        self.rect = pygame.Rect(x, y, 120, 120)
        self.integer = integer
        self.flipped = False

    def draw(self, surface):
        if self.flipped:
            surface.blit(card_images[self.integer], self.rect)
        else:
            surface.blit(card_images[0], self.rect)

    def flip(self):
        self.flipped = True

def create_grid(card_images):
    grid = [(x, y) for x in range(1, 5) for y in range(1, 4)]
    
    for i in range(len(card_images)-1):
        choice = random.choice(grid)
        cards_pos.append([choice])
        grid.remove(choice)

    for i in range(len(card_images)-1):
        choice = random.choice(grid)
        cards_pos[i].append(choice)
        grid.remove(choice)

def draw_grid(card_images, card_pos):
    for i in range(len(card_pos)):
        pos1, pos2 = card_pos[i]
        cards.append(Card(pos1[0] * 120, pos1[1] * 120, (i+1)))
        cards.append(Card(pos2[0] * 120, pos2[1] * 120, (i+1)))

create_grid(card_images)
draw_grid(card_images, cards_pos)

while running:
    flipped_cards = [card for card in cards if card.flipped]

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            for card in cards:
                if card.rect.collidepoint(pos):
                    card.flip()

    if len(flipped_cards) == 2 and alert_timer == 0:
        alert_timer = 60 
        show_timer = 20
        if flipped_cards[0].integer == flipped_cards[1].integer:
            alert_text = "Match!"
        else:
            alert_text = "No Match!"

    if show_timer == 1:
        if flipped_cards[0].integer == flipped_cards[1].integer:
            cards.remove(flipped_cards[0])
            cards.remove(flipped_cards[1])
        else:
            flipped_cards[0].flipped = False
            flipped_cards[1].flipped = False

    window.fill("blue")
    text_surface_timer = font.render(f"timer: {timer} secs", True, (255, 255, 255))
    text_rect_timer = text_surface_timer.get_rect(center=(300, 550))
    window.blit(text_surface_timer, text_rect_timer)
    for card in cards:
        card.draw(window)
    if alert_timer > 0:
        text_surface = font.render(alert_text, True, (255, 255, 0))
        text_rect = text_surface.get_rect(center=(400, 50))
        window.blit(text_surface, text_rect)
        alert_timer -= 1
    if show_timer > 0:
        show_timer -= 1
    if timer == 0:
        running = False
    else :
        timer -= 1
    pygame.display.flip()
    clock.tick(60)
    
print("Time's up!")
pygame.quit()