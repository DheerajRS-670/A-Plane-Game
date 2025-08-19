# after the game is over, please exit and re-run the code #

# imports #
import pygame as py
from sys import exit
from random import randint
import os

# defining the way the score is read and used #
def display_score():
    current_time = int(py.time.get_ticks() / 100) - start_time
    score_surf = FONT.render(f'score:{current_time}',False,(64,64,64))
    score_rect = score_surf.get_rect(center = (400,50))
    screen.blit(score_surf,score_rect)

# inits #
py.init()
py.font.init()

pixel_type_font = os.path.join(r'fonts\Pixeltype.ttf')
# font #
FONT = py.font.Font(pixel_type_font, 70)

# state of game #
game_active = False

# screen #
screen = py.display.set_mode((800,700))
py.display.set_caption("Sky League")

# clock(used to get frames per second) #
clock = py.time.Clock()

# desining the starting time #
start_time = int(py.time.get_ticks() / 1000)

# the sky background #
sky = py.image.load(r'images\sky.png').convert_alpha()

# game over state #
game_over = py.image.load(r'images\crashed.png').convert_alpha()
game_over_rect = game_over.get_rect(center = (400,390))

# obstacle #
obstacle = py.image.load(r'images\obstacle.png').convert_alpha()
obstacle_small = py.transform.scale(obstacle, (100,200))
obstacle_rect = obstacle_small.get_rect(center = (750, randint(100,690)))


# top surface #
top = py.Surface((800,25))
top_rect = top.get_rect(center = (400,10))
top.fill('gold')

# plane #
plane = py.image.load(r'images\plane.png').convert_alpha()
plane_s = py.transform.scale(plane, (76,50))
plane_rect = plane_s.get_rect(center = (200,400))
plane_g = 0

# bottom surface #
bottom = py.Surface((800,25))
bottom_rect = bottom.get_rect(center = (400,690))
bottom.fill('gold')

# while true loop(while game is running) #
while True:
    
# to look for a specific event in pygame #
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            exit()

# to check if the mouse button is clicked #
            
        if event.type == py.MOUSEBUTTONDOWN:
            plane_g = -15
            game_active = True

    if game_active:

# blits #

        screen.blit(sky,(0,0))
        screen.blit(plane_s, plane_rect)
        screen.blit(top,top_rect)
        screen.blit(bottom,bottom_rect)
        display_score()

        screen.blit(obstacle_small,obstacle_rect)
        
# defining the speed of obstacle #
        obstacle_rect.x -= 8

# defining the spawn locations of the obstacle after it moves out of the display surface #
    
        if obstacle_rect.x <= 0:
            obstacle_rect.x = 800
            obstacle_rect.y = randint(100, 400)

# collision detections #
        if plane_rect.colliderect(bottom_rect):
            game_active = False

        if plane_rect.colliderect(top_rect):
            game_active = False

        if plane_rect.colliderect(obstacle_rect):
            game_active = False

# plane gravity #
        plane_g += 1
        plane_rect.y += plane_g

        if plane_rect.y <= 0:
            game_active = False

    else:
        screen.blit(game_over,game_over_rect)
        display_score()

# the end #

    py.display.update()
    clock.tick(45)