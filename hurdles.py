from turtle import Turtle

class Hurdle(Turtle):
    def __init__(self, rand_position):
        super().__init__()
        self.rand_position = rand_position
        self.penup()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=2, stretch_len=0.5)
        self.setheading(270)
        self.goto(self.rand_position)
        self.move_speed = 0.1
        self.x_move = 10
        self.y_move = 10

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, self.ycor())