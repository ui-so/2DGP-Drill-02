from pico2d import *
import math

open_canvas(800,600)

character = load_image('character.png')
grass = load_image('grass.png')

x=400
y=90

while True:
    d = 540
    while(d > 180):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y = y + math.sin(d/360 * 2 * math.pi) * 4.1
        x = x + math.cos(d/360 * 2 * math.pi) * 4.1
        d = d - 1
        delay(0.01)


    while(x<784):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x= x+2
        delay(0.01)
    while(y<560):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y=y+2
        delay(0.01)
    while(x>20):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x= x-2
        delay(0.01)
    while(y>90):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y=y-2
        delay(0.01)
    while(x<400):
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x= x+2
        delay(0.01)


close_canvas()
