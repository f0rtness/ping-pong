from pygame import*

font.init()

window = display.set_mode((600,500))
backround = (200,255,255)

shrift = font.Font(None, 36)

lose1 = shrift.render('Башмак 1 ПРОИГРАЛ', True,(255 ,0 ,0))
lose2 = shrift.render('Башмак 2 ПРОИГРАЛ', True , (255,0,0))

game = True
finish = False
clock = time.Clock()
class GameSprite(sprite.Sprite):
    def __init__(self, image_player , player_x , player_y , player_speed , width , height):
        super().__init__()
        self.image = transform.scale(image.load (image_player),( width , height))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.speed = player_speed
    def reset(self):
        window.blit(self.image, (self.rect.x , self.rect.y))

class Player(GameSprite):
    def right_console(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y >5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y <420:
            self.rect.y += self.speed
    def left_console(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y >5:
            self.rect.y -=self.speed
        if keys[K_s] and self.rect.y <420:
            self.rect.y += self.speed

       
sprite1 = Player('racket.png', 30 ,200, 4 , 50 ,150)
sprite2 = Player('racket2.png', 520 ,200, 4 , 50 , 150)
ball = GameSprite('ball.png' , 200, 200,4 , 50, 50)
speed_x = 4
speed_y = 4
while game ==True:
    for e in event.get():
        if e.type == 'QUIT':
            game == False
    if finish != True:
        window.fill(backround)
        sprite1.left_console()
        sprite2.right_console()
        sprite1.reset()
        sprite2.reset()
        ball.reset()
        ball.rect.x +=speed_x
        ball.rect.y +=speed_y
        if sprite.collide_rect(ball, sprite1 ) or sprite.collide_rect(ball, sprite2):
            speed_x*=-1
            speed_y*=1
        if ball.rect.y>450 or ball.rect.y<0:
            speed_y*=-1
        if ball.rect.x<0 :
            finish = True
            game= False
            window.blit(lose1 , (200,200))
        if ball.rect.x>600:
            finish = True
            game = False
            window.blit(lose2, (200,200))
        

    display.update()
    clock.tick(60)
