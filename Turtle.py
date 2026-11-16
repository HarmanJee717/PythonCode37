
import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colourful Flower")

t = turtle.Turtle()
t.speed("fastest")
t.hideturtle()
t.pensize(2)

colours = ["red", "blue", "yellow", "purple", "orange", "cyan"]

def draw_petal(size, colour):
    t.color(colour)
    t.begin_fill()
    t.circle(size, 60)
    t.left(120)
    t.circle(size, 60)
    t.left(120)
    t.end_fill()

for i in range(36):
    draw_petal(100, colours[i % len(colours)])
    t.right(10)

t.penup()
t.goto(0, -10)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(10)
t.end_fill()

turtle.done()
