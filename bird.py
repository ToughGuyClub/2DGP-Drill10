from pico2d import *
import game_world
import game_framework
import random

TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 5

class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x = 1600
        self.y = 450
        self.direction = random.choice([-1, 1])
        self.frameX = 0
        self.frameY = 0
        self.speed = 200  # pixels per second

    def update(self):
        self.x += self.direction*self.speed * game_framework.frame_time
        # x가 오른쪽 넘어가면 방향전환
        if self.x > 1500:
            self.direction = -1
        # x가 왼쪽 넘어가면 방향전환
        elif self.x < 100:
            self.direction = 1
        # 프레임 업데이트
        self.frameX = (self.frameX + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time)
        if self.frameX >= 4 and self.frameY == 0:
            self.frameX = 0
            self.frameY = (self.frameY + 1) % 3
        elif self.frameX >= 5 and self.frameY >= 1:
            self.frameX = 0
            self.frameY = (self.frameY + 1) % 3


    def draw(self):
        if self.frameY ==0:
            if self.direction == 1:
                self.image.clip_composite_draw(int(self.frameX) * 184, int(self.frameY)*168, 170, 150, 0, '', self.x, self.y, 184, 168)
            elif self.direction == -1:
                self.image.clip_composite_draw(int(self.frameX) * 184, int(self.frameY)*168, 170, 150, 0, 'h', self.x, self.y, 184, 168)
        else:
            if self.direction == 1:
                self.image.clip_composite_draw(int(self.frameX) * 184, int(self.frameY) * 168, 170, 150, 0, '', self.x,
                                               self.y, 184, 168)
            elif self.direction == -1:
                self.image.clip_composite_draw(int(self.frameX) * 184, int(self.frameY) * 168, 170, 150, 0, 'h', self.x,
                                               self.y, 184, 168)

