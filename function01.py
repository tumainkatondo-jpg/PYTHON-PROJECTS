import turtle

# ---------- Setup ----------
screen = turtle.Screen()
screen.bgcolor("skyblue")
screen.title("My House Scene")

pen = turtle.Turtle()
pen.speed(0)          # fastest drawing
pen.hideturtle()


# ---------- Helper function: move without drawing ----------
def go_to(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()


# ---------- Basic shape functions ----------
def draw_rectangle(x, y, width, height, color):
    go_to(x, y)
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()


def draw_triangle(x, y, size, color):
    go_to(x, y)
    pen.fillcolor(color)
    pen.begin_fill()
    for _ in range(3):
        pen.forward(size)
        pen.left(120)
    pen.end_fill()


def draw_circle(x, y, radius, color):
    go_to(x, y - radius)      # circle() starts from the bottom
    pen.fillcolor(color)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()


# ---------- Functions that combine other functions ----------
def draw_house(x, y):
    draw_rectangle(x, y, 150, 100, "khaki")           # walls
    draw_triangle(x - 10, y + 100, 170, "firebrick")  # roof
    draw_rectangle(x + 55, y, 40, 60, "saddlebrown")  # door
    draw_rectangle(x + 15, y + 55, 30, 30, "lightcyan")   # window left
    draw_rectangle(x + 105, y + 55, 30, 30, "lightcyan")  # window right


def draw_sun(x, y):
    draw_circle(x, y, 40, "gold")


def draw_tree(x, y):
    draw_rectangle(x, y, 20, 60, "sienna")        # trunk
    draw_circle(x + 10, y + 90, 40, "forestgreen")  # leaves


def draw_ground():
    draw_rectangle(-400, -250, 800, 150, "limegreen")


# ---------- Main function: the whole scene ----------
def draw_scene():
    draw_ground()
    draw_sun(250, 200)
    draw_house(-120, -100)
    draw_tree(120, -100)


draw_scene()
screen.mainloop()
