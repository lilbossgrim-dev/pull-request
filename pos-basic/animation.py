import time


class Animation:

    def __init__(self, animation):
        self.animation = animation

    def show_animation(self):
        for i in range(1, 4):
            print(self.animation + "." * i)
            time.sleep(0.5)

    def farewell_animation(self):
        for i in range(1, 4):
            print(self.animation + "." * i)
            time.sleep(0.5)