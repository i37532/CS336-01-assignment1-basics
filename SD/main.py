# 基类 opening  通用接口 get_area()
# 子类  RectangleWin  Door
# 子类  CircleWin

import math
class Opening:
    def get_area(self):
        pass

class RectangleWin(Opening):
    def __init__(self,w,h):
        super().__init__()
        self.width = w
        self.height = h
    def get_area(self):
        return self.width * self.height
    
class CircleWin(Opening):
    def __init__(self,r):
        super().__init__()
        self.r = r
    def get_area(self):
        return math.pi * self.r ** 2
class Door(Opening):
    def __init__(self,w,h):
        super().__init__()
        self.width = w
        self.height = h
    def get_area(self):
        return self.width * self.height

# 构造房间类(Room)


# 构建House类(House)

