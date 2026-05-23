from turtle import  Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(0,240)
        self.update_score()
    
    def update_score(self):
        '''Refresca el texto de puntos'''
        self.clear()
        if self.score == 50:
            self.write(f'Guess all states', font=('Arial',20,'normal'))
        self.write(f'State: {self.score}/50', font=('Arial',20,'normal'))
    
    def increase_score(self):
        '''Aumenta el puntaje'''
        self.score += 1
        self.update_score()
        