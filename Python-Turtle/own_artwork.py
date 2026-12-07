import turtle

t = turtle.Turtle()
t.speed(5)

colors = ["red", "blue", "green", "purple"]

for i in range(4):
    t.color(colors[i])

    for j in range(4):
        t.forward(100)
        t.left(90)

    t.left(90)

turtle.done()