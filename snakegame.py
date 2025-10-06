import pygame 
from pygame.locals import *
import time 
import random


pygame.init()
background_color = (10, 25, 47)     # Dark Blue
snake_color = (0, 255, 0)         # Cyan
food_color = (255, 0, 255)          # Magenta
score_color = (224, 224, 224)        # Light Gray
yellow = (255,255,0)

win_width = 1000
win_height = 400
window = pygame.display.set_mode((win_width,win_height))

pygame.display.set_caption("Snake Game")
time.sleep(10)

snake = 20 
snake_speed = 15
clock = pygame.time.Clock()
# fonts = pygame.font.get_fonts()
# print (fonts)
font_style = pygame.font.SysFont("cambria",30)
score_font = pygame.font.SysFont("cambriamath",30)
def user_score(score):
    number = score_font.render("Score:"+str(score),True,snake_color)
    window.blit(number,[10,10])

def game_snake(snake,snake_length_list):
    for x in snake_length_list:
        pygame.draw.rect(window,snake_color,[x[0],x[1],snake ,snake])
    
def message(msg):
    msg = font_style.render(msg,True,snake_color)
    window.blit(msg,[win_width/6, win_height/3])
def game_loop():
    gameOver = False
    gameClose = False

    x1 = win_width/2
    y1 = win_height/2

    x1_change = 0
    y1_change = 0

    snake_length_list=[]
    snake_length = 1 
    
    foodx = round(random.randrange(0,win_width - snake)/10.0)*10.0
    foody = round(random.randrange(0,win_height -snake)/10.0)*10.0
    while not gameOver:
      while gameClose == True:  
          window.fill(background_color)
          message("you lost!! press P to play again and Q to quit the game ")
          user_score(snake_length - 1)
          pygame.display.update()
          for event in pygame.event.get():
              if event.type == pygame.KEYDOWN:
                 
                  if event.key == pygame.K_q:
                      gameOver = True 
                      gameClose = False
                  elif event.key == pygame.K_p:
                      game_loop()
      for event in pygame.event.get():
                 if event.type == pygame.QUIT:
                      gameOver = True
                 if event.type == pygame.KEYDOWN:
                   if event.key == K_LEFT:
                      x1_change = -snake
                      y1_change = 0 
                   elif event.key == K_RIGHT:
                      x1_change = snake
                      y1_change = 0
                   elif event.key == pygame.K_UP:
                      x1_change = 0
                      y1_change = -snake
                   elif event.key == pygame.K_DOWN:
                      x1_change = 0
                      y1_change = snake
      if x1 > win_width or x1< 0 or y1 > win_height or y1< 0:
                    gameClose = True 
      x1 += x1_change
      y1 += y1_change
      window.fill(background_color)
      pygame.draw.rect(window,yellow,[foodx,foody,snake,snake])
      snake_size = []
      snake_size.append(x1)
      snake_size.append(y1)
      snake_length_list.append(snake_size)
      if len(snake_length_list)>snake_length:
          del snake_length_list[0]
      for x in snake_length_list[:-1]:
         if x == snake_size:
             game_close = True
      game_snake(snake,snake_length_list)
      user_score(snake_length - 1 )
      pygame.display.update()
      if abs(x1 - foodx) < snake and abs(y1 - foody) < snake:
        foodx = round(random.randrange(0,win_width - snake)/10.0)*10.0
        foody = round(random.randrange(0,win_height -snake)/10.0)*10.0
        snake_length += 1 
      clock.tick(snake_speed)
    pygame.quit()
    quit()
game_loop()



