from turtle import Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboad import Scoreboard



screen=Screen()
screen.title("PING PONG GAME")
screen.bgcolor("black")
screen.setup(800,600)
screen.tracer(0)
r_paddle=Paddle((350,0))
l_paddle=Paddle((-350,0))
pong=Ball()
scoreboard=Scoreboard()



screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")
screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")

game=True
while game:
    time.sleep(0.1)
    screen.update()
    pong.move()


    if pong.ycor()>290 or pong.ycor()<-290:
        pong.bounce_y()

    if pong.distance(r_paddle)<50 and pong.xcor()>320:
        pong.bounce_x()
    if pong.distance(l_paddle) <50 and pong.xcor() >- 320:
        pong.bounce_x()

    if pong.xcor()> 380:
        pong.reset_pos()
        scoreboard.l_point()

    if pong.xcor()<-380:
        pong.reset_pos()
        scoreboard.r_point()





screen.exitonclick()





