import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")

t = turtle.Turtle()
t.pensize(3)
t.color("purple")

for _ in range(4):
    t.forward(100)
    t.right(90)

t.hideturtle()
turtle.done()
