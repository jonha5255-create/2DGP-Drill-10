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

    def draw(self):
        self.image.draw(self.x, self.y)
        pass
    def update(self):
        pass
