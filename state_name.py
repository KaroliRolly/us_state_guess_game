from turtle import  Turtle
import pandas

data = pandas.read_csv('./50_states.csv')
states_correct = []

class State_name(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
    
    def is_guess_correct(self,guess):
        '''Revisa si el estado a adivinar existe y si no se ha dicho antes'''
        if (data.state == guess).any() and guess not in states_correct:
            states_correct.append(guess)
            return True
        else:
            return False
    
    def set_state(self,guess):
        '''Extrae los datos de el estado adivinado y los coloca en el mapa'''
        state_data = data[data.state == f'{guess}']
        state = state_data.state.item()
        x_cor = state_data.x.item()
        y_cor = state_data.y.item()
        self.goto(x_cor,y_cor)
        self.write(f'{state}',font=('Arial',8,'normal'))
    
    # def set_state(self,guess):
    #     idx = data.index[data.state == f'{guess}'][0]
    #     state = data.state[idx]
    #     x_cor = data.x[idx]
    #     y_cor = data.y[idx]
    #     self.goto(x_cor,y_cor)
    #     self.write(f'{state}',font=('Arial',8,'normal'))
    