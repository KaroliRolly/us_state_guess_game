from turtle import  Turtle

class Map(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(0,0)
        self.shape('us_map')