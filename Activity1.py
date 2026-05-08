import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon=turtle.Turtle()
numberofsides=6
length=70
angle=360/numberofsides
for i in range(numberofsides):
    polygon.forward(length)
    polygon.right(angle)
turtle.done()