import turtle
import random
turtle.bgcolor((0, 0, 0))
turtle.colormode(255)
pen = turtle.Turtle()
pen.speed(-9)
pen.penup()
for i in range(255):
    pen.home()
    pen.right(i * 137.5)
    pen.forward(8 * i ** 0.5)
    pen.dot(9, (i, 2 * i, 100))
    pen.dot(random.randint(1, 20), (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
turtle.done()

if i == "haneen" :
    print("Fuck you")
i = "fuck you"
print(i)
