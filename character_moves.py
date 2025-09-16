from pico2d import *


open_canvas()
man = load_image('character.png')

def man_draw(x: int, y: int):
    clear_canvas()
    man.draw_now(x, y)
    delay(0.1)


def move_right():
    y = 50
    for x in range(30, 770, 10):
        man_draw(x, y)

    pass


def move_up():
    x = 770
    for y in range(50, 550, 10):
        man_draw(x, y)

    pass


def move_left():
    y = 550
    for x in range(770, 30, -10):
        man_draw(x, y)
    pass


def move_down():
    x = 30
    for y in range(550, 50, -10):
        man_draw(x, y)
    pass


def move_rectangle():
    # print("MOVING RECTANGLE")
    move_right()
    move_up()
    move_left()
    move_down()
    pass


def move_triangle():
    # print("MOVING TRIANGLE")
    move_right()
    for x, y in zip(range(770, 400, -10), range(50, 550, 13)):
        clear_canvas()
        man.draw_now(x,y)
        delay(0.1)
    for x, y in zip(range(400, 30, -10), range(550, 50, -13)):
        clear_canvas()
        man.draw_now(x, y)
        delay(0.1)

    pass


def move_circle():
    # print("MOVING CIRCLE")
    r = 250
    for c in range(270, 630, 10):
        x = 400 + r * math.cos(math.radians(c))
        y = 300 + r * math.sin(math.radians(c))
        clear_canvas()
        man.draw_now(x, y)
        delay(0.1)


    pass


while True:
    move_rectangle()
    move_triangle()
    move_circle()
    
close_canvas()