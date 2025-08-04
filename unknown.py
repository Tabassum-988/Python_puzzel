import turtle
t=turtle.Turtle()
t.shape("turtle")
t.speed(1)
for side_length in range (50,100,10):
    for i in range (4):
     t.forward(side_length)
     t.left(90)

t.getscreen().exitonclick()     
