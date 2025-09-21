from pygame import *
from random import randint 
from time import time as timer


win_height = 500
win_widht = 700
main_win = display.set_mode((win_widht, win_height))
display.set_caption('Ping-Pong Game - Zenith Meycha')

font.init()
font1 = font.Font(None, 50)

win_text = font1.render('YOU WIN! CONGRATS :D', True, (222, 185, 35))
lose_text = font1.render('YOU LOSE! TRY AGAIN :(', True, (235, 59, 5))

class GameSprite(sprite.Sprite):
    def __init__(self, image_file, x, y, widht, height, speed):
        super().__init__()
        self.image = transform.scale(image.load(image_file), (widht,height))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        main_win.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height-120:
            self.rect.y += self.speed

    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height-120:
            self.rect.y += self.speed

background = transform.scale(image.load('background.png'), (win_widht, win_height))
bat_1 = Player('bat.png', 0, 190, 20, 120, 6)
bat_2 = Player('bat.png', 680, 190, 20, 120, 6)
ball = GameSprite('smile.png', 350, 250, 70, 70, 4)

clock = time.Clock()

run = True
finish = False
while run:

    for e in event.get():
        if e.type == QUIT:
            run = False

    if finish != True:
        main_win.blit(background, (0,0))
        bat_1.reset()
        bat_2.reset()
        ball.reset()

        bat_1.update_l()
        bat_2.update_r()

    display.update()
    clock.tick(50)
