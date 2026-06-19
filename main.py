import colorgram
import turtle as t
import random

colors = colorgram.extract("image.jpg", 30)

color_tuples = []

for color in colors:
    color_tuples.append((color.rgb.r, color.rgb.g, color.rgb.b))

t.colormode(255)

painter = t.Turtle()

def get_random_color(color_list):
    """gives random color from list of colors"""
    return random.choice(color_list)

def put_random_color_dot(size):
    """draws a dot of given size"""
    painter.pendown()
    painter.dot(size, get_random_color(color_tuples))

def put_space(size):
    """puts space of given length"""
    painter.penup()
    painter.forward(size)


def switch_line(original_x, new_y):
    painter.setx(original_x)
    painter.sety(new_y)

painter.speed("fastest")
x = -300
y = -300
painter.penup()
painter.setx(x)
painter.sety(y)

for line in range(10):
    switch_line(x, y)
    for dot in range(10):
        put_random_color_dot(20)
        put_space(50)
        y += 5






t.Screen().exitonclick()



