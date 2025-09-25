from pico2d import *

open_canvas(1280, 1024)
grass = load_image('TUK_GROUND.png')

def handle_events():
    pass

while True:
    clear_canvas()
    grass.draw(640, 512)
    update_canvas()

close_canvas()
