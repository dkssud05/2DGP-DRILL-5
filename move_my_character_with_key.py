from pico2d import *

open_canvas(1280, 1024)
grass = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

def handle_events():
    global running
    global x, y

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                running = False

frame = 0
running = True

while running:
    clear_canvas()
    grass.draw(640, 512)
    character.clip_draw(frame * 100, 100, 100, 100, 640, 512)
    update_canvas()

    handle_events()

    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()
