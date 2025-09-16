from pico2d import *

open_canvas()
man = load_image('character.png')


def move_right():
    for x in range(30, 770, 10):
        clear_canvas()
        man.draw_now(x,50)
        delay(0.1)

    pass


def move_up():
    pass


def move_left():
    pass


def move_down():
    pass


def move_rectangle():
    print("MOVING RECTANGLE")
    move_right()
    move_up()
    move_left()
    move_down()
    pass


def move_triangle():
    print("MOVING TRIANGLE")
    pass


def move_circle():
    print("MOVING CIRCLE")
    pass


while True:
    move_rectangle()
    move_triangle()
    move_circle()
    
close_canvas()