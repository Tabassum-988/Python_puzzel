import turtle

t=turtle.Turtle()

t.shape("arrow")
t.speed(1)
for i in range(20):
 t.forward(10)
 t.penup()
 t.forward(3)
 t.pendown()
t.getscreen().exitonclick()  
