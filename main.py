from turtle import Turtle ,Screen

screen = Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("Arcade Game!")
screen.tracer(0)

paddle = Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_len=1,stretch_wid=5)
paddle.penup()
paddle.goto(250,0)

def go_up():
    new_y = paddle.ycor()+20
    paddle.goto(paddle.xcor(),new_y)

def go_down():
    new_y = paddle.ycor()-20
    paddle.goto(paddle.xcor(),new_y)

screen.listen()
screen.onkey(go_up,"Up")
screen.onkey(go_down,"Down")

on_game= True
while on_game:
    screen.update()



screen.exitonclick()