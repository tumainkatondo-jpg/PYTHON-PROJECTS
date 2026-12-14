import turtle as t
from random import randint
t.bgcolor('black')
t.speed(100)


for i in range(400):
    r = randint(0, 255)
    g = randint(0, 255)
    b =randint(0, 255)
    t.colormode(255)
    t.pencolor(r,g,b)
    t.forward(100 + i)
    t.left(90.99)