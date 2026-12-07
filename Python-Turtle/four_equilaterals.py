import turtle

t = turtle.Turtle()

for i in range(4):
    for j in range(3):
        t.forward(50 + i * 30)
        t.left(120)

turtle.done()