import turtle
turtle.bgcolor("black")
pen = turtle.Turtle()
pen.speed(-1)
pen.penup()
for seed in range(500):
    pen.home()
    pen.right(seed * 137.5)
    pen.forward(8 * seed ** 0.5)
    pen.dot(9, "gold")
turtle.done()