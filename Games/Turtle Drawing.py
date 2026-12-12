"""
Sam Papaseraphim, Ben Raser
CS 1210
Lab 3 exercises
"""

import turtle
turtle.shape("turtle")
turtle.color("green")


# exercise 1 and 2 function
def draw_rectangle(x, y, height, width):
    turtle.penup()
    turtle.setposition(x, y)
    turtle.pendown()
    turtle.forward(width)
    turtle.right(90)
    turtle.forward(height)
    turtle.right(90)
    turtle.forward(width)
    turtle.right(90)
    turtle.forward(height)
    turtle.right(90)


# exercise 3 and 4 functions
def draw_point(length, angle):
    turtle.forward(length)
    turtle.left(180 - angle)
    turtle.forward(length)
   
   
def right():
    turtle.right(72)
   
   
def inner_angle(n, point_angle):
    a = 360 / n
    b = 180 - point_angle - a
    return b


# rectangle - exercise 1
draw_rectangle(150, 150, 50, 30)


# house drawing - exercise 2
draw_rectangle(0, 0, 140, 200)
draw_rectangle(25, -40, 100, 60)
draw_rectangle(100, -50, 30, 40)
draw_rectangle(140, -50, 30, 40)
draw_rectangle(100, -80, 30, 40)
draw_rectangle(140, -80, 30, 40)
turtle.penup()
turtle.setposition(0, 0)
turtle.pendown()
turtle.left(30)
turtle.pendown()
turtle.forward(115)
turtle.right(60)
turtle.forward(115)
turtle.penup()


# five point star - exercise 3
turtle.setposition(-100, 50)
turtle.pendown()
draw_point(100, 36)
right()
draw_point(100, 36)
right()
draw_point(100, 36)
right()
draw_point(100, 36)
right()
draw_point(100, 36)


# 7 point star - exercise 4
inner_angle(7, 15)
turtle.penup()
turtle.setposition(-250, 0)
turtle.pendown()
draw_point(50, 15)
turtle.right(inner_angle(7, 15))
draw_point(50, 15)
turtle.right(inner_angle(7, 15))
draw_point(50, 15)
turtle.right(inner_angle(7, 15))
draw_point(50, 15)
turtle.right(inner_angle(7, 15))
draw_point(50, 15)
turtle.right(inner_angle(7, 15))
draw_point(50, 15)
turtle.right(inner_angle(7, 15))
draw_point(50, 15)


if __name__ == "__main__":
    turtle.exitonclick()