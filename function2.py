import turtle

t = turtle.Turtle()
t.speed(5)

def trunk():
    t.color("brown")
    t.begin_fill()

    for i in range(2):
        t.forward(40)
        t.left(90)
        t.forward(100)
        t.left(90)

    t.end_fill()

def leaves():
    t.color("green")
    t.penup()
    t.goto(20, 120)
    t.pendown()

    t.begin_fill()
    t.circle(50)
    t.end_fill()

trunk()
leaves()

turtle.done()