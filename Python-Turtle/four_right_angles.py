import turtle

t = turtle.Turtle()
t.speed(3)


t.color("green")

t.penup()
t.goto(100, -150)
t.setheading(0)
t.pendown()

t.forward(120)
t.left(90)
t.forward(160)
t.goto(100, -150)


t.color("blue")

t.penup()
t.goto(0, -50)
t.setheading(0)
t.pendown()

t.forward(120)
t.left(90)
t.forward(160)
t.goto(0, -50)


t.color("red")

t.penup()
t.goto(-100, 50)
t.setheading(0)
t.pendown()

t.forward(120)
t.left(90)
t.forward(160)
t.goto(-100, 50)


t.color("purple")

t.penup()
t.goto(-200, 150)
t.setheading(0)
t.pendown()

t.forward(120)
t.left(90)
t.forward(160)
t.goto(-200, 150)

turtle.done()