import turtle
turtle.bgcolor("black")
pen = turtle.Turtle()
pen.speed(-3)
pen.penup()
for seed in range(500):
    pen.home()
    pen.right(seed * 90)
    pen.forward(8 * seed ** 0.5)
    pen.dot(9, "red")
turtle.done()