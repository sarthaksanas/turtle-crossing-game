import random
from turtle import Turtle, Screen
from player import Player
from hurdles import Hurdle
import time

screen = Screen()
screen.bgcolor("black")
screen.title("Turtle Crossing")
screen.setup(width=600, height=600)
screen.tracer(0)

rand_pos = (20, 100)
player = Player((0, -250))
hurdle = Hurdle(rand_position=rand_pos)


game_on = True
while game_on:
    time.sleep(hurdle.move_speed)
    screen.update()
    hurdle.move()

    screen.listen()
    screen.onkey(player.go_up, "Up")
    screen.onkey(player.go_down, "Down")
screen.exitonclick()
