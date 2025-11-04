from pico2d import *
import random

# 새의 움직임을 위해
import game_framework

# 새의 런 스피드 계산
# 새의 날개짓 속도 0.2초에 1번
# 새의 날개짓 프레임 14프레임
# 새의 속도 70 Km / h
PIXEL_PER_METER = (10.0 / 1.7)
RUN_SPEED_KMPH = 70.0  # Km / Hour
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

TIME_PER_ACTION = 0.2
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14
FRAMES_PER_SECOND = FRAMES_PER_ACTION * ACTION_PER_TIME


class Bird:
    def __init__(self):
        Bird.image = load_image('bird_animation.png')
        self.image_x = 918
        self.image_y = 506
        self.x = random.randint(100, 1500)
        self.y = random.randint(300, 500)
        self.size_x = 184
        self.size_y = 169
        self.frame = 0
        self.face_dir = 1

    def update(self):
        self.frame = (self.frame + FRAMES_PER_SECOND * game_framework.frame_time) % 14

        self.x += self.face_dir * RUN_SPEED_PPS * game_framework.frame_time
        if self.x < 0:
            self.face_dir = 1
        elif self.x > 1600:
            self.face_dir = -1

    def draw(self):
        self.image.clip_composite_draw(int(self.frame) % 5 * int(self.image_x/5),(2-int(self.frame) // 5)* int(self.image_y/3),self.size_x,self.size_y,0,'' if self.face_dir == 1 else 'h',self.x,self.y,100,80)

