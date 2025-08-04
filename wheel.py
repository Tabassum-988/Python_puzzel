import turtle

t=turtle.Turtle()
t.shape("turtle")
t.speed(10)
t.color("red")
counter=0
while counter < 36:
    for i in range (4):
        t.forward(100)
        t.right(90)
    t.right(10)
    counter+=1
t.getscreen().exitonclick()        