from turtle import Screen
from map import Map
from score import Score
from state_name import State_name

screen = Screen()
screen.tracer(0)

screen.title('U.S. States Game')
screen.setup(width=725,height=550)
screen.addshape('us_map','blank_states.png')
# turtle.goto(0,300)
# turtle.shape('us_map')
map = Map()
score_board = Score()
state_name = State_name()

game_on = True
while game_on:
    screen.update()
    if score_board.score < 50:
        user_guess = screen.textinput(
        title='Guess the State',
        prompt='''Write a state's name: '''
        )
        if user_guess is None:
            game_on = False
            break
    state_guess = user_guess.title()
    if state_name.is_guess_correct(state_guess):
        state_name.set_state(state_guess)
        score_board.increase_score()
        if score_board.score == 50:
            game_on = False
    else:
        print('No')
    