import os

x = 50
y = 50
os.environ["SDL_VIDEO_WINDOW_POS"] = f"{x},{y}"

import pgzrun
import random
import time

WIDTH = 900
HEIGHT = 600

points = 0
timer = 30
last_time = time.time()
extra_time_added = False

game_over = False
game_complete = False
end_delay_start = None

nyancat = Actor("nyancat")
nyancat.pos = (WIDTH // 2, HEIGHT // 2)

nyandog = Actor("nyandog")
nyandog.pos = (50, 50)

characters = [nyancat, nyandog]


   

def draw():
    screen.fill("dark blue")

    if game_over:
        screen.blit("ngm", (0, 0))
    elif game_complete:
        screen.blit("youwin", (0, 0))
    elif points >= 50:
        screen.blit("nyansky", (0, 0))

    nyancat.draw()
    nyandog.draw()

    screen.draw.text(
        "Time: " + str(int(timer)),
        (10, 10),
        fontsize=30,
        color="white"
    )

    screen.draw.text(
        "Points: " + str(points),
        (50, 50),
        fontsize=20,
        color="brown"
    )

def update():
    global points, timer, extra_time_added, last_time
    global game_over, game_complete, end_delay_start

    current_time = time.time()
    dt = current_time - last_time
    last_time = current_time

    if game_over == False and game_complete == False:

        if keyboard.a:
            nyandog.x -= 20
        if keyboard.d:
            nyandog.x += 20
        if keyboard.w:
            nyandog.y -= 20
        if keyboard.s:
            nyandog.y += 20

    if game_over or game_complete:
        return

    timer -= dt

    if nyandog.colliderect(nyancat):
        points += 1
        auto_pos()

    if points >= 50 and not extra_time_added:
        timer += 20
        extra_time_added = True

    if points >= 100 and timer > 0:
        game_complete = True
 
    if timer <= 0:
        game_over = True

def auto_pos():
    nyancat.x = random.randint(50, 850)
    nyancat.y = random.randint(50, 550)

pgzrun.go()
