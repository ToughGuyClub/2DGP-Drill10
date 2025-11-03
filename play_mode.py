from pico2d import *

from boy import Boy
from grass import Grass
from bird import Bird
import game_world
import random
import game_framework


boy = None
birds = []


def handle_events():
    global running

    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy
    global running
    global birds

    running = True
    grass = Grass()
    game_world.add_object(grass, 0)

    boy = Boy()
    game_world.add_object(boy, 1)

    #x좌표 랜덤범위 100~1500
    #y좌표 랜덤 범위 600~700
    #방향 -1또는 1
    #크기 1pixel=1.5cm으로 계산함
    #비둘기의 속도는 약 90~120km/h 이므로 환산하면 250~330 pixel/s
    #비둘기 평균 크기 30~35cm이므로 환산하면 20~24pixel
    for i in range(10):
        bx=random.randint(100,1500)
        by=random.randint(400,550)
        dir=random.choice([-1,1])
        speed=random.randint(250,330)
        sizeX=random.randint(20,24)
        sizeY=random.randint(20,24)
        #프레임 새마다 다르게 계산
        frameX=random.randint(0,4)
        frameY=random.randint(0,2)
        bird=Bird(bx,by,dir,speed,sizeX,sizeY,frameX,frameY)
        game_world.add_object(bird,1)


def update():
    game_world.update()


def draw():
    clear_canvas()
    game_world.render()
    update_canvas()

def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

