import turtle

t=turtle.Turtle()
height=6
width=6
t.shape("turtle")
t.speed(5)
t.color("orange")
t.penup()
for x in range (height):
    for y in range (width):
        t.dot()
        t.forward(20)
    t.backward(20*width)
    t.right(90)
    t.forward(20)
    t.left(90)
t.getscreen().exitonclick() 

  
    
