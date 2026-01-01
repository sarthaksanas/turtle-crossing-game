from turtle import Turtle

class Player(Turtle):
    def __init__(self, position):
        super().__init__()
        self.color("red", "yellow")
        self.penup()
        self.shape("turtle")
        self.shapesize(stretch_wid=3, stretch_len=2)
        self.setheading(90)
        self.goto(position)

    def go_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def go_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)