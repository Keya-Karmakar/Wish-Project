import turtle
import random
import math

# ---------------- SCREEN ---------------- #
screen = turtle.Screen()
screen.title("Happy Brother's Day")
screen.bgcolor("black")
screen.setup(width=1000, height=700)

# ---------------- TURTLE ---------------- #
t = turtle.Turtle()
t.speed(0)
t.width(3)
t.hideturtle()
# HEART FUNCTION
def draw_heart():

    t.penup()
    t.goto(0,-110)
    t.pendown()

    t.color("deepskyblue")
    t.begin_fill()

    t.setheading(140)

    t.forward(100)

    t.circle(-50, 200)

    t.left(120)

    t.circle(-50, 200)

    t.forward(100)

    t.end_fill()

# DECORATIVE FIREWORKS
def decorative_fireworks():

    colors = [
        "red", "yellow", "blue", "green",
        "orange", "purple", "white",
        "cyan", "pink", "gold"
    ]

    positions = [

        (-350, -250),
        (-300, -180),
        (-250, -120),
        (-200, -50),

        (-120, 20),
        (-40, 80),
        (50, 100),
        (150, 70),

        (250, 20),
        (320, -40),

        (-280, 120),
        (-180, 180),
        (0, 220),
        (180, 180),
        (300, 120),
        (-350, -250),
        (-300, -180),
        (-250, -120),
        (-200, -50),
        (-120, 20),
        (-40, 80),
        (50, 100),
        (150, 70),

        (250, 20),
        (320, -40),
        (-280, 120),
        (-180, 180),
        (0, 220),
        (180, 180),
        (300, 120),
    ]

    for x, y in positions:

        t.penup()
        t.goto(x, y)
        t.pendown()

        color = random.choice(colors)

        t.color(color)

        for i in range(24):

            t.forward(random.randint(25, 50))
            t.backward(random.randint(25, 50))
            t.left(15)

# TITLE TEXT
def title_text(name):

    t.penup()

    # MOVED UPPER
    t.goto(0, 260)

    t.color("white")

    t.write(
        f"Happy Brother's Day ",
        align="center",
        font=("Arial", 26, "bold")
    )


# FINAL MESSAGE
def final_message():

    t.penup()

    t.goto(0, -300)

    t.color("cyan")

    t.write(
        "Brother’s Day is a special occasion to celebrate \nthe beautiful bond between brothers and sisters. \nA brother is not only a family member but also \na best friend, protector, supporter, and guide in life. \nHe always stands beside us in happiness and sadness.",
        align="center",
        font=("Arial", 24, "bold")
    )

# STARS DECORATION
def stars():

    star = turtle.Turtle()
    star.hideturtle()
    star.speed(0)

    colors = ["white", "yellow", "cyan"]

    for _ in range(80):

        x = random.randint(-480, 480)
        y = random.randint(-330, 330)

        star.penup()
        star.goto(x, y)
        star.pendown()

        star.color(random.choice(colors))
        star.dot(random.randint(2, 10))


# MAIN PROGRAM

# Background Stars
stars()

# Fireworks Decoration
decorative_fireworks()

# Heart
draw_heart()

# Title
title_text("Dadabhai")

# Final Message
final_message()

# Keep Window Open
turtle.done()