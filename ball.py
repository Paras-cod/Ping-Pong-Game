from turtle import Turtle
from paddle import Paddle
import random
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.goto(0,0)
        self.pu()
        self.setheading(270)
        self.x_move=10
        self.y_move = 10
        

    def move(self):
        new_x=self.xcor()+self.x_move
        new_y=self.ycor()+self.y_move
        self.goto(new_x,new_y)

        
    def bounce_y(self):
        self.y_move *=-1


    def bounce_x(self):
        self.x_move *=-1
      
        

    def reset_pos(self):
        self.goto(0,0)
        self.speeding=0.1
        self.bounce_x()






