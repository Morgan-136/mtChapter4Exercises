import turtle
"""Function Definitions"""
#Exercise 4.11.1
def draw_rectangle (t, length, width):
    for _ in range(2):
        t.forward(length)
        t.left(90)
        t.forward(width)
        t.left(90)

# Exercise 4.11.2
def draw_rhombus(t, length, acute_angle):
    obtuse_angle = 180 - acute_angle
    for _ in range(2):
        t.forward(length)
        t.left(acute_angle)  # Turn by the first interior angle
        t.forward(length)
        t.left(obtuse_angle)  # Turn by the second interior angle

#Exercise 4.11.3
def draw_parallelogram(t, length_1, length_2, acute_angle):
    obtuse_angle = 180 - acute_angle
    for _ in range(2):
        t.forward(length_1)
        t.left(acute_angle)  # Turn by the first interior angle
        t.forward(length_2)
        t.left(obtuse_angle)

#Exercise 4.11.4
def draw_triangle(t, side_length):
    """Draws an equilateral triangle"""
    t.forward(side_length)
    t.left(120)
    t.forward(side_length)
    t.left(120)
    t.forward(side_length)
    t.left(120)  # Return to original orientation

def draw_shape_with_triangles(t, sides, side_length, angle):
    for _ in range(sides):
        t.penup()
        t.forward(side_length)
        t.right(angle)
        t.pendown()
    t.speed(5)
    t.penup()
    t.goto(0, 0)  # Start from the center
    t.pendown()
    t.left(90)  # Orient the turtle correctly to start drawing outwards
    for _ in range(sides):
        t.forward(side_length)
        t.left(angle)  # Turn to point towards the next vertex
        t.forward(side_length)  # Draw the next side of the hexagon/triangle
        t.left(120)  # Turn to point back to center (180 - 60)
        t.forward(side_length)  # Draw the line back to the center
        t.left(angle)  # Turn to original direction
        t.left(angle)  # Prepare for the next triangle (rotate 60 degrees in total)

# Exercise 4.11.5
def draw_petal():
    t.circle(100, 60)
    t.left(120)
    t.circle(100, 60)
    t.left(120)
def draw_flower():
    for _ in range(6):
        draw_petal()
        t.left(60)

# Create a turtle object
t = turtle.Turtle()

# Hide the turtle and set speed
t.speed(10)  # 1 is slow, 10 is fast, 0 is instant
t.hideturtle()

# Create a window to draw in
# Create a new turtle screen and set its background color
screen = turtle.Screen()
screen.bgcolor("darkblue")
# Set the width and height of the screen
screen.setup(width=600, height=600)
# Clear the screen
t.clear()
t.color("white") #pen color

"""Function Calls"""
#Exercise 4.11.1
#draw_rectangle(t, 80, 40)
# Exercise 4.11.2
#draw_rhombus(t, 50, 60)
#Exercise 4.11.3
#draw_parallelogram(t, 80, 40, 90) #rectangle
#draw_parallelogram(t, 80, 40, 60) #parallelogram
#draw_parallelogram(t, 80, 80, 55) #rhombus
#draw_parallelogram(t, 80, 80, 90) #square
#draw_shape_with_triangles(t, 6, 50, 60) #making shapes with triangles
draw_flower() #basic flower


turtle.exitonclick() #keeps the window open after calling the functions