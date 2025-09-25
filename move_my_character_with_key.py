from pico2d import *

open_canvas(1280, 1024)
grass = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

def handle_events():
    global running
    global x, y
    global dir_x, dir_y
    global last_dir

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir_x += 1
            elif event.key == SDLK_LEFT:
                dir_x -= 1
            elif event.key == SDLK_UP:
                dir_y += 1
            elif event.key == SDLK_DOWN:
                dir_y -= 1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir_x -= 1
            elif event.key == SDLK_LEFT:
                dir_x += 1
            elif event.key == SDLK_UP:
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                dir_y += 1

x, y = 640, 512
dir_x, dir_y = 0, 0
frame = 0
running = True

while running:
    clear_canvas()
    grass.draw(640, 512)

    if dir_x < 0:
        character.clip_draw(frame * 100, 0, 100, 100, x, y)
    elif dir_x > 0:
        character.clip_draw(frame * 100, 100, 100, 100, x, y)
    else:
        character.clip_draw(frame * 100, 200, 100, 100, x, y)


    update_canvas()
    handle_events()

    x += dir_x * 5
    y += dir_y * 5

    if x < 30:
        x = 30
    elif x > 1250:
        x = 1250
    if y < 40:
        y = 40
    elif y > 984:
        y = 984

    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()
