from pico2d import *
import math
def square_move(x, y):
    if x < 784 and y <= 90:
        x += 2
        y = 90
    elif x >= 784 and y < 560:
        x = 784
        y += 2
    elif x > 16 and y >= 560:
        x -= 2
        y = 560
    elif x <= 16 and y > 90:
        x = 16
        y -= 2
    return x, y
def circle_move(a, x, y):
    x = 400 + 210 * math.cos(a)
    y = 300 + 210 * math.sin(a)
    return x, y
open_canvas()
grass = load_image('grass.png')
char = load_image('character.png')
rotationType = 1 # -1: circle, 1: square
angle = math.radians(270)
a = angle
x = 400
y = 90
while True:
    clear_canvas()
    grass.draw_now(400, 30)
    if rotationType == 1:
        x, y = square_move(x, y)
        char.draw_now(x, y)
        if x == 400 and y == 90:
            rotationType *= -1
            a = angle
    elif rotationType == -1:
        x, y = circle_move(a, x, y)
        char.draw_now(x, y)
        a -= 0.01
        if a >= angle:
            rotationType *= -1
            x = 400
            y = 90
    delay(0.002)