from pygame import *

window = display.set_mode((600,600))
display.set_caption('ПИНГ-ПОНГ')
display.set_icon(image.load('free-icon-disco-ball-2360761.png'))
background = (232,158,184)

clock = time.Clock()
FPS = 60

font.init()
font_all = font.Font(None, 50 )
lose_text = font_all.render('ИГРОК СПРАВА ВЫИГРАЛ!', True, (255,255,255))
win_text = font_all.render('ИГРОК СЛЕВА ВЫИГРАЛ!', True, (255, 255,255))


#GameSprite
class GameSprite(sprite.Sprite):
    def __init__(self, filename, x, y, width, height, speed):
        super().__init__()
        self.image = transform.scale(image.load(filename),(width, height))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def show(self):
        window.blit(self.image,(self.rect.x, self.rect.y))
        

#Стены
class Walls(GameSprite):
    def move_1(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > -50:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < 400:
            self.rect.y += self.speed
    def move_2(self):
            keys_pressed = key.get_pressed()
            if keys_pressed[K_a] and self.rect.y > -50:
                self.rect.y -= self.speed
            if keys_pressed[K_z] and self.rect.y < 400:
                self.rect.y += self.speed
    

class Ball(GameSprite):
    def show(self):
        window.blit(self.image,(self.rect.x, self.rect.y ))

    
wall1 = Walls('racket.png',50, 310, 30, 200, 5)
wall2 = Walls('racket.png',500, 310, 30, 200, 5)
bal = Ball('free-icon-disco-ball-2360761.png', 200, 250, 60, 60, 10)

speed_x = 3
speed_y = 3

finish = False
game = True
while game:

    bal.rect.x += speed_x
    bal.rect.y += speed_y

    if not finish:
        window.fill(background)
        wall1.show()
        wall2.show()
        bal.show()
        wall1.move_1()
        wall2.move_2()
   
    
    if bal.rect.y > 600-50 or bal.rect.y < 0:
           speed_y *= -1

    if sprite.collide_rect(wall1, bal) or sprite.collide_rect(wall2, bal):
        speed_x *= -1

    if bal.rect.x > 550:
        window.blit(win_text, (70,320))
        finish = True
    if bal.rect.x < 50:
        window.blit(lose_text, (70,320))
        finish = True


    for e in event.get():
        if e.type == QUIT:
            game = False
    display.update()
    clock.tick(FPS)