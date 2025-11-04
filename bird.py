from pico2d import *
import random

# 새의 움직임을 위해
import game_framework

# 새의 런 스피드 계산


class Bird:
    def __init__(self):
        self.image = None
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.image_x = 918
        self.image_y = 506
        self.x = random.randint(100, 700)
        self.y = random.randint(300, 500)
        self.size_x = 184
        self.size_y = 169
        self.frame = 0
        self.face_dir = 1

    def draw(self):
        self.image.draw(self.x, self.y)
        pass
    def update(self):
        pass
